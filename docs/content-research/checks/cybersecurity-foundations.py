"""Run synthetic defensive policy and recovery checks for the lesson."""

from fractions import Fraction
from hashlib import sha256
from itertools import product


def decisive(authenticated, granted, in_scope=True):
    return all(condition is True for condition in (authenticated, granted, in_scope))


def requests(roles, actions):
    return list(product((False, True), roles, actions, (False, True)))


def evaluate(rules, candidates, scope_required=True):
    return [decisive(identity, action in rules.get(role, ()), scope if scope_required else True)
            for identity, role, action, scope in candidates]


def reason(authenticated, granted, scope):
    for condition, detail in ((authenticated, 'identity'), (granted, 'role'), (scope, 'scope')):
        if condition is not True:
            return f'{detail}:{"unknown" if condition is None else "denied"}'
    return 'allow'


def main():
    policy = {'reader': {'read'}, 'editor': {'read', 'write'}}
    example = [(True, 'reader', 'read', True), (True, 'reader', 'write', True),
               (True, 'editor', 'write', True), (True, 'editor', 'write', False),
               (False, 'editor', 'read', True)]
    older = evaluate(policy, example, scope_required=False)
    newer = evaluate(policy, example)
    old_ids = [i for i, flag in enumerate(older, 1) if flag]
    new_ids = [i for i, flag in enumerate(newer, 1) if flag]
    assert old_ids == [1, 3, 4] and new_ids == [1, 3]
    assert set(new_ids) < set(old_ids)
    print('Lesson example:', old_ids, new_ids)

    labels = {'wrong reader': 'confidentiality', 'unauthorized edit': 'integrity',
              'unavailable service': 'availability'}
    assert len(set(labels.values())) == 3
    print('CY-E01:', labels)

    checked_actions = []

    def simulated_request(role, action):
        checked_actions.append((role, action))
        return evaluate(policy, [(True, role, action, True)])[0]

    outcomes = [simulated_request(role, 'write') for role in policy]
    assert outcomes == [False, True]
    assert checked_actions == [('reader', 'write'), ('editor', 'write')]
    print('CY-E02:', outcomes, checked_actions, 'both synthetic writes checked')

    factor_types = {'password': 'knowledge', 'PIN': 'knowledge', 'key': 'possession'}
    factors = [len({factor_types[token] for token in pair})
               for pair in (('password', 'PIN'), ('password', 'key'))]
    assert factors == [1, 2]
    print('CY-E03:', factors)

    matrix_policy = {'reviewer': {'read'}, 'editor': {'read', 'write'}, 'archiver': {'archive'}}
    matrix_actions = ('read', 'write', 'archive')
    matrix = [evaluate(matrix_policy, [(True, role, action, True) for action in matrix_actions])
              for role in matrix_policy]
    assert matrix == [[True, False, False], [True, True, False], [False, False, True]]
    count = sum(sum(row) for row in matrix)
    assert count == 4 and 9 - count == 5
    assert evaluate(matrix_policy, [(True, 'unknown', 'read', True)]) == [False]
    print('CY-E04:', matrix, count, 'allowed;', 9 - count, 'denied')

    cases = [(True, True, True), (True, True, None), (True, None, True),
             (False, True, True), (None, True, True)]
    outputs = [decisive(*case) for case in cases]
    reasons = [reason(*case) for case in cases]
    assert outputs == [True, False, False, False, False]
    assert reasons == ['allow', 'scope:unknown', 'role:unknown', 'identity:denied', 'identity:unknown']
    print('CY-E05:', outputs, reasons)

    original = {'read', 'write', 'share', 'delete'}
    reduced = {'read'}
    removed = original - reduced
    ratio = Fraction(len(removed), len(original))
    assert len(removed) == 3 and ratio == Fraction(3, 4)
    print('CY-E06:', sorted(reduced), sorted(removed), ratio * 100, '% removed')

    times = [2, 3]
    decisions = [decisive(True, date < 3, True) for date in times]
    assert decisions == [True, False]
    print('CY-E07:', list(zip(times, decisions)))

    two_controls = [((role, approval), decisive(True, role, approval))
                    for role, approval in product((False, True), repeat=2)]
    assert [decision for _, decision in two_controls] == [False, False, False, True]
    print('CY-E08:', two_controls)

    events = ['allow', 'deny', 'deny', 'allow', 'deny']
    denies = events.count('deny')
    rate = Fraction(denies, len(events))
    assert denies == 3 and len(events) == 5 and rate == Fraction(3, 5)
    print('CY-E09:', rate * 100, '% denied;', 'alert', denies >= 3)

    previously = {role: {'read', 'write'} for role in policy}
    surface = [(True, role, action, True) for role, action in product(policy, ('read', 'write'))]
    before, after = evaluate(previously, surface), evaluate(policy, surface)
    differences = [candidate[1:3] for candidate, a, b in zip(surface, before, after) if a != b]
    assert sum(before) == 4 and sum(after) == 3 and differences == [('reader', 'write')]
    print('CY-E10:', sum(before), sum(after), differences)

    expected = [b'fake:first', b'fake:second', b'fake:third']
    restored = [b'fake:first', b'fake:second', b'fake:third:wrong-version']
    matches = [sha256(a).digest() == sha256(b).digest() for a, b in zip(expected, restored)]
    actual_time, budget = 12, 15
    check = actual_time <= budget, all(matches)
    assert matches == [True, True, False] and check == (True, False)
    print('CY-E11:', actual_time, '/', budget, 'minutes;', sum(matches), '/', len(matches),
          'fingerprints;', all(check), 'overall')

    total = requests(policy, ('read', 'write'))
    strict_flags = evaluate(policy, total)
    loose_flags = evaluate(policy, total, scope_required=False)
    assert len(total) == 16 and sum(strict_flags) == 3 and sum(loose_flags) == 6
    assert all(not strict or loose for strict, loose in zip(strict_flags, loose_flags))
    changed = [item for item, a, b in zip(total, strict_flags, loose_flags) if a != b]
    assert len(changed) == 3 and all(item[3] is False for item in changed)
    print('CY-E12:', len(total), sum(strict_flags), sum(loose_flags), changed)

    cases = list(product((False, True, None), repeat=3))
    count = 0
    for authenticated, granted, scope in cases:
        before = decisive(authenticated, granted)
        after = decisive(authenticated, granted, scope)
        assert not after or before
        count += int(after)
    assert len(cases) == 27 and count == 1
    print('Project:', len(cases), 'synthetic combinations; default-deny compliant', count)


if __name__ == '__main__':
    main()
