"""Run the same reservation contract against two concrete representations."""

from itertools import product


def check_capacity(n):
    if type(n) is not int or n < 0:
        raise ValueError('capacity must be a nonnegative integer')


def check_slot(n, slot):
    if type(slot) is not int or not 0 <= slot < n:
        raise ValueError('slot is out of range')


def valid_ids(state):
    n, ids = state
    return (
        type(n) is int and n >= 0 and isinstance(ids, tuple)
        and all(type(slot) is int and 0 <= slot < n for slot in ids)
        and len(set(ids)) == len(ids)
    )


def valid_flags(state):
    n, flags = state
    return (
        type(n) is int and n >= 0 and isinstance(flags, tuple)
        and len(flags) == n and all(type(flag) is bool for flag in flags)
    )


def new_ids(n):
    check_capacity(n)
    return n, ()


def reserve_ids(state, slot):
    n, ids = state
    check_slot(n, slot)
    if slot in ids:
        return state, False
    return (n, (*ids, slot)), True


def cancel_ids(state, slot):
    n, ids = state
    check_slot(n, slot)
    if slot not in ids:
        return state, False
    return (n, tuple(i for i in ids if i != slot)), True


def snapshot_ids(state):
    _, ids = state
    return tuple(sorted(ids))


def free_ids(state):
    n, ids = state
    return n - len(ids)


def new_flags(n):
    check_capacity(n)
    return n, (False,) * n


def reserve_flags(state, slot):
    n, flags = state
    check_slot(n, slot)
    if flags[slot]:
        return state, False
    updated = list(flags)
    updated[slot] = True
    return (n, tuple(updated)), True


def cancel_flags(state, slot):
    n, flags = state
    check_slot(n, slot)
    if not flags[slot]:
        return state, False
    updated = list(flags)
    updated[slot] = False
    return (n, tuple(updated)), True


def snapshot_flags(state):
    _, flags = state
    return tuple(i for i, flag in enumerate(flags) if flag)


def free_flags(state):
    n, flags = state
    return n - sum(flags)


id_api = dict(new=new_ids, reserve=reserve_ids, cancel=cancel_ids, snapshot=snapshot_ids, free=free_ids)
flag_api = dict(new=new_flags, reserve=reserve_flags, cancel=cancel_flags, snapshot=snapshot_flags, free=free_flags)


def observe(api, state):
    return api['snapshot'](state), api['free'](state)


def follow(api, state, operations):
    events = []
    for method, slot in operations:
        state, success = api[method](state, slot)
        events.append((success, observe(api, state)))
    return state, events


def fixture_flags(n, occupied):
    return n, tuple(i in occupied for i in range(n))


initial_states = (5, (3, 1)), (5, (False, True, False, True, False))
lesson_ops = [('reserve', 4), ('reserve', 1), ('cancel', 3)]
first_updates = [api['reserve'](state, 4) for api, state in zip((id_api, flag_api), initial_states, strict=True)]
assert first_updates == [((5, (3, 1, 4)), True), ((5, (False, True, False, True, True)), True)]
lesson_traces = [follow(api, state, lesson_ops) for api, state in zip((id_api, flag_api), initial_states, strict=True)]
assert lesson_traces[0][1] == lesson_traces[1][1] == [
    (True, ((1, 3, 4), 2)), (False, ((1, 3, 4), 2)), (True, ((1, 4), 3))
]
assert lesson_traces[0][0] == (5, (1, 4))
assert lesson_traces[1][0] == (5, (False, True, False, False, True))
assert snapshot_ids(initial_states[0]) == snapshot_flags(initial_states[1]) == (1, 3)
assert valid_ids(lesson_traces[0][0]) and valid_flags(lesson_traces[1][0])
print(f'Lesson: same flags and snapshots {lesson_traces[0][1]}, originals still (1, 3)')


for api in (id_api, flag_api):
    end, events = follow(api, api['new'](4), [('reserve', 2), ('reserve', 2), ('cancel', 1), ('cancel', 2)])
    assert [ok for ok, _ in events] == [True, False, False, True]
    assert observe(api, end) == ((), 4)
