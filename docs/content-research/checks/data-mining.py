"""Recompute the data mining lesson and exercises using only Python's standard library."""

from fractions import Fraction
from itertools import combinations
import sqlite3


def count(transactions, items):
    return sum(items <= row for row in transactions)


def metrics(total, left_count, right_count, joint_count):
    support = Fraction(joint_count, total)
    confidence = Fraction(joint_count, left_count)
    lift = confidence / Fraction(right_count, total)
    return support, confidence, lift


def apriori(transactions, minimum_count):
    items = sorted(set().union(*transactions))
    candidates = {frozenset((item,)) for item in items}
    frequent = {}
    counted = []
    while candidates:
        level = {candidate: count(transactions, candidate) for candidate in candidates}
        counted.append(level)
        previous = {candidate for candidate, number in level.items() if number >= minimum_count}
        frequent.update({candidate: level[candidate] for candidate in previous})
        candidates = set()
        for left, right in combinations(previous, 2):
            union = left | right
            if len(union) != len(left) + 1:
                continue
            if all(union - {item} in previous for item in union):
                candidates.add(union)
    return frequent, counted


def exhaustive(transactions, minimum_count):
    items = sorted(set().union(*transactions))
    frequent = {}
    for size in range(1, len(items) + 1):
        for group in combinations(items, size):
            support = count(transactions, frozenset(group))
            if support >= minimum_count:
                frequent[frozenset(group)] = support
    return frequent


def display(itemsets):
    return {"".join(sorted(items)): support for items, support in sorted(
        itemsets.items(), key=lambda entry: (len(entry[0]), sorted(entry[0])))}


def squared_distance(first, second):
    return sum((a - b)**2 for a, b in zip(first, second))


def within_squares(groups):
    total = Fraction(0)
    for group in groups:
        center = Fraction(sum(group), len(group))
        total += sum((point - center)**2 for point in group)
    return total


def neighbor_scores(positions, k):
    return [sorted(abs(value - other) for j, other in enumerate(positions) if j != i)[k - 1]
            for i, value in enumerate(positions)]


def report(label, result):
    print(f"{label}: {result}")


