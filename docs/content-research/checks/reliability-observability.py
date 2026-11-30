"""Recompute reliability-observability examples with synthetic events only."""

from fractions import Fraction
from math import floor


def checked(name, actual, expected):
    assert actual == expected, f"{name}: got {actual!r}, expected {expected!r}"
    print(f"{name}: {actual}")


def burn_rate(events, bad, target):
    if events == 0:
        return None
    return Fraction(bad, events) / (1 - target)


def alert_decision(
    long_window, short_window, target, long_minimum, short_minimum,
    long_threshold, short_threshold,
):
    long_events, long_bad = long_window
    short_events, short_bad = short_window
    long_rate = burn_rate(long_events, long_bad, target)
    short_rate = burn_rate(short_events, short_bad, target)
    if long_events < long_minimum or short_events < short_minimum:
        action = "insufficient"
    elif long_rate >= long_threshold and short_rate >= short_threshold:
        action = "alert"
    else:
        action = "observe"
    return long_rate, short_rate, action


def check_worked_example():
    whole_events, long_events, long_bad, short_events, short_bad = 12_000, 1_800, 27, 500, 4
    target = Fraction(995, 1_000)
    allowed = 1 - target
    budget = allowed * whole_events
    checked("lesson allowance rate, budget and error proportions",
            (allowed, budget, Fraction(long_bad, long_events), Fraction(short_bad, short_events)),
            (Fraction(1, 200), 60, Fraction(3, 200), Fraction(1, 125)))
    long_rate, short_rate, action = alert_decision(
        (long_events, long_bad), (short_events, short_bad), target, 1, 1, 3, 2
    )
    checked("lesson long burn, short burn and decision",
            (long_rate, short_rate, action), (3, Fraction(8, 5), "observe"))
    checked("lesson exact budget spent two ways and estimate by time share",
            (long_bad / budget, long_rate * Fraction(long_events, whole_events),
             long_rate * Fraction(1, 8)),
            (Fraction(9, 20), Fraction(9, 20), Fraction(3, 8)))


def check_event_counting():
    records = [
        ("user", "/lookup", 200, 150),
        ("user", "/lookup", 200, 200),
        ("user", "/lookup", 503, 30),
        ("user", "/lookup", 200, 241),
        ("probe", "/lookup", 200, 40),
        ("user", "/status", 200, 10),
        ("user", "/lookup", 200, 180),
    ]
    eligible = [
        (i, status, elapsed) for i, (actor, route, status, elapsed) in enumerate(records, 1)
        if actor == "user" and route == "/lookup"
    ]
    good_ids = [i for i, status, elapsed in eligible if status == 200 and elapsed <= 200]
    checked("RO-E01 eligible IDs, good IDs and SLI",
            ([row[0] for row in eligible], good_ids, Fraction(len(good_ids), len(eligible))),
            ([1, 2, 3, 4, 7], [1, 2, 7], Fraction(3, 5)))

    n, success, fast_success = 200, 188, 170
    bad = n - fast_success
    failed = n - success
    slow_success = success - fast_success
    checked("RO-E02 availability, success-only speed, combined SLI and bad counts",
            (Fraction(success, n), Fraction(fast_success, success), Fraction(fast_success, n),
             bad, failed, slow_success),
            (Fraction(47, 50), Fraction(85, 94), Fraction(17, 20), 30, 12, 18))
    assert failed + slow_success == bad

    regions = [(18, 20), (1_782, 1_800)]
    regional_sli = [Fraction(good, eligible_count) for good, eligible_count in regions]
    total_good, total_eligible = map(sum, zip(*regions))
    request_average = Fraction(total_good, total_eligible)
    region_average = sum(regional_sli) / len(regional_sli)
    checked("RO-E03 regional, request-weighted and equal-region rates",
            (regional_sli, request_average, region_average),
            ([Fraction(9, 10), Fraction(99, 100)], Fraction(90, 91), Fraction(189, 200)))
    checked("RO-E03 displayed percentage approximations",
            (round(float(request_average * 100), 2), round(float(region_average * 100), 2)),
            (98.90, 94.50))

    n, bad, target = 333, 4, Fraction(99, 100)
    budget = n * (1 - target)
    sli = Fraction(n - bad, n)
    checked("RO-E04 budget, permitted count, SLI, consumption and pass",
            (budget, floor(budget), sli, bad / budget, sli >= target),
            (Fraction(333, 100), 3, Fraction(329, 333), Fraction(400, 333), False))


