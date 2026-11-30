"""Run bounded traces in a toy state machine model and check the finite examples."""

from collections.abc import Callable
from dataclasses import dataclass
from itertools import product


ACCEPT = "accept"
REJECT = "reject"
RUNNING = "still running"
TERMINAL = {ACCEPT, REJECT}


def check(label, actual, expected):
    assert actual == expected, f"{label}: {actual!r} != {expected!r}"
    print(f"{label}: {actual}")


def bits_up_to(length):
    for size in range(length + 1):
        for bits in product("01", repeat=size):
            yield "".join(bits)


def encode_pair(u, v):
    return "1" * len(u) + "0" + u + v


def decode_pair(encoded):
    end = encoded.find("0")
    if end < 0 or set(encoded) - set("01"):
        return None
    suffix = encoded[end + 1:]
    if len(suffix) < end:
        return None
    return suffix[:end], suffix[end:]


@dataclass(frozen=True)
class Machine:
    start: object
    step: Callable


def run(machine, word, budget):
    state = machine.start
    trace = [state]
    for _ in range(budget):
        state = machine.step(word, state)
        trace.append(state)
        if state in TERMINAL:
            return state, trace
    return RUNNING, trace


def delayed(steps, outcome=ACCEPT):
    def advance(_, state):
        return outcome if state + 1 == steps else state + 1

    return Machine(0, advance)


LOOP = Machine(0, lambda _, state: state)


def advance_by_first_bit(word, state):
    if state == 1:
        return ACCEPT
    if word.startswith("1"):
        return 1
    if word.startswith("0"):
        return REJECT
    return 0


FIRST_BIT = Machine(0, advance_by_first_bit)


def pair_wrapper(original, fixed_word):
    def advance(word, state):
        if state == "entry":
            return ("simulating", original.start) if word in {"01", "10"} else REJECT
        if state == "report":
            return ACCEPT
        _, configuration = state
        updated = original.step(fixed_word, configuration)
        return "report" if updated in TERMINAL else ("simulating", updated)

    return Machine("entry", advance)


def halts_only_on_accept(original, fixed_word):
    def advance(_, state):
        if state == "report":
            return ACCEPT
        if state == "repeat":
            return "repeat"
        _, configuration = state
        updated = original.step(fixed_word, configuration)
        if updated == ACCEPT:
            return "report"
        if updated == REJECT:
            return "repeat"
        return "simulating", updated

    return Machine(("simulating", original.start), advance)


def interleave(machines_and_inputs, rounds, require_all=False):
    states = [machine.start for machine, _ in machines_and_inputs]
    accepting = []
    executed = 0
    for round_number in range(1, rounds + 1):
        for index, (machine, word) in enumerate(machines_and_inputs):
            if states[index] in TERMINAL:
                continue
            states[index] = machine.step(word, states[index])
            executed += 1
            if states[index] == ACCEPT:
                accepting.append((index, round_number))
                if not require_all or len(accepting) == len(states):
                    return accepting, round_number, executed
    return accepting, rounds, executed


def verify_lesson():
    base = delayed(3, REJECT)
    wrapped = pair_wrapper(base, "00")
    original, original_trace = run(base, "00", 3)
    check("worked original rejecting trace", (original, original_trace), (REJECT, [0, 1, 2, REJECT]))
    outcomes = [run(wrapped, word, 5) for word in ("01", "10", "11")]
    check("worked wrapper statuses and lengths", [(status, len(trace) - 1) for status, trace in outcomes],
          [(ACCEPT, 5), (ACCEPT, 5), (REJECT, 1)])
    check("worked fourth-step checkpoint", [(run(wrapped, word, 4)[0], run(wrapped, word, 4)[1][-1])
                                           for word in ("01", "10")],
          [(RUNNING, "report"), (RUNNING, "report")])

    for terminal in (ACCEPT, REJECT):
        for time in range(1, 21):
            example = pair_wrapper(delayed(time, terminal), "0")
            for word in ("01", "10"):
                assert run(example, word, time + 1)[0] == RUNNING
                assert run(example, word, time + 2)[0] == ACCEPT
    forever = pair_wrapper(LOOP, "0")
    for word in ("01", "10"):
        status, trace = run(forever, word, 10)
        assert status == RUNNING and trace[1] == trace[2]
    print("worked wrapper supplemented by 40 accepting/rejecting source machines and a repeated configuration")


