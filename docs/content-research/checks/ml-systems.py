"""Recalculate finite traces and decisions for the ML systems lesson."""

from fractions import Fraction
from itertools import product
from math import ceil
from statistics import median


def training_trace(prep_ms, compute_ms):
    prepared = 0
    finished = 0
    trace = []
    for prep, compute in zip(prep_ms, compute_ms, strict=True):
        prepared += prep
        started = max(prepared, finished)
        finished = started + compute
        trace.append((prepared, started, finished))
    return trace


def select_feature(rows, entity, time, require_available=True):
    candidates = [row for row in rows if row[0] == entity and row[1] <= time
                  and (not require_available or row[2] <= time)]
    latest = max(candidates, key=lambda row: row[1], default=None)
    return None if latest is None else latest[3]


def update(weight, history, gradient):
    history = Fraction(history, 2) + gradient
    return weight - history, history


def normalize_weight(raw):
    return 0 if raw is None else Fraction(raw, 1000)


def service_trace(arrivals, batch_limit, wait_ms):
    """Return the (start, end, request indexes) of every batch and per-request latency."""
    cursor = 0
    worker_free = 0
    batches = []
    latencies = []
    while cursor < len(arrivals):
        timeout = arrivals[cursor] + wait_ms
        final_index = cursor + batch_limit - 1
        full = arrivals[final_index] if final_index < len(arrivals) else timeout
        start = max(worker_free, min(full, timeout))
        end_index = cursor + 1
        while (end_index < len(arrivals) and end_index - cursor < batch_limit
               and arrivals[end_index] <= start):
            end_index += 1
        members = list(range(cursor, end_index))
        worker_free = start + 2 + len(members)
        batches.append((start, worker_free, members))
        latencies.extend(worker_free - arrivals[i] for i in members)
        cursor = end_index
    return batches, latencies


def nearest_rank(values, q):
    return sorted(values)[ceil(q * len(values)) - 1]


def timely_count(latencies, deadline):
    return sum(time <= deadline for time in latencies)


