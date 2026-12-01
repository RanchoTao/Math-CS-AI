"""Recompute the network-security example and exercises with synthetic records."""

from collections import Counter
from fractions import Fraction
from itertools import permutations


def replay(policy, lifetime, events):
    """Return the decisions and currently live IDs for an ordered local trace."""
    if lifetime <= 0:
        raise ValueError("lifetime must be positive")
    seen_open_ids = set()
    states = {}
    results = []
    previous = None
    for time, kind, session_id, src, dst, service in events:
        if previous is not None and time < previous:
            raise ValueError("events must be chronological")
        previous = time
        if kind == "j":
            if session_id in seen_open_ids:
                raise ValueError("opening IDs must be unique")
            seen_open_ids.add(session_id)
            if (src, dst, service) in policy:
                states[session_id] = (src, dst, service, time + lifetime)
                results.append("允许开通")
            else:
                results.append("拒绝不在策略")
        elif kind == "r":
            if session_id not in states:
                results.append("拒绝无状态")
                continue
            original_src, original_dst, original_service, expires = states[session_id]
            if time >= expires:
                results.append("拒绝到期")
            elif (src, dst, service) != (original_dst, original_src, original_service):
                results.append("拒绝端点或服务不符")
            else:
                results.append("允许答复")
        else:
            raise ValueError("unknown event kind")
    live = {key for key, (*_, expires) in states.items() if previous < expires}
    return results, live


def first_match(rules, request):
    for rule, expected_src, expected_dst, expected_service, decision in rules:
        if all(
            wanted is None or actual == wanted
            for wanted, actual in zip((expected_src, expected_dst, expected_service), request)
        ):
            return rule, decision
    raise AssertionError("missing default rule")


def tls_toy_check(expected, presented, trusted, timely, proof):
    """Combine already-computed checks for ordinary ASCII DNS names."""
    return (
        trusted
        and timely
        and proof
        and expected.lower().split(".") == presented.lower().split(".")
    )


def window_counts(log, width):
    totals = Counter()
    denied = Counter()
    for time, zone, allowed in log:
        start = time // width * width
        totals[start] += 1
        if not allowed:
            denied[start, zone] += 1
    alerts = sorted(key for key, count in denied.items() if count >= 2)
    rates = {
        start: Fraction(
            sum(count for (start_key, _), count in denied.items() if start_key == start),
            total,
        )
        for start, total in totals.items()
    }
    return denied, alerts, rates


def review_metrics(values, labels, threshold):
    pairs = Counter((value >= threshold, label) for value, label in zip(values, labels))
    tp = pairs[True, True]
    fp = pairs[True, False]
    fn = pairs[False, True]
    tn = pairs[False, False]
    return tp, fp, fn, tn, Fraction(tp, tp + fp), Fraction(tp, tp + fn)


