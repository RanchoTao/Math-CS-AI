"""Check the synthetic invitation, network, and measurement exercises exactly."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path


VERTICES = frozenset("ABCDE")
EDGES = ("AB", "AC", "BC", "CD", "DE")
NEIGHBORS = {
    vertex: frozenset(edge.replace(vertex, "") for edge in EDGES if vertex in edge)
    for vertex in VERTICES
}
MAIN = {
    "H": {1: (8, 12), 0: (3, 4)},
    "L": {1: (1, 4), 0: (4, 12)},
}


def standardized_rate(table, weights, arm):
    return sum(weight * F(*table[group][arm]) for group, weight in weights.items())


def pooled_rate(table, arm):
    rates = [stratum[arm] for stratum in table.values()]
    return F(sum(total for total, _ in rates), sum(size for _, size in rates))


def exposed(vertex, active):
    adjacent = NEIGHBORS[vertex]
    return F(len(adjacent & active), len(adjacent)) if adjacent else F(0)


def sync_trace(seed, threshold):
    current = frozenset(seed)
    trace = [current]
    while True:
        following = current | {v for v in VERTICES - current if exposed(v, current) >= threshold}
        if following == current:
            return trace
        trace.append(following)
        current = following


def async_pass(seed, threshold, order):
    active = set(seed)
    for node in order:
        if node not in active and exposed(node, active) >= threshold:
            active.add(node)
    return frozenset(active)


def check_page_numbering():
    root = Path(__file__).resolve().parents[3]
    page = json.loads((root / "content/pages/computational-social-science.json").read_text(encoding="utf-8"))
    assert len(page["exercises"]) == 12
    for i, exercise in enumerate(page["exercises"], 1):
        question, answer, check = exercise["description"].splitlines()
        assert question.startswith(f"CSS-E{i:02d}｜题目：")
        assert answer.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_page_numbering()
    equal = {"H": F(1, 2), "L": F(1, 2)}
    pooled = (pooled_rate(MAIN, 1), pooled_rate(MAIN, 0))
    adjusted = (standardized_rate(MAIN, equal, 1), standardized_rate(MAIN, equal, 0))
    assert pooled == (F(9, 16), F(7, 16)) and pooled[0] - pooled[1] == F(1, 8)
    assert adjusted == (F(11, 24), F(13, 24)) and adjusted[0] - adjusted[1] == F(-1, 12)
    assert all(F(*stratum[1]) - F(*stratum[0]) == F(-1, 12) for stratum in MAIN.values())
    group_h_shares = [F(MAIN["H"][arm][1], sum(group[arm][1] for group in MAIN.values()))
                      for arm in (1, 0)]
    assert group_h_shares == [F(12, 16), F(4, 16)]
    print("lesson: pooled +1/8; two stratum contrasts -1/12; standardized risks 11/24 and 13/24")

    log_h = [f"H{i}" for i in range(12)] + ["H0", "H1", "H2"]
    log_l = [f"L{i}" for i in range(8)] + ["L0", "L1"]
    assert (len(log_h), len(log_l)) == (15, 10)
    assert (F(len(set(log_h)), 20), F(len(set(log_l)), 20)) == (F(3, 5), F(2, 5))
    assert F(len(set(log_h + log_l)), 40) == F(1, 2)
    print("CSS-E01: 25 records, 20 distinct logged people; rates 3/5,2/5,1/2")

    alternatives = {"H": {1: (8, 10), 0: (6, 10)}, "L": {1: (3, 10), 0: (4, 10)}}
    weights = {"H": F(1, 4), "L": F(3, 4)}
    for weight_set, expected in ((equal, F(1, 20)), (weights, F(-1, 40))):
        difference = standardized_rate(alternatives, weight_set, 1) - standardized_rate(alternatives, weight_set, 0)
        assert difference == expected
    print("CSS-E02: effect contrast +1/20 at equal weights, -1/40 at 1/4 and 3/4")

    support = {"H": {1: (3, 6), 0: (0, 0)}, "L": {1: (1, 4), 0: (2, 4)}}
    assert support["H"][0][1] == 0
    assert standardized_rate(support, equal, 1) == F(3, 8)
    untreated = [F(1, 4) + F(1, 2) * missing_risk for missing_risk in (0, 1)]
    assert untreated == [F(1, 4), F(3, 4)]
    assert sorted(F(3, 8) - risk for risk in untreated) == [F(-3, 8), F(1, 8)]
    print("CSS-E03: missing cell; arm-zero range [1/4,3/4], contrast range [-3/8,1/8]")

    response = (1, 1, 0, 0)
    randomization = Counter()
    for treated in combinations(range(4), 2):
        successes = sum(response[i] for i in treated)
        contrast = F(successes, 2) - F(sum(response) - successes, 2)
        randomization[contrast] += 1
    assert randomization == {-1: 1, 0: 4, 1: 1}
    assert (F(randomization[1], 6), F(randomization[-1] + randomization[1], 6)) == (F(1, 6), F(1, 3))
    print("CSS-E04: six assignments give -1,0,1 counts 1,4,1; exact tails 1/6,1/3")

    assignment = (1, 1, 0, 0)
    worlds = (
        ((0, 1), (0, 0), (1, 1), (0, 1)),
        ((1, 1), (1, 0), (1, 0), (0, 0)),
    )
    for table, expected in zip(worlds, (F(1, 2), F(-1, 2))):
        assert tuple(row[a] for row, a in zip(table, assignment)) == (1, 0, 1, 0)
        assert F(sum(y1 - y0 for y0, y1 in table), len(table)) == expected
    print("CSS-E05: same observations are compatible with opposite causal effects +1/2 and -1/2")

    degrees = [len(NEIGHBORS[v]) for v in sorted(VERTICES)]
    assert degrees == [2, 2, 3, 2, 1] and F(sum(degrees), 5) == 2
    density = F(len(EDGES), len(list(combinations(VERTICES, 2))))
    links = sum(set(edge) <= NEIGHBORS["C"] for edge in EDGES)
    assert density == F(1, 2) and F(links, 3) == F(1, 3)
    print("CSS-E06: degrees 2,2,3,2,1; mean 2; density 1/2; C clustering 1/3")

    match_counts = {
        "".join(red): sum((edge[0] in red) == (edge[1] in red) for edge in EDGES)
        for red in combinations(sorted(VERTICES), 3)
    }
    assert len(match_counts) == 10 and match_counts["ABC"] == 4
    assert F(sum(match_counts.values()), len(match_counts)) == 2
    assert F(sum(count >= 4 for count in match_counts.values()), len(match_counts)) == F(1, 10)
    print("CSS-E07: observed same-label edges 4/5, random-label mean 2/5, tail 1/10")

    exposures = [exposed("C", frozenset(group)) for group in ("AD", "AE")]
    assert all("C" not in group for group in ("AD", "AE"))
    assert exposures == [F(2, 3), F(1, 3)]
    assert [int(value >= F(1, 2)) for value in exposures] == [1, 0]
    print("CSS-E08: C stays untreated while neighbor exposure changes 2/3 -> 1/3 and response 1 -> 0")

    threshold = F(1, 2)
    trace = sync_trace("A", threshold)
    assert trace == list(map(frozenset, ("A", "AB", "ABC", "ABCD", "ABCDE")))
    assert sync_trace("A", F(2, 3)) == [frozenset("A")]
    print("CSS-E09: synchronous cascade takes four active rounds at 1/2; at 2/3 it stops immediately")

    forward = async_pass("A", threshold, "BCDE")
    reverse = async_pass("A", threshold, "EDCB")
    assert (forward, reverse) == (frozenset("ABCDE"), frozenset("AB"))
    print("CSS-E10: first sequential pass ends with 5 or 2 active nodes depending on order")

    possibilities = [(part_a, part_b) for part_a in (0, 1) for part_b in range(20) if part_a + part_b == 12]
    assert possibilities == [(0, 12), (1, 11)]
    assert [part_a for part_a, part_b in possibilities if part_b == 11] == [1]
    print("CSS-E11: total 12 alone permits 0 or 1; revealing group count 11 isolates the single bit")

    predicted_truth = {
        "H": ((1, 1), (1, 1), (1, 0), (0, 0)),
        "L": ((1, 1), (1, 0), (0, 1), (0, 0)),
    }
    totals = Counter(pair for group in predicted_truth.values() for pair in group)
    assert [totals[key] for key in ((1, 1), (1, 0), (0, 1), (0, 0))] == [3, 2, 1, 2]
    assert F(totals[1, 1], totals[1, 1] + totals[1, 0]) == F(3, 5)
    assert F(totals[1, 1], totals[1, 1] + totals[0, 1]) == F(3, 4)
    for key, expected in (("H", (F(2, 3), F(1))), ("L", (F(1, 2), F(1, 2)))):
        pairs = predicted_truth[key]
        tp = sum(prediction == truth == 1 for prediction, truth in pairs)
        assert (F(tp, sum(p for p, _ in pairs)), F(tp, sum(y for _, y in pairs))) == expected
    assert F(totals[1, 1] + totals[0, 0], 8) == F(5, 8)
    print("CSS-E12: precision 3/5, recall 3/4, accuracy 5/8; group precision/recall 2/3,1 and 1/2,1/2")

    assert len(sync_trace("E", threshold)[-1]) == 2
    assert all(earlier < later for earlier, later in zip(trace, trace[1:]))
    print("project: at fixed threshold 1/2, seeding A or E reaches 5 or 2 nodes")


if __name__ == "__main__":
    main()