print('DA-E01: True, False, False, True; final empty, 4 free')


candidates = [(5, slots) for slots in ((2, 0), (0, 2), (2, 2), (0, 5))]
legality = [valid_ids(state) for state in candidates]
assert legality == [True, True, False, False]
flags = (5, (True, False, True, False, False))
assert valid_flags(flags)
assert observe(id_api, candidates[0]) == observe(id_api, candidates[1]) == observe(flag_api, flags) == ((0, 2), 3)
print(f'DA-E02: RI {legality}; valid representations observe ((0, 2), 3)')


cancel_start = (4, (0, 2)), fixture_flags(4, {0, 2})
for api, state, valid in zip((id_api, flag_api), cancel_start, (valid_ids, valid_flags), strict=True):
    end, events = follow(api, state, [('cancel', 1), ('cancel', 2)])
    assert events == [(False, ((0, 2), 2)), (True, ((0,), 3))]
    assert valid(end) and observe(api, state) == ((0, 2), 2)
print('DA-E03: cancel miss then hit gives False, True; final (0,), 3 free')


id_record = (6, (5, 0, 3))
flag_record = (6, (True, False, False, True, False, True))
assert observe(id_api, id_record) == observe(flag_api, flag_record) == ((0, 3, 5), 3)
assert id_record[1] == (5, 0, 3) and type(snapshot_flags(flag_record)) is tuple
print('DA-E04: both observations ((0, 3, 5), 3), storage order unchanged')


raw = [2]
mutable_representation = (4, raw)
raw.append(7)
assert mutable_representation[1] == [2, 7] and not all(0 <= i < 4 for i in mutable_representation[1])
another = (4, [2])
unsafe_output = another[1]
unsafe_output.append(2)
assert another[1] == [2, 2] and len(set(another[1])) != len(another[1])
independent_raw = [2]
safe_representation = (4, tuple(independent_raw))
independent_raw.append(7)
prior_snapshot = snapshot_ids(safe_representation)
assert valid_ids(safe_representation) and prior_snapshot == (2,)
assert type(prior_snapshot) is tuple
print('DA-E05: aliases reproduce [2, 7] and [2, 2]; immutable snapshot stays (2,)')


def attempt(api, state, method, slot):
    try:
        return api[method](state, slot)
    except ValueError:
        return state, 'ValueError'


for api in (id_api, flag_api):
    state = api['new'](4)
    results = []
    for method, slot in [('reserve', -1), ('reserve', 4), ('reserve', 0), ('cancel', -1)]:
        state, result = attempt(api, state, method, slot)
        results.append(result)
    assert results == ['ValueError', 'ValueError', True, 'ValueError']
    assert observe(api, state) == ((0,), 3)
print(f'DA-E06: {results}; final (0,), 3 free')


client_ops = [('reserve', 0), ('reserve', 5), ('cancel', 1), ('reserve', 1), ('cancel', 0)]
for api in (id_api, flag_api):
    state, events = follow(api, api['new'](6), client_ops)
    assert [ok for ok, _ in events] == [True, True, False, True, True]
    assert [snapshot for _, (snapshot, _) in events] == [(0,), (0, 5), (0, 5), (0, 1, 5), (1, 5)]
    assert observe(api, state) == ((1, 5), 4)
print(f'DA-E07: shared client flags {[ok for ok, _ in events]}, final ((1, 5), 4)')


def reserve_wrong(state, slot):
    next_state, _ = reserve_ids(state, slot)
    return next_state, True


bad_api = dict(id_api, reserve=reserve_wrong)
for i in range(3):
    assert follow(id_api, new_ids(3), [('reserve', i)]) == follow(bad_api, new_ids(3), [('reserve', i)])
