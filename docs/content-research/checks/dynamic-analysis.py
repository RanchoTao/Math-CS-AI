"""Recompute the lesson and DA-E01–DA-E12 on complete synthetic inputs."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
import re
from statistics import median


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def scan_lifecycle(events, *, closed):
    """Return verdict, first invalid index, active IDs, and observed states."""
    active, states = set(), []
    for index, (event, job) in enumerate(events, start=1):
        if event not in ("begin", "end"):
            raise ValueError(f"unknown lifecycle event: {event}")
        if event == "begin" and job not in active:
            active.add(job)
        elif event == "end" and job in active:
            active.remove(job)
        else:
            return "order violation", index, tuple(sorted(active)), states
        states.append(tuple(sorted(active)))
    if not closed:
        verdict = "open"
    elif active:
        verdict = "unfinished"
    else:
        verdict = "accepted"
    return verdict, None, tuple(sorted(active)), states


def missing_sequences(log, expected_count):
    received = [sequence for sequence, _, _ in log]
    assert received == sorted(set(received))
    return sorted(set(range(1, expected_count + 1)) - set(received))


def classify(number, record):
    nonnegative = number >= 0
    record("sign", nonnegative)
    if not nonnegative:
        return "negative"
    divisible = number % 3 == 0
    record("divisible", divisible)
    return "multiple" if divisible else "other"


def profile_tree(node, aggregates):
    name, own, children = node
    inclusive = own + sum(profile_tree(child, aggregates) for child in children)
    old_calls, old_own, old_inclusive = aggregates.get(name, (0, 0, 0))
    aggregates[name] = (old_calls + 1, old_own + own, old_inclusive + inclusive)
    return inclusive


def phase_proportions(pattern, ticks):
    counts = Counter(pattern[tick % len(pattern)] for tick in ticks)
    return tuple(F(counts[state], len(ticks)) for state in ("X", "Y", "idle"))


def durations(events):
    starts, elapsed = {}, {}
    for event, job, timestamp in events:
        if event == "begin":
            starts[job] = timestamp
        else:
            elapsed[job] = timestamp - starts.pop(job)
    return elapsed


def local_sum(values, *, detailed, log):
    subtotal = 0
    for value in values:
        included = value >= 0
        if included:
            subtotal += value
        if detailed:
            log.append(("take" if included else "skip", value))
    if not detailed:
        log.append(("total", subtotal))
    return subtotal


def main():
    good = [("begin", "A"), ("begin", "B"), ("end", "A"),
            ("begin", "C"), ("end", "B"), ("end", "C")]
    invalid = good.copy()
    invalid[3] = ("end", "C")
    verdict, _, active, states = scan_lifecycle(good, closed=True)
    check("lesson verdict, remaining, states, peak",
          (verdict, active, states, max(map(len, states))),
          ("accepted", (), [("A",), ("A", "B"), ("B",), ("B", "C"), ("C",), ()], 2))
    check("lesson first invalid event, prior active jobs",
          scan_lifecycle(invalid, closed=True)[:3], ("order violation", 4, ("B",)))

    alphabet = list(product(("begin", "end"), ("A", "B")))
    tested = legal_prefixes = legal_closed = 0
    for length in range(6):
        for events in product(alphabet, repeat=length):
            projections = ["".join("B" if event == "begin" else "E"
                                   for event, job in events if job == target)
                           for target in ("A", "B")]
            valid_prefix = all(re.fullmatch(r"(BE)*B?", part) for part in projections)
            valid_closed = all(re.fullmatch(r"(BE)*", part) for part in projections)
            assert (scan_lifecycle(events, closed=False)[0] == "open") == valid_prefix
            assert (scan_lifecycle(events, closed=True)[0] == "accepted") == valid_closed
            tested += 1
            legal_prefixes += valid_prefix
            legal_closed += valid_closed
    check("lesson finite cross-check, valid prefixes, valid closed traces",
          (tested, legal_prefixes, legal_closed), (1365, 63, 11))

    events = []

    def record(name, outcome):
        events.append((name, outcome))

    first_outputs = [classify(number, record) for number in (0, 6, -2)]
    first_coverage = F(len(set(events)), 4)
    assert events[-1] == ("sign", False)
    final_output = classify(2, record)
    check("DA-E01 coverage and outputs",
          (first_coverage, F(len(set(events)), 4), first_outputs + [final_output]),
          (F(3, 4), 1, ["multiple", "multiple", "negative", "other"]))

    combinations = list(product((False, True), repeat=2))
    chosen = [(False, False), (True, True)]
    observed = {(index, value) for row in chosen for index, value in enumerate(row)}
    addition = sorted(set(combinations) - set(chosen))
    check("DA-E02 branch count, path count, missing paths",
          (len(observed), len(set(chosen)), addition),
          (4, 2, [(False, True), (True, False)]))
    assert len(set(chosen + addition)) == len(combinations) == 4

    unfinished = [("begin", 2), ("begin", 3), ("end", 2)]
    opened = scan_lifecycle(unfinished, closed=False)
    closed = scan_lifecycle(unfinished, closed=True)
    check("DA-E03 open, closed, active, peak",
          (opened[0], closed[0], closed[2], max(map(len, opened[3]))),
          ("open", "unfinished", (3,), 2))

    duplicate = [("begin", "X"), ("begin", "X"), ("end", "X")]
    reuse = [("begin", "X"), ("end", "X")] * 2
    first_end = [("end", "X")]
    check("DA-E04 invalid, reused ID, empty, first end",
          (scan_lifecycle(duplicate, closed=True)[:2], scan_lifecycle(reuse, closed=True)[0],
           scan_lifecycle([], closed=True)[0], scan_lifecycle(first_end, closed=True)[:2]),
          (("order violation", 2), "accepted", "accepted", ("order violation", 1)))
    interleaved = [("begin", "X"), ("begin", "Y"), ("end", "X"),
                   ("begin", "X"), ("end", "Y"), ("end", "X")]
    assert scan_lifecycle(interleaved, closed=True)[0] == "accepted"

    logs = [(index, event, "L")
            for index, event in enumerate(("begin", "end") * 2, start=1)]
    middle_missing = [entry for entry in logs if entry[0] != 2]
    tail_missing = logs[:-1]
    check("DA-E05 missing middle, missing tail with declared total",
          (missing_sequences(middle_missing, 4), missing_sequences(tail_missing, 4)),
          ([2], [4]))
    assert not missing_sequences(tail_missing, 3)
    assert scan_lifecycle([(action, job) for _, action, job in logs], closed=True)[0] == "accepted"

    tree = ("root", 5, (("parse", 7, (("convert", 3, ()),)),
                        ("convert", 4, ()), ("save", 11, ())))
    results = {}
    total = profile_tree(tree, results)
    check("DA-E06 calls, own and cumulative by function, sum of cumulative",
          (total, results, sum(row[2] for row in results.values())),
          (30, {"root": (1, 5, 30), "parse": (1, 7, 10),
                "convert": (2, 7, 7), "save": (1, 11, 11)}, 58))

    cycle = ("X", "X", "X", "Y", "Y", "idle")
    fixed_phase = phase_proportions(cycle, (0, 6, 12, 18))
    full_cycle = phase_proportions(cycle, tuple(range(6)))
    check("DA-E07 fixed phase, balanced cyclic proportions, X bias",
          (fixed_phase, full_cycle, fixed_phase[0] - full_cycle[0]),
          ((1, 0, 0), (F(1, 2), F(1, 3), F(1, 6)), F(1, 2)))

    baseline, instrumented = (100, 102, 98, 100, 104), (112, 114, 115, 108, 119)
    deltas = [traced - normal for traced, normal in zip(instrumented, baseline)]
    check("DA-E08 paired differences, medians, ratio",
          (deltas, median(deltas), median(baseline), F(median(deltas), median(baseline))),
          ([12, 12, 17, 8, 15], 12, 100, F(3, 25)))

    timestamps = [("begin", "A", 0), ("begin", "B", 3), ("end", "A", 5),
                  ("begin", "C", 6), ("end", "B", 7), ("end", "C", 8)]
    elapsed = durations(timestamps)
    span = timestamps[-1][-1] - timestamps[0][-1]
    check("DA-E09 durations, median, sum, elapsed span",
          (elapsed, median(elapsed.values()), sum(elapsed.values()), span),
          ({"A": 5, "B": 4, "C": 2}, 4, 11, 8))

    samples = ["a", " bb", " c  ", " " + chr(9)]
    lengths = [len(sample.strip()) for sample in samples]
    check("DA-E10 returned lengths and positive predicate",
          (lengths, [value > 0 for value in lengths]), ([1, 2, 1, 0], [True, True, True, False]))

    baseline = [2] * 90 + [12] * 10
    changed = [1] * 50 + [10] * 50
    weights = (F(9, 10), F(1, 10))
    weighted = [sum(weight * time for weight, time in zip(weights, scenario))
                for scenario in ((2, 12), (1, 10))]
    check("DA-E11 totals, original means, matched-weight means",
          (sum(baseline), sum(changed), F(sum(baseline), len(baseline)),
           F(sum(changed), len(changed)), weighted),
          (300, 550, 3, F(11, 2), [3, F(19, 10)]))

    inputs = ([1, -2, 3], [-1, -2, -3, -4])
    records, outputs = [], []
    for detailed in (True, False):
        by_run = []
        for values in inputs:
            log = []
            outputs.append(local_sum(values, detailed=detailed, log=log))
            by_run.append(len(log))
        records.append(by_run)
    overhead = [4 * sum(group) for group in records]
    check("DA-E12 outputs, rows per mode, virtual overhead and delta",
          (outputs, records, overhead, overhead[0] - overhead[1]),
          ([4, 0, 4, 0], [[3, 4], [1, 1]], [28, 8], 20))


if __name__ == "__main__":
    main()
