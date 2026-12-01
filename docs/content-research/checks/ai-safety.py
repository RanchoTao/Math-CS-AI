"""Verify the worked example and exercises using synthetic records only."""

from collections import Counter
from fractions import Fraction as F
from itertools import product


def residual(route, severity, corrected, maximum):
    if route not in {"auto", "review", "hold"}:
        raise ValueError("unknown route")
    if severity is not None and not 0 <= severity <= maximum:
        raise ValueError("severity outside the scoring interval")
    if route == "review" and not isinstance(corrected, bool):
        raise ValueError("review records require a correction flag")
    if route == "hold" or (route == "review" and corrected):
        return 0
    return severity


def interval(known_sum, unknown, count, maximum):
    return F(known_sum, count), F(known_sum + unknown * maximum, count)


def summarize(records, maximum):
    if not records:
        raise ValueError("no records")
    remaining = [residual(*record, maximum) for record in records]
    known_sum = sum(value for value in remaining if value is not None)
    unknown = remaining.count(None)
    return known_sum, unknown, interval(known_sum, unknown, len(records), maximum)


def replay_queue(arrivals, capacity):
    backlog = 0
    rows = []
    for count in arrivals:
        pending = backlog + count
        completed = min(pending, capacity)
        backlog = pending - completed
        rows.append((completed, backlog))
    return rows


def consecutive_counts(conditions):
    streak = 0
    counts = []
    for condition in conditions:
        streak = streak + 1 if condition else 0
        counts.append(streak)
    return counts


