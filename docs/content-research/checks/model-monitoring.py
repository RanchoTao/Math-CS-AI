from fractions import Fraction as Q
from itertools import product
from math import ceil, isclose


def report(name, actual, expected):
    assert actual == expected, (name, actual, expected)
    print(f"{name}: {actual}")


def tv(reference, live):
    return sum(abs(Q(a, sum(reference)) - Q(b, sum(live))) for a, b in zip(reference, live)) / 2


def decompose(reference, live):
    def rate_by_group(counts):
        total = sum(n for n, _ in counts)
        return [(Q(n, total), Q(e, n)) for n, e in counts]

    ref_groups = rate_by_group(reference)
    live_groups = rate_by_group(live)
    r_ref = sum(w * r for w, r in ref_groups)
    r_live = sum(w * r for w, r in live_groups)
    combined = list(zip(ref_groups, live_groups))
    r_reweighted = sum(w1 * r0 for (_, r0), (w1, _) in combined)
    effects = (r_reweighted - r_ref, r_live - r_reweighted)
    changes = tuple(r1 - r0 for (_, r0), (_, r1) in combined)
    assert sum(effects) == r_live - r_ref
    return r_ref, r_reweighted, r_live, effects, changes


def merge_labels(rows):
    labels = {}
    duplicates = 0
    for request, model, label in rows:
        key = (request, model)
        if key in labels:
            if labels[key] != label:
                raise ValueError(f"conflicting labels: {key}")
            duplicates += 1
        else:
            labels[key] = label
    return labels, duplicates


def window_score(predictions, labels):
    matched = [(p, labels[key]) for key, p in predictions.items() if key in labels]
    errors = sum(p != y for p, y in matched)
    return Q(len(matched), len(predictions)), Q(errors, len(matched)) if matched else None


def replay(windows, min_samples=40, high=Q(1, 5), low=Q(2, 25)):
    active = False
    count = 0
    events = []
    states = []
    for i, (n, distance) in enumerate(windows, 1):
        if n < min_samples:
            events.append((i, "pending"))
            count = 0
        else:
            extreme = distance <= low if active else distance > high
            count = count + 1 if extreme else 0
            if count == 2:
                active = not active
                events.append((i, "open" if active else "clear"))
                count = 0
        states.append(active)
    return events, states