def main():
    lesson = list(map(set, ("ABC", "AB", "AC", "BC", "A", "AB", "B", "AD")))
    counts = [count(lesson, set(items)) for items in ("A", "B", "C", "D", "AB", "AC", "BC", "ABC")]
    assert counts == [6, 5, 3, 1, 3, 2, 2, 1]
    supporting_ids = [i for i, row in enumerate(lesson, 1) if {"A", "B"} <= row]
    assert supporting_ids == [1, 2, 6]
    baseline = Fraction(counts[0], 8) * Fraction(counts[1], 8)
    assert baseline == Fraction(15, 32)
    forward = metrics(8, counts[0], counts[1], counts[4])
    reverse = metrics(8, counts[1], counts[0], counts[4])
    assert forward == (Fraction(3, 8), Fraction(1, 2), Fraction(4, 5))
    assert reverse == (Fraction(3, 8), Fraction(3, 5), Fraction(4, 5))
    lesson_sets, lesson_counted = apriori(lesson, 3)
    assert lesson_sets == exhaustive(lesson, 3)
    assert display(lesson_sets) == {"A": 6, "B": 5, "C": 3, "AB": 3}
    report("Lesson", f"counts={counts}; joint IDs={supporting_ids}; rules={forward}, {reverse}")

    counterexample = [{"A", "B", "C"}, {"B"}]
    confidence_b_c = Fraction(count(counterexample, {"B", "C"}), count(counterexample, {"B"}))
    confidence_ab_c = Fraction(count(counterexample, {"A", "B", "C"}), count(counterexample, {"A", "B"}))
    assert (confidence_b_c, confidence_ab_c) == (Fraction(1, 2), 1)
    report("Misconception", "B->C confidence=1/2; AB->C confidence=1")

    db = sqlite3.connect(":memory:")
    with db:
        db.execute("CREATE TABLE activities(id TEXT PRIMARY KEY)")
        db.execute("CREATE TABLE details(id TEXT, item TEXT)")
        db.executemany("INSERT INTO activities VALUES (?)", ((i,) for i in ("u1", "u2", "u3", "u4")))
        db.executemany("INSERT INTO details VALUES (?, ?)", (
            ("u1", "A"), ("u1", "A"), ("u1", "B"), ("u2", "B"), ("u2", "C"), ("u4", "A"),
        ))
        rows = db.execute(
            "SELECT a.id, d.item FROM activities AS a "
            "LEFT JOIN (SELECT DISTINCT id, item FROM details) AS d USING (id) "
            "ORDER BY a.id, d.item"
        ).fetchall()
    db.close()
    grouped = {}
    for activity, item in rows:
        grouped.setdefault(activity, set())
        if item is not None:
            grouped[activity].add(item)
    assert list(grouped.values()) == [{"A", "B"}, {"B", "C"}, set(), {"A"}]
    e1 = metrics(len(grouped), *(count(grouped.values(), set(s)) for s in ("A", "B", "AB")))
    assert e1 == (Fraction(1, 4), Fraction(1, 2), 1)
    report("DM-E01", f"left join preserved {len(grouped)} activities; metrics={e1}")

    raw = [["X", "X", "Z"], ["Y"], ["X", "Y"], [], ["X", "Z"]]
    transactions = [set(row) for row in raw]
    ordered_candidates = ("X", "Y", "Z", "XY", "XZ", "YZ")
    actual = [count(transactions, set(s)) for s in ordered_candidates]
    assert actual == [3, 2, 2, 1, 2, 0]
    permuted = [set(reversed(row)) for row in reversed(raw)]
    assert actual == [count(permuted, set(s)) for s in ordered_candidates]
    frequent = [s for s, n in zip(ordered_candidates, actual) if n >= 2]
    assert frequent == ["X", "Y", "Z", "XZ"]
    assert Fraction(actual[4], len(transactions)) == Fraction(2, 5)
    report("DM-E02", f"counts={actual}; frequent={frequent}; support(XZ)=2/5")

    ab, ba = metrics(20, 12, 6, 5), metrics(20, 6, 12, 5)
    assert ab == (Fraction(1, 4), Fraction(5, 12), Fraction(25, 18))
    assert ba == (Fraction(1, 4), Fraction(5, 6), Fraction(25, 18))
    selected = [rule for rule, (support, confidence, _) in (("A->B", ab), ("B->A", ba))
                if support >= Fraction(1, 5) and confidence >= Fraction(3, 4)]
    assert selected == ["B->A"]
    report("DM-E03", f"A->B={ab}; B->A={ba}; accepted={selected}")

    frequent_at_two, counted_at_two = apriori(lesson, 2)
    abc = frozenset("ABC")
    assert frequent_at_two == exhaustive(lesson, 2)
    assert counted_at_two[2] == {abc: 1} and abc not in frequent_at_two
    assert len(lesson_counted) == 2 and abc not in lesson_sets
    report("DM-E04", f"threshold 2 counts {display(counted_at_two[2])}; threshold 3 prunes ABC")

    baskets = list(map(set, ("ABC", "ABD", "ACD", "BCD", "AB", "CD")))
    frequent, counted = apriori(baskets, 2)
    assert frequent == exhaustive(baskets, 2)
    assert display(frequent) == {"A": 4, "B": 4, "C": 4, "D": 4, "AB": 3, "AC": 2,
                                 "AD": 2, "BC": 2, "BD": 2, "CD": 3}
    assert display(counted[2]) == {"ABC": 1, "ABD": 1, "ACD": 1, "BCD": 1}
    higher, higher_counted = apriori(baskets, 3)
    assert higher == exhaustive(baskets, 3)
    assert display(higher) == {"A": 4, "B": 4, "C": 4, "D": 4, "AB": 3, "CD": 3}
    assert len(higher_counted) == 2
    report("DM-E05", f"frequent={display(frequent)}; third level={display(counted[2])}; threshold 3={display(higher)}")

    discovered, repeated = metrics(100, 1, 20, 1), metrics(100, 2, 20, 0)
    assert discovered == (Fraction(1, 100), 1, 5)
    assert repeated == (0, 0, 0)
    report("DM-E06", f"discovery={discovered}; independent window={repeated}")

    morning = (20, 15, 16, 11)
    evening = (20, 4, 5, 0)
    pooled = tuple(a + b for a, b in zip(morning, evening))
    assert pooled == (40, 19, 21, 11)
    lifts = [metrics(*sample)[2] for sample in (morning, evening, pooled)]
    assert lifts == [Fraction(11, 12), 0, Fraction(440, 399)]
    report("DM-E07", f"lifts morning, evening, pooled={lifts}")

    a, b, c = (0, 0), (1, 8), (5, 1)
    before = [squared_distance(a, point) for point in (b, c)]
    after = [squared_distance(a, (x, Fraction(y, 4))) for x, y in (b, c)]
    assert before == [65, 26] and after == [5, Fraction(401, 16)]
    report("DM-E08", f"squared distances before={before}; after={after}")

    points = [0, 1, 2, 8, 9, 10]
    scores = [within_squares(partition) for partition in (
        [points], [points[:3], points[3:]], [[point] for point in points],
    )]
    assert scores == [100, 4, 0]
    report("DM-E09", f"within-group squared-error sums={scores}")

    points = [0, 1, 1, 3, 9]
    names = "ABCDE"
    second_scores = neighbor_scores(points, 2)
    assert second_scores == [1, 1, 1, 2, 8]
    strict = [name for name, score in zip(names, second_scores) if score > 2]
    inclusive = [name for name, score in zip(names, second_scores) if score >= 2]
    assert (strict, inclusive) == (["E"], ["D", "E"])
    first_scores = neighbor_scores(points, 1)
    assert first_scores == [1, 0, 0, 2, 6]
    report("DM-E10", f"k=2 scores={second_scores}; flags={strict}, {inclusive}; k=1 scores={first_scores}")

    artificial_scores = dict(zip("ABCDEF", (8, 6, 5, 4, 2, 1)))
    known = {"A", "D"}
    flagged = (
        {name for name, score in artificial_scores.items() if score > 5},
        {name for name, score in artificial_scores.items() if score >= 4},
    )
    results = []
    for selection in flagged:
        hit = len(selection & known)
        results.append((len(selection), hit, len(selection - known), len(known - selection),
                        Fraction(hit, len(selection)), Fraction(hit, len(known))))
    assert flagged == ({"A", "B"}, {"A", "B", "C", "D"})
    assert results == [(2, 1, 1, 1, Fraction(1, 2), Fraction(1, 2)),
                       (4, 2, 2, 0, Fraction(1, 2), 1)]
    report("DM-E11", f"reviews, TP, FP, FN, precision, recall={results}")

    references = {"L": [1, 2, 3], "H": [7, 8, 9]}
    joint_reference = references["L"] + references["H"]
    conditional = [min(abs(8 - value) for value in reference) for reference in references.values()]
    pooled = [min(abs(8 - value) for value in joint_reference) for _ in references]
    assert conditional == [5, 0] and pooled == [0, 0]
    assert [name for name, score in zip(references, conditional) if score > 2] == ["L"]
    assert [name for name, score in zip(references, pooled) if score > 2] == []
    report("DM-E12", f"conditional scores={conditional}; pooled scores={pooled}")


if __name__ == "__main__":
    main()