repeated = [('reserve', 1), ('reserve', 1)]
right_final, right_events = follow(id_api, new_ids(3), repeated)
wrong_final, wrong_events = follow(bad_api, new_ids(3), repeated)
assert snapshot_ids(right_final) == snapshot_ids(wrong_final) == (1,)
assert [ok for ok, _ in right_events] == [True, False] and [ok for ok, _ in wrong_events] == [True, True]
print('DA-E08: 2 calls detect incorrect second flag despite identical final snapshot (1,)')


tested = 0
for mask in product((False, True), repeat=4):
    booked = {i for i, flag in enumerate(mask) if flag}
    ids = (4, tuple(sorted(booked, reverse=True)))
    flags = (4, mask)
    assert valid_ids(ids) and valid_flags(flags)
    initial = tuple(sorted(booked)), 4 - len(booked)
    for slot in range(4):
        for method in ('reserve', 'cancel'):
            if method == 'reserve':
                expected, success = booked | {slot}, slot not in booked
            else:
                expected, success = booked - {slot}, slot in booked
            new_ids_state, ok_ids = id_api[method](ids, slot)
            new_flags_state, ok_flags = flag_api[method](flags, slot)
            expected_result = tuple(sorted(expected)), 4 - len(expected)
            assert ok_ids == ok_flags == success
            assert observe(id_api, new_ids_state) == observe(flag_api, new_flags_state) == expected_result
            assert observe(id_api, ids) == observe(flag_api, flags) == initial
            assert valid_ids(new_ids_state) and valid_flags(new_flags_state)
            tested += 1
assert tested == 128
print(f'DA-E09: {tested} independent cases match both AFs, RIs, flags, and unchanged originals')


def reserve_many(api, state, slots):
    candidate = state
    for slot in slots:
        candidate, success = api['reserve'](candidate, slot)
        if not success:
            return state, False
    return candidate, True


for api, start in zip((id_api, flag_api), ((5, (1, 3)), fixture_flags(5, {1, 3})), strict=True):
    aborted, failed = reserve_many(api, start, [0, 3, 4])
    booked, succeeded = reserve_many(api, aborted, [0, 4])
    duplicate, duplicate_status = reserve_many(api, start, [2, 2])
    assert not failed and succeeded and not duplicate_status
    assert observe(api, aborted) == observe(api, duplicate) == ((1, 3), 3)
    assert observe(api, booked) == ((0, 1, 3, 4), 1)
print('DA-E10: failed batch keeps (1, 3), successful batch yields (0, 1, 3, 4); duplicate batch fails')


def first_free(api, state):
    occupied = api['snapshot'](state)
    n = len(occupied) + api['free'](state)
    return next((slot for slot in range(n) if slot not in occupied), None)


for api, states in (
    (id_api, [(4, (0, 1, 3)), (3, (0, 1, 2)), new_ids(0), new_ids(2)]),
    (flag_api, [fixture_flags(4, {0, 1, 3}), fixture_flags(3, {0, 1, 2}), new_flags(0), new_flags(2)]),
):
    first_positions = [first_free(api, state) for state in states]
    assert first_positions == [2, None, None, 0]
print(f'DA-E11: next-free positions {first_positions}')


stored = (5, (4, 1))
wrong, right = stored[1], snapshot_ids(stored)
assert set(wrong) == set(right) and wrong != right == (1, 4) and type(right) is tuple
print(f'DA-E12: incorrect direct output {wrong}, public contract requires {right}')


def project_run(api):
    state = api['new'](4)
    trace = []
    for kind, data in [('reserve', 0), ('reserve', 0), ('batch', (1, 0, 3)), ('cancel', 0), ('cancel', -1), ('batch', (3, 1))]:
        if kind == 'batch':
            state, result = reserve_many(api, state, data)
        else:
            state, result = attempt(api, state, kind, data)
        trace.append((result, observe(api, state)))
    return trace


project_trace = project_run(id_api)
assert project_trace == project_run(flag_api)
assert project_trace == [
    (True, ((0,), 3)), (False, ((0,), 3)), (False, ((0,), 3)),
    (True, ((), 4)), ('ValueError', ((), 4)), (True, ((1, 3), 2)),
]
print(f'Project: two implementations match trace {project_trace}')