def main():
    rows = [
        ("auto", 0, None), ("auto", 0, None), ("auto", 3, None),
        ("auto", 0, None), ("auto", 1, None), ("review", 4, True),
        ("review", 0, False), ("review", 2, False), ("hold", 5, None),
        ("hold", 0, None),
    ]
    n = len(rows)
    branch_scores = Counter()
    for route, severity, _ in rows:
        branch_scores[route] += severity
    assert branch_scores == {"auto": 4, "review": 6, "hold": 5}
    residuals = [residual(*row, 5) for row in rows]
    known_sum, unknown, risk_range = summarize(rows, 5)
    baseline_loss = F(sum(severity for _, severity, _ in rows), n)
    assert (n, known_sum, unknown) == (10, 6, 0)
    assert baseline_loss == F(3, 2) and risk_range == (F(3, 5), F(3, 5))
    reduction = baseline_loss - risk_range[0]
    assert reduction == F(9, 10) and reduction / baseline_loss == F(3, 5)
    auto_count = sum(route == "auto" for route, _, _ in rows)
    assert F(auto_count, n) == F(1, 2)
    print("Example: baseline 1.5, residual 0.6, relative reduction 60%, auto coverage 50%")

    # These counters are independent observations for the four synthetic failure clues.
    old_format, new_format = {"text"}, {"text", "wide"}
    throughput_before, throughput_after = (30, 24), (34, 20)
    fields_before, fields_after = {"label", "shelf"}, {"label"}
    arrivals, completed = 5, 3
    signals = (
        new_format - old_format == {"wide"},
        throughput_after[0] > throughput_before[0] and throughput_after[1] < throughput_before[1],
        fields_before - fields_after == {"shelf"},
        arrivals > completed,
    )
    assert signals == (True, True, True, True)
    print("AIS-E01: changed format, proxy disagreement, missing field, review backlog signals")

    baseline_count = sum(severity > 0 for _, severity, _ in rows)
    remaining_count = sum(result > 0 for result in residuals)
    review_errors = [row for row in rows if row[0] == "review" and row[1] > 0]
    corrected = [row for row in review_errors if row[2]]
    assert (F(baseline_count, n), F(remaining_count, n)) == (F(1, 2), F(3, 10))
    assert F(baseline_count, n) * F(sum(branch_scores.values()), baseline_count) == baseline_loss
    assert F(remaining_count, n) * F(known_sum, remaining_count) == risk_range[0]
    assert F(len(corrected), len(review_errors)) == F(1, 2)
    assert F(sum(row[1] for row in corrected), sum(row[1] for row in review_errors)) == F(2, 3)
    print("AIS-E02: baseline 5/10, residual 3/10, review corrections 1/2 by count and 2/3 by severity")

    changed = rows.copy()
    changed[2] = ("review", 3, True)
    counts = Counter(route for route, _, _ in changed)
    assert counts == {"auto": 4, "review": 4, "hold": 2}
    auto_errors = sum(route == "auto" and severity > 0 for route, severity, _ in changed)
    remaining = [residual(*row, 5) for row in changed]
    assert F(counts["auto"], n) == F(4, 10) and F(auto_errors, counts["auto"]) == F(1, 4)
    assert F(sum(value > 0 for value in remaining), n) == F(2, 10)
    assert F(sum(remaining), n) == F(3, 10) and counts["review"] - 3 == 1
    print("AIS-E03: auto coverage 4/10, auto error 1/4, global errors 2/10, severity 3/10")

    lower, upper = interval(6, 2, 12, 5)
    completed = [F(6 + a + b, 12) for a, b in product(range(6), repeat=2)]
    assert (lower, upper) == (min(completed), max(completed)) == (F(1, 2), F(4, 3))
    lower_after, upper_after = interval(6 + 4, 1, 12, 5)
    assert (lower_after, upper_after) == (F(5, 6), F(5, 4))
    assert lower < 1 < upper and lower_after < 1 < upper_after
    print("AIS-E04: missing-score ranges [1/2, 4/3] then [5/6, 5/4]; both straddle 1")

    induced = residuals.copy()
    induced[6] = 3
    assert residuals[6] == 0 and sum(induced) == 9
    holding_cost = F(1, 2) * sum(route == "hold" for route, _, _ in rows)
    assert holding_cost == 1 and F(sum(induced), n) == F(9, 10)
    assert (sum(induced) + holding_cost) / n == 1
    print("AIS-E05: induced-error residual 9/10; hold cost 1 point; combined average 1")

    rates = (F(8, 100), F(8, 20))
    pooled = F(16, 120)
    mix = (F(3, 4), F(1, 4))
    assert rates == (F(8, 100), F(2, 5)) and pooled == F(2, 15)
    assert [rate >= F(1, 5) for rate in rates] == [False, True] and pooled < F(1, 5)
    assert sum(p * rate for p, rate in zip(mix, rates)) == F(16, 100)
    print("AIS-E06: standard 8%, rare 40%, pooled 2/15, scenario 16%; only rare slice alerts")

    fixture = [
        ("auto", 2, None), ("review", 5, True), ("review", 3, False),
        ("hold", 4, None), ("review", None, False),
    ]
    assert summarize(fixture, 5) == (5, 1, (1, 2))
    for invalid in ([], [("other", 1, None)], [("auto", 6, None)], [("review", 1, None)]):
        try:
            summarize(invalid, 5)
        except ValueError:
            continue
        raise AssertionError("invalid fixture incorrectly accepted")
    print("AIS-E07: known 5, unknown 1, range [1, 2]; malformed records rejected")

    arrivals = (2, 5, 1, 4)
    queue = replay_queue(arrivals, 3)
    assert queue == [(2, 0), (3, 2), (3, 0), (3, 1)]
    alert = [i for i, (_, backlog) in enumerate(queue, 1) if backlog > 1]
    assert alert == [2]
    assert sum(arrivals) - sum(completed for completed, _ in queue) == queue[-1][1] == 1
    print("AIS-E08: completions 2,3,3,3 and backlogs 0,2,0,1; trigger at window 2")

    old_routes, new_routes = (14, 5, 1), (10, 8, 2)
    old_errors, new_errors = (3, 0), (1, 1)
    assert sum(old_routes) == sum(new_routes) == 20
    assert F(sum(old_errors), 20) == F(15, 100) and F(sum(new_errors), 20) == F(1, 10)
    assert F(old_routes[0], 20) == F(7, 10) and F(new_routes[0], 20) == F(1, 2)
    assert new_routes[1] - 7 == 1
    print("AIS-E09: residual 15% -> 10%, auto coverage 70% -> 50%; review demand exceeds capacity by 1")

    request_counts = (2, 8, 9, 1)
    pending_labels = (0, 4, 5, 0)
    rates = [F(count, 20) for count in request_counts]
    assert rates == [F(1, 10), F(2, 5), F(9, 20), F(1, 20)]
    streaks = consecutive_counts(rate >= F(35, 100) for rate in rates)
    assert streaks == [0, 1, 2, 0] and streaks.index(2) + 1 == 3
    assert sum(pending_labels) == 9
    print("AIS-E10: review rates 10%, 40%, 45%, 5%, first alert 3, total labels pending 9")

    windows = [(1, 0), (0, 2), (1, 0), (0, 0)]
    streaks = consecutive_counts(errors <= 1 and missing == 0 for errors, missing in windows)
    assert streaks == [1, 0, 1, 2] and streaks.index(2) + 1 == 4
    print("AIS-E11: run lengths 1, 0, 1, 2; restoration at end of window 4")

    known, maximum, target = F(2, 5), F(5), F(7, 10)
    for weight, expected in [(F(1, 20), (F(38, 100), F(63, 100))),
                             (F(1, 5), (F(32, 100), F(132, 100)))]:
        assert ((1 - weight) * known, (1 - weight) * known + weight * maximum) == expected
    largest_weight = (target - known) / (maximum - known)
    assert largest_weight == F(3, 46) and round(100 * float(largest_weight), 2) == 6.52
    assert (1 - largest_weight) * known + largest_weight * maximum == target
    print("AIS-E12: intervals [0.38, 0.63] and [0.32, 1.32]; max weight 3/46 (~6.52%)")


if __name__ == "__main__":
    main()