def main():
    status = decompose([(80, 4), (20, 5)], [(50, 5), (50, 10)])
    report("Example ref, reweighted, live, effects, slice changes", status,
           (Q(9, 100), Q(3, 20), Q(3, 20), (Q(3, 50), Q(0)), (Q(1, 20), Q(-1, 20))))
    tables = tuple((n, e) for n in range(1, 5) for e in range(n + 1))
    ref_live_pairs = 0
    for a0, b0, a1, b1 in product(tables, repeat=4):
        ref, middle, now, (mix, within), _ = decompose([a0, b0], [a1, b1])
        assert ref == Q(a0[1] + b0[1], a0[0] + b0[0])
        assert now == Q(a1[1] + b1[1], a1[0] + b1[0])
        assert mix + within == now - ref and mix == middle - ref
        ref_live_pairs += 1
    report("Derivation tested pairs of two-slice windows", ref_live_pairs, 38416)

    r, c = (60, 38, 2), (45, 41, 14)
    report("MM-E01 reference missing, live missing, delta and TV",
           (Q(r[-1], sum(r)), Q(c[-1], sum(c)), Q(c[-1] - r[-1], sum(r)), tv(r, c)),
           (Q(1, 50), Q(7, 50), Q(3, 25), Q(3, 20)))

    r, c = (60, 30, 10), (45, 30, 25)
    drift = tv(r, c)
    report("MM-E02 TV, strict threshold and minimum samples", (drift, drift > Q(12, 100), min(sum(r), sum(c)) >= 80),
           (Q(3, 20), True, True))

    conditional_prs = ((Q(1, 10), Q(1, 5)), (Q(1, 2), Q(1, 5)))
    risk = tuple(sum(Q(1, 2) * probability for probability in row) for row in conditional_prs)
    report("MM-E03 fixed-prediction errors", risk, (Q(3, 20), Q(7, 20)))

    predictions = dict(enumerate([0, 1, 1, 0, 1], 1))
    feedback = [(1, 0, 3), (2, 0, 4), (3, 1, 7), (5, 1, 6)]
    as_of = [window_score(predictions, {key: y for key, y, at in feedback if at <= cutoff})
             for cutoff in (4, 7)]
    report("MM-E04 coverage and matched error at T=4 and T=7", as_of,
           [(Q(2, 5), Q(1, 2)), (Q(4, 5), Q(1, 4))])

    possible = [Q(6 + k, 100) for k in range(61)]
    report("MM-E05 labeled error and feasible min, max", (Q(6, 40), min(possible), max(possible)),
           (Q(3, 20), Q(3, 50), Q(33, 50)))

    preds = {("r1", "v1"): 0, ("r1", "v2"): 1, ("r2", "v2"): 0}
    labels, duplicates = merge_labels([("r1", "v2", 1), ("r1", "v2", 1), ("r2", "v1", 1)])
    current = {key: y for key, y in preds.items() if key[-1] == "v2"}
    report("MM-E06 v2 score, full coverage and duplicate count",
           (window_score(current, labels), window_score(preds, labels)[0], duplicates),
           ((Q(1, 2), Q(0)), Q(1, 3), 1))
    try:
        merge_labels([("r1", "v2", 0), ("r1", "v2", 1)])
    except ValueError:
        print("MM-E06 conflicting label test: rejected")
    else:
        raise AssertionError("the conflicting label was silently overwritten")

    breakdown = decompose([(60, 6), (40, 8)], [(80, 12), (20, 5)])
    report("MM-E07 ref, reweighted, live, effects and slice changes", breakdown,
           (Q(7, 50), Q(3, 25), Q(17, 100), (Q(-1, 50), Q(1, 20)), (Q(1, 20),)*2))

    windows = list(zip((55, 60, 20, 55, 55, 55, 60, 60, 60),
                       (Q(points, 100) for points in (22, 24, 50, 9, 6, 7, 21, 25, 12))))
    alerts = replay(windows)
    report("MM-E08 event timeline and states", alerts,
           ([(2, "open"), (3, "pending"), (6, "clear"), (8, "open")],
            [False, True, True, True, True, False, False, True, True]))
    assert replay([(40, Q(1, 5)), (40, Q(1, 5))])[0] == []

    by_day = decompose([(75, 15), (25, 15)], [(50, 10), (50, 30)])
    report("MM-E09 prior, reweighted, current and composition", by_day[:4],
           (Q(3, 10), Q(2, 5), Q(2, 5), (Q(1, 10), Q(0))))

    multiple = 1 - Q(99, 100)**20
    assert isclose(float(multiple), 0.1820930624027691, rel_tol=1e-14)
    report("MM-E10 union bound, per-test budget", (20 * Q(1, 100), Q(5, 100) / 20),
           (Q(1, 5), Q(1, 400)))
    print(f"MM-E10 independent joint false alert probability: {float(multiple):.10f}")

    observed = [100] * 19 + [1000]
    ranked = tuple(observed[ceil(p * len(observed)) - 1] for p in (Q(95, 100), Q(99, 100)))
    report("MM-E11 p95, p99, coverage and error with no labels",
           (ranked, window_score(dict.fromkeys(range(20), 0), {})),
           ((100, 1000), (Q(0), None)))

    samples = ((20, 2), (20, 6))
    pooled = Q(sum(wrong for _, wrong in samples), sum(total for total, _ in samples))
    weighted = sum(Q(n, 100) * Q(wrong, sample_n) for n, (sample_n, wrong) in zip((60, 40), samples))
    report("MM-E12 pooled and flow-weighted estimates", (pooled, weighted), (Q(1, 5), Q(9, 50)))

    project = [((98, 2), (98, 2)), ((97, 3), (80, 20)), ((95, 5), (78, 22))]
    prototype = [tv(a, b) for a, b in project]
    report("Project missing-type drift values", prototype, [Q(0), Q(17, 100), Q(17, 100)])
    report("Project example alert actions", replay([(100, d) for d in prototype], high=Q(3, 20))[0],
           [(3, "open")])


if __name__ == "__main__":
    main()