def main():
    checks = 0
    for n, p, c in product(range(1, 13), range(1, 9), range(1, 9)):
        trace = training_trace([p] * n, [c] * n)
        assert trace[-1][2] == p + c + (n - 1) * max(p, c)
        assert all(row[2] - row[1] == c and row[1] >= row[0] for row in trace)
        checks += 1
    assert checks == 768
    print("lesson overlap formula:", checks, "finite configurations")

    before = training_trace([28] * 5, [19] * 5)
    after = training_trace([14] * 5, [19] * 5)
    assert [row[0] for row in before] == [28, 56, 84, 112, 140]
    assert [row[2] for row in before] == [47, 75, 103, 131, 159]
    assert [row[2] for row in after] == [33, 52, 71, 90, 109]
    assert 5 * (28 + 19) == 235
    assert {right[2] - left[2] for left, right in zip(before, before[1:])} == {28}
    assert {right[2] - left[2] for left, right in zip(after, after[1:])} == {19}
    print("lesson worked example (serial, original, alternative):", 235, before, after)

    features = [("a", 4, 5, 12), ("a", 8, 12, 30), ("a", 6, 9, 21), ("b", 7, 11, 6)]
    values = [select_feature(features, entity, 10) for entity in ("a", "b")]
    incorrect = [select_feature(features, entity, 10, require_available=False) for entity in ("a", "b")]
    assert values == [21, None] and incorrect == [30, 6]
    print("MS-E01 (correct, only considers event):", values, incorrect)

    run_a = {"dataset": "d3", "code": "c7", "seed": 12, "lr": Fraction(1, 100)}
    run_b = {"dataset": "d4", "code": "c7", "seed": 12, "lr": Fraction(1, 50)}
    changed = {name for name in run_a if run_a[name] != run_b[name]}
    assert changed == {"dataset", "lr"}
    matched = {**run_b, "dataset": run_a["dataset"]}
    assert [name for name in run_a if run_a[name] != matched[name]] == ["lr"]
    print("MS-E02 (changed fields):", sorted(changed), "controlled comparison changes only lr")

    after_one = update(10, 0, 2)
    continued = update(*after_one, 3)
    lost_history = update(after_one[0], 0, 3)
    assert (after_one, continued, lost_history) == ((8, 2), (4, 4), (5, 3))
    print("MS-E03 (weight, state):", after_one, continued, lost_history)

    six = training_trace([7] * 6, [11] * 6)
    assert all(start == 7 + 11 * i and prepared == 7 * (i + 1)
               for i, (prepared, start, _) in enumerate(six))
    assert six[-1][2] == 73 and 6 * (7 + 11) == 108
    steady, finite = Fraction(1000, 11), Fraction(6000, 73)
    assert finite < steady
    print("MS-E04:", 108, six[-1][2], steady, finite)

    prep = [3, 9, 2, 7]
    compute = [6, 4, 8, 3]
    varying = training_trace(prep, compute)
    assert varying == [(3, 3, 9), (12, 12, 16), (14, 16, 24), (21, 24, 27)]
    busy = Fraction(sum(compute), varying[-1][2])
    assert busy == Fraction(7, 9) and sum(prep) + sum(compute) == 42
    print("MS-E05:", varying, "busy fraction", busy, "serial", 42)

    time_before, time_after = [120, 116, 118], [105, 109, 107]
    scores_before, scores_after = [91, 92, 91], [91, 91, 92]
    typical_before, typical_after = median(time_before), median(time_after)
    drop = Fraction(typical_before - typical_after, typical_before)
    quality_before = Fraction(sum(scores_before), 300)
    quality_after = Fraction(sum(scores_after), 300)
    assert (typical_before, typical_after, drop) == (118, 107, Fraction(11, 118))
    assert quality_before == quality_after == Fraction(137, 150)
    assert scores_before != scores_after
    print("MS-E06:", typical_before, typical_after, drop, quality_before, quality_after)

    raw = [2000, 1500, None]
    offline = [2, Fraction(3, 2), 0]
    online = [2000, Fraction(3, 2), None]
    expected = [normalize_weight(value) for value in raw]
    mismatches = [i for i, pair in enumerate(zip(expected, online, strict=True))
                  if pair[0] != pair[1]]
    assert expected == offline and mismatches == [0, 2]
    print("MS-E07 (expected, mismatch indexes):", expected, mismatches)

    ordinary = [0, 3, 8]
    ordinary_single = service_trace(ordinary, 1, 5)
    ordinary_double = service_trace(ordinary, 2, 5)
    assert ordinary_single == ([(0, 3, [0]), (3, 6, [1]), (8, 11, [2])], [3, 3, 3])
    assert ordinary_double == ([(3, 7, [0, 1]), (13, 16, [2])], [7, 4, 8])
    print("MS-E08 (single and double):", ordinary_single, ordinary_double)

    latencies = [3] * 18 + [10, 80]
    p95 = nearest_rank(latencies, Fraction(95, 100))
    p99 = nearest_rank(latencies, Fraction(99, 100))
    throughput = Fraction(len(latencies), 2)
    timely = Fraction(timely_count(latencies, 12), 21)
    assert (p95, p99, throughput, timely) == (10, 80, 10, Fraction(19, 21))
    print("MS-E09 (p95, p99, throughput, timely):", p95, p99, throughput, timely)

    a = Fraction(70, 80)
    b_old, b_new = Fraction(18, 20), Fraction(15, 20)
    all_old, all_new = Fraction(88, 100), Fraction(85, 100)
    assert a == Fraction(7, 8)
    assert all_old - all_new == Fraction(3, 100)
    assert b_old - b_new == Fraction(15, 100)
    print("MS-E10 (A, B before and after, total before and after):", a, b_old, b_new, all_old, all_new)

    burst = [0, 0, 0, 0, 20, 20]
    burst_single = service_trace(burst, 1, 5)
    burst_double = service_trace(burst, 2, 5)
    assert burst_single[1] == [3, 6, 9, 12, 3, 6]
    assert burst_double[1] == [4, 4, 8, 8, 4, 4]
    counts = [timely_count(trace[1], 8)
              for trace in (ordinary_single, ordinary_double, burst_single, burst_double)]
    assert counts == [3, 3, 4, 6]
    print("MS-E11 (burst traces, deadline counts for both traces):", burst_single, burst_double, counts)

    rates = ((Fraction(950, 1000), Fraction(90, 100)), (Fraction(970, 1000), Fraction(86, 100)))
    conditions = [(on_time >= Fraction(96, 100), accuracy >= Fraction(89, 100))
                  for on_time, accuracy in rates]
    assert conditions == [(False, True), (True, False)]
    assert not any(all(row) for row in conditions)
    assert (950 <= 990 <= 1000 and 970 <= 998 <= 1000)
    print("MS-E12 (rates, two gates):", rates, conditions)
    print("PASS: lesson and all 12 exercise checks")


if __name__ == "__main__":
    main()