def verify_model_exercises():
    encodings = [encode_pair("101", "00"), encode_pair("", "110")]
    check("CT-E01 encodings, lengths, malformed input", (encodings, list(map(len, encodings)), decode_pair("111001")),
          (["111010100", "0110"], [9, 4], None))
    candidates = list(bits_up_to(4))
    assert all(decode_pair(encode_pair(u, v)) == (u, v) for u, v in product(candidates, repeat=2))

    outcomes = [run(FIRST_BIT, word, 3) for word in ("101", "01", "")]
    check("CT-E02 statuses with configuration trace", outcomes,
          [(ACCEPT, [0, 1, ACCEPT]), (REJECT, [0, REJECT]), (RUNNING, [0, 0, 0, 0])])
    membership = [(status in TERMINAL, status == ACCEPT) for status, _ in outcomes]
    check("CT-E02 HALT and A_TM memberships", membership, [(True, True), (True, False), (False, False)])

    requests = [("101", 0), ("101", 1), ("101", 2), ("", 3)]
    outcomes = [run(FIRST_BIT, word, budget)[0] for word, budget in requests]
    check("CT-E03 bounded acceptance and machine states",
          ([outcome == ACCEPT for outcome in outcomes], outcomes),
          ([False, False, True, False], [RUNNING, RUNNING, ACCEPT, RUNNING]))

    experiments = [((delayed(1, REJECT), ""), (delayed(4), "")), ((delayed(3), ""), (LOOP, ""))]
    check("CT-E04 accepting side, rounds, and actual instruction count",
          [interleave(runs, 5) for runs in experiments], [([(1, 4)], 4, 5), ([(0, 3)], 3, 5)])

    answers = (False, True)
    reversed_behavior = [(verdict, not verdict) for verdict in answers]
    agreeing_behavior = [(verdict, verdict) for verdict in answers]
    check("CT-E05 proposed halt answer versus constructed halt behavior", reversed_behavior,
          [(False, True), (True, False)])
    assert not any(predicted == observed for predicted, observed in reversed_behavior)
    assert all(predicted == observed for predicted, observed in agreeing_behavior)


def verify_reduction_exercises():
    runs = [run(halts_only_on_accept(FIRST_BIT, word), "", 8) for word in ("101", "01", "")]
    check("CT-E06 output machine statuses", [status for status, _ in runs], [ACCEPT, RUNNING, RUNNING])
    assert runs[1][1][1:3] == ["repeat", "repeat"]
    assert runs[2][1][0] == runs[2][1][1]

    words = ("", "0", "01", "101")
    picked = [delayed(1) if len(word) % 2 == 0 else LOOP for word in words]
    check("CT-E07 images in HALT", [run(machine, "", 1)[0] in TERMINAL for machine in picked],
          [True, False, True, False])

    accepted, rounds, executed = interleave(((delayed(2), "01"), (delayed(4), "10")), 6, require_all=True)
    check("CT-E08 accepting rounds and evidence", (accepted, rounds, executed),
          ([(0, 2), (1, 4)], 4, 6))
    assert interleave(((delayed(2), "01"), (LOOP, "10")), 6, require_all=True)[0] == [(0, 2)]

    early = delayed(1)
    late = delayed(6)
    check("CT-E09 the five-step property", [run(machine, "01", 5)[0] == ACCEPT for machine in (early, late)],
          [True, False])
    assert all(run(machine, word, 6)[0] == ACCEPT
               for machine, word in product((early, late), bits_up_to(6)))

    def reduction_f(word):
        return "10" if word.startswith("1") else "1"

    def reduction_g(word):
        return "0" if len(word) % 2 == 0 else "1"

    selected = ("", "101", "00")
    check("CT-E10 intermediate and composite strings",
          ([reduction_f(word) for word in selected], [reduction_g(reduction_f(word)) for word in selected]),
          (["1", "10", "1"], ["1", "0", "1"]))
    for word in bits_up_to(8):
        source_member = word.startswith("1")
        target_member = reduction_g(reduction_f(word)).endswith("0")
        assert source_member == target_member
        assert (not source_member) == (not target_member)

    first_times = []
    for cutoff in (0, 1, 5):
        accepts_later = delayed(cutoff + 1)
        assert run(accepts_later, "", cutoff)[0] == run(LOOP, "", cutoff)[0] == RUNNING
        status, trace = run(accepts_later, "", cutoff + 1)
        assert status == ACCEPT and run(LOOP, "", cutoff + 1)[0] == RUNNING
        first_times.append(len(trace) - 1)
    check("CT-E11 first acceptance after cutoffs 0, 1, and 5", first_times, [1, 2, 6])


def enumerate_for_rounds(machine, total_rounds):
    candidates = bits_up_to(total_rounds)
    active = {}
    output = []
    for round_number in range(1, total_rounds + 1):
        active[next(candidates)] = machine.start
        for word, state in tuple(active.items()):
            state = machine.step(word, state)
            if state == ACCEPT:
                output.append((round_number, word))
            if state in TERMINAL:
                del active[word]
            else:
                active[word] = state
    return output


def verify_enumeration():
    cases = {"0": (3, ACCEPT), "1": (1, ACCEPT), "00": (2, REJECT), "01": (2, ACCEPT)}

    def step(word, state):
        if word == "":
            return 0
        limit, terminal = cases.get(word, (1, REJECT))
        return terminal if state + 1 == limit else state + 1

    check("CT-E12 enumeration log", enumerate_for_rounds(Machine(0, step), 6),
          [(3, "1"), (4, "0"), (6, "01")])


if __name__ == "__main__":
    verify_lesson()
    verify_model_exercises()
    verify_reduction_exercises()
    verify_enumeration()