def main():
    policy = {("U", "E", "entry"), ("E", "S", "catalog"), ("S", "D", "read")}
    trace = [
        (0, "j", "x", "U", "E", "entry"),
        (1, "r", "x", "E", "U", "entry"),
        (2, "j", "y", "E", "U", "entry"),
        (3, "r", "x", "E", "U", "catalog"),
        (4, "r", "x", "E", "U", "entry"),
        (5, "j", "z", "S", "D", "read"),
    ]
    decisions, live = replay(policy, 4, trace)
    assert decisions == [
        "允许开通", "允许答复", "拒绝不在策略",
        "拒绝端点或服务不符", "拒绝到期", "允许开通",
    ]
    assert sum(result.startswith("允许") for result in decisions) == 3
    assert live == {"z"}
    # Independently look up earlier openings in the input, without a state table.
    for time_limit in range(1, 7):
        decisions_for_limit, _ = replay(policy, time_limit, trace)
        for index, event in enumerate(trace):
            time, kind, key, src, dst, service = event
            if kind == "r":
                supported = any(
                    opening[1:] == ("j", key, dst, src, service)
                    and (dst, src, service) in policy
                    and time < opening[0] + time_limit
                    for opening in trace[:index]
                )
                assert (decisions_for_limit[index] == "允许答复") is supported
    print("主例", decisions, sorted(live), "允许 3，拒绝 3，复核期限 1–6")

    candidates = set(permutations("TGAD", 2))
    allow = {("T", "G", "display"), ("G", "A", "catalog"), ("A", "D", "read")}
    allow_pairs = {(src, dst) for src, dst, _ in allow}
    assert len(candidates) == 12 and len(candidates - allow_pairs) == 9
    assert allow_pairs == {("T", "G"), ("G", "A"), ("A", "D")}
    assert ("T", "D", "read") not in allow and ("G", "A", "read") not in allow
    print("NS-E01", len(candidates), sorted(allow_pairs), len(candidates - allow_pairs))

    r1 = ("R1", "作业", "归档", None, "拒")
    r2 = ("R2", "作业", "归档", "交付", "允")
    r3 = ("R3", None, None, None, "拒")
    requests = [
        ("作业", "归档", "交付"), ("作业", "归档", "删除"), ("访客", "归档", "交付"),
    ]
    original = [first_match((r1, r2, r3), req) for req in requests]
    revised = [first_match((r2, r1, r3), req) for req in requests]
    assert original == [("R1", "拒"), ("R1", "拒"), ("R3", "拒")]
    assert revised == [("R2", "允"), ("R1", "拒"), ("R3", "拒")]
    print("NS-E02", original, revised)

    removed = ("B", "D", "summary")
    p1 = {("A", "B", "view"), ("B", "C", "fetch"), ("C", "D", "read"), removed}
    p2 = p1 - {removed}
    assert (len(p1), len(p2)) == (4, 3) and p2 - p1 == set()
    assert p1 - p2 == {removed}
    print("NS-E03", len(p1), len(p2), "新增 0")

    p = {("S", "D", "read")}
    events = [
        (0, "j", "x", "S", "D", "read"),
        (1, "r", "y", "D", "S", "read"),
        (2, "r", "x", "D", "S", "read"),
        (3, "r", "x", "D", "S", "read"),
        (4, "j", "z", "D", "S", "read"),
    ]
    results, live = replay(p, 3, events)
    assert results == [
        "允许开通", "拒绝无状态", "允许答复", "拒绝到期", "拒绝不在策略",
    ] and not live
    print("NS-E04", results)

    reply_trace = [(0, "j", "x", "S", "D", "read")]
    reply_trace.extend((t, "r", "x", "D", "S", "read") for t in range(1, 5))
    accepted = [
        [
            event[0] for event, decision in zip(reply_trace, replay(p, limit, reply_trace)[0])
            if decision == "允许答复"
        ]
        for limit in (2, 4)
    ]
    assert accepted == [[1], [1, 2, 3]]
    print("NS-E05", accepted, [len(times) for times in accepted])

    expected = "museum.example.test"
    cases = {
        "A": ("MUSEUM.EXAMPLE.TEST", True, True, True),
        "B": ("archive.example.test", True, True, True),
        "C": (expected, False, True, True),
        "D": (expected, True, False, True),
        "E": (expected, True, True, False),
    }
    accepted_tls = [key for key, values in cases.items() if tls_toy_check(expected, *values)]
    assert accepted_tls == ["A"]
    print("NS-E06", accepted_tls)

    links = [("C", "G"), ("G", "S")]
    protected = [{("C", "G")}, set(links)]
    sizes = [len(set(links) & covered) for covered in protected]
    assert sizes == [1, 2] and all(("C", "G") in covered for covered in protected)
    print("NS-E07", [f"{size}/{len(links)}" for size in sizes])

    log = [
        (0, "A", False), (1, "A", False), (2, "A", True), (5, "A", False),
        (6, "B", False), (8, "B", False), (9, "B", True),
    ]
    denied, alerts, rates = window_counts(log, 5)
    assert denied == {(0, "A"): 2, (5, "A"): 1, (5, "B"): 2}
    assert alerts == [(0, "A"), (5, "B")]
    assert rates == {0: Fraction(2, 3), 5: Fraction(3, 4)}
    print("NS-E08", dict(denied), alerts, {key: str(rate) for key, rate in rates.items()})

    minutes = set(range(4))
    received = {"P": {0, 1, 2, 3}, "Q": {0, 2}}
    ratios = {key: Fraction(len(values & minutes), len(minutes)) for key, values in received.items()}
    combined = Fraction(sum(len(values & minutes) for values in received.values()), len(received) * len(minutes))
    assert ratios == {"P": 1, "Q": Fraction(1, 2)} and combined == Fraction(3, 4)
    assert minutes - received["Q"] == {1, 3}
    print("NS-E09", {key: str(ratio) for key, ratio in ratios.items()}, combined, "Q 缺 1、3")

    values = [0, 1, 2, 3, 4, 5]
    labels = [False, True, False, True, True, True]
    metrics = [review_metrics(values, labels, threshold) for threshold in (2, 4)]
    assert metrics == [
        (3, 1, 1, 1, Fraction(3, 4), Fraction(3, 4)),
        (2, 0, 2, 2, Fraction(1), Fraction(1, 2)),
    ]
    print("NS-E10", [tuple(str(value) for value in record) for record in metrics])

    common = sorted([(10, "A1"), (12, "A2"), (14 - 3, "B1"), (16 - 3, "B2")])
    bounds = (14 - 5, 14 - 1)
    assert common == [(10, "A1"), (11, "B1"), (12, "A2"), (13, "B2")]
    assert bounds == (9, 13) and bounds[0] < 12 < bounds[1]
    print("NS-E11", common, bounds)

    publish = ("A", "D", "publish")
    groups = {("K", "D", "read"): 2, publish: 3, ("M", "D", "audit"): 2}
    old_policy = set(groups)
    new_policy = old_policy - {publish}
    all_openings = [
        (index, "j", str(index), *entry)
        for index, entry in enumerate(entry for entry, count in groups.items() for _ in range(count))
    ]
    before, after, restored = [
        replay(version, 3, all_openings)[0] for version in (old_policy, new_policy, old_policy)
    ]
    changes = Counter(event[3:] for event, a, b in zip(all_openings, before, after) if a != b)
    counts = [outcome.count("允许开通") for outcome in (before, after, restored)]
    assert changes == {publish: 3} and counts == [7, 4, 7] and restored == before
    print("NS-E12", counts, dict(changes))


if __name__ == "__main__":
    main()