def check_alerting():
    whole, sub, bad, target = 25_000, 1_000, 15, Fraction(998, 1_000)
    budget = whole * (1 - target)
    rate = burn_rate(sub, bad, target)
    checked("RO-E05 budget, raw ratio, normalized burn, volume share and spending",
            (budget, Fraction(bad, sub), rate, Fraction(sub, whole),
             bad / budget, rate * Fraction(sub, whole), burn_rate(0, 0, target)),
            (50, Fraction(3, 200), Fraction(15, 2), Fraction(1, 25), Fraction(3, 10),
             Fraction(3, 10), None))

    cases = [((200, 8), (40, 1)), ((200, 8), (20, 1)), ((200, 6), (40, 2))]
    actions = [
        alert_decision(long_window, short_window, Fraction(99, 100), 100, 30, 4, 2)
        for long_window, short_window in cases
    ]
    checked("RO-E06 long and short burn rates and actions", actions,
            [(4, Fraction(5, 2), "alert"), (4, 5, "insufficient"), (3, 5, "observe")])
    checked("RO-E06 extension: an empty short window",
            alert_decision((200, 8), (0, 0), Fraction(99, 100), 100, 30, 4, 2),
            (4, None, "insufficient"))
    checked("RO-E06 extension: replay after events arrive",
            alert_decision((200, 8), (40, 1), Fraction(99, 100), 100, 30, 4, 2),
            (4, Fraction(5, 2), "alert"))


def check_telemetry():
    samples = (100, 125, 4, 18)
    increments = [b - a if b >= a else b for a, b in zip(samples, samples[1:])]
    checked("RO-E07 interval counts, reset-aware sum and raw subtraction",
            (increments, sum(increments), samples[-1] - samples[0]), ([25, 4, 14], 43, -82))

    logs = [
        ("A", "edge", "start", "INFO"),
        ("A", "db", "retry", "WARN"),
        ("A", "edge", "timeout_final", "ERROR"),
        ("B", "edge", "start", "INFO"),
        ("B", "edge", "success_final", "INFO"),
        ("C", "cache", "retry", "WARN"),
        ("C", "edge", "success_final", "INFO"),
    ]
    finals = {}
    for trace_id, component, event, _ in logs:
        if component == "edge" and event.endswith("_final"):
            assert trace_id not in finals
            finals[trace_id] = event
    warnings = sum(level in {"WARN", "ERROR"} for _, _, _, level in logs)
    bad = sum(event == "timeout_final" for event in finals.values())
    checked("RO-E08 logs, warning or error logs, unique finals, bads, error ratio and SLI",
            (len(logs), warnings, len(finals), bad, Fraction(bad, len(finals)),
             1 - Fraction(bad, len(finals))),
            (7, 3, 3, 1, Fraction(1, 3), Fraction(2, 3)))

    root = set(range(0, 120))
    cache = set(range(10, 50))
    database = set(range(20, 100))
    union = cache | database
    checked("RO-E09 span lengths, overlap, coverage and uncovered wall time",
            (len(root), len(cache), len(database), len(cache & database),
             (min(union), max(union) + 1), len(union), len(root - union)),
            (120, 40, 80, 30, (10, 100), 90, 30))

    client, good, bad = 120, 108, 3
    resolved = good + bad
    unresolved = client - resolved
    checked("RO-E10 observed count, observed SLI, missing count and global bounds",
            (resolved, Fraction(good, resolved), unresolved, Fraction(good, client),
             Fraction(good + unresolved, client)),
            (111, Fraction(36, 37), 9, Fraction(9, 10), Fraction(39, 40)))


def evaluate_windows(universe, truth, alerts):
    tp = len(truth & alerts)
    fp = len(alerts - truth)
    fn = len(truth - alerts)
    tn = len(universe - truth - alerts)
    return tp, fp, fn, tn, Fraction(tp, tp + fp), Fraction(tp, tp + fn), sorted(truth - alerts)


def check_replay():
    inject, bad, alert, recovered = 0, 2, 7, 13
    alarm_wait, recovery_wait = alert - bad, recovered - inject
    checked("RO-E11 alert and recovery delays, decisions and excess recovery delay",
            (alarm_wait, recovery_wait, alarm_wait <= 5, recovery_wait <= 10, recovery_wait - 10),
            (5, 13, True, False, 3))

    truth = {1, 4, 5}
    universe = set(range(1, 7))
    policies = [{1, 2, 4, 6}, {1, 5}]
    checked("RO-E12 TP, FP, FN, TN, precision, recall, and missed windows",
            [evaluate_windows(universe, truth, policy) for policy in policies],
            [(2, 2, 1, 1, Fraction(1, 2), Fraction(2, 3), [5]),
             (2, 0, 1, 3, 1, Fraction(2, 3), [4])])


def main():
    check_worked_example()
    check_event_counting()
    check_alerting()
    check_telemetry()
    check_replay()


if __name__ == "__main__":
    main()
