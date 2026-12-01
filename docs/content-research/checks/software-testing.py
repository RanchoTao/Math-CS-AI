"""Run the local software-testing examples with the Python standard library."""

from fractions import Fraction
from itertools import product
from random import Random
import unittest


VALID = tuple(range(13))
EXPECTED = [0, 0, 0, 0, 150, 150, 150, 150, 150, 300, 300, 300, 300]


def fee(n, first=4, second=9):
    if not 0 <= n <= 12:
        raise ValueError("quantity outside the order range")
    if n < first:
        return 0
    if n < second:
        return 150
    return 300


def equivalent_fee(n):
    if not 0 <= n <= 12:
        raise ValueError("quantity outside the order range")
    if n < 4:
        return 0
    if n >= 9:
        return 300
    return 150


def internal_branches(n):
    covered = {("n < 4", n < 4)}
    if not n < 4:
        covered.add(("n < 9", n < 9))
    return covered


def changed_on(first, second):
    return {n for n in VALID if fee(n, first, second) != EXPECTED[n]}


class FeeContract(unittest.TestCase):
    def test_rates(self):
        for count, expected in ((0, 0), (3, 0), (4, 150), (8, 150), (9, 300), (12, 300)):
            with self.subTest(count=count):
                self.assertEqual(self.candidate(count), expected)

    def test_invalid_quantities(self):
        for count in (-1, 13):
            with self.subTest(count=count):
                with self.assertRaises(ValueError):
                    self.candidate(count)


def run_contract(candidate):
    cases = [FeeContract(method) for method in ("test_rates", "test_invalid_quantities")]
    for case in cases:
        case.candidate = candidate
    return unittest.TestSuite(cases).run(unittest.TestResult())


def cap(n, maximum):
    return min(max(n, 0), maximum)


def check_cap(candidate):
    range_failures, repeated_failures, unchanged_failures = [], [], []
    for n, maximum in product(range(-3, 9), range(1, 6)):
        result = candidate(n, maximum)
        if not 0 <= result <= maximum:
            range_failures.append((n, maximum))
        if candidate(result, maximum) != result:
            repeated_failures.append((n, maximum))
        if 0 <= n <= maximum and result != n:
            unchanged_failures.append((n, maximum))
    return range_failures, repeated_failures, unchanged_failures


def subtotal(lines):
    return sum(quantity * unit_price for quantity, unit_price in lines)


def random_experiment(draws_per_round, rounds, seed):
    rng = Random(seed)
    hits = 0
    for _ in range(rounds):
        values = [rng.randint(0, 12) for _ in range(draws_per_round)]
        if any(fee(n, first=5) != EXPECTED[n] for n in values):
            hits += 1
    return hits


def boxes_by_repeated_subtraction(count, per_box):
    boxes = 0
    while count > 0:
        boxes += 1
        count -= per_box
    return boxes


def shrink_by_deleting(values, fails):
    result = values.copy()
    history = [result]
    while True:
        for i in range(len(result)):
            candidate = result[:i] + result[i + 1:]
            if fails(candidate):
                result = candidate
                history.append(result)
                break
        else:
            return history


def report(label, result):
    print(f"{label}: {result}")


def main():
    assert [fee(n) for n in VALID] == EXPECTED
    for cut in range(1, 13):
        for shift, witness in ((-1, cut - 1), (1, cut)):
            differences = [n for n in VALID if (n < cut) != (n < cut + shift)]
            assert differences == [witness]
    shifts = [(3, 9), (5, 9), (4, 8), (4, 10)]
    differences = [changed_on(first, second) for first, second in shifts]
    assert differences == [{3}, {4}, {8}, {9}]
    lesson = {3, 4, 8, 9}
    inside = {1, 6, 11}
    assert all(lesson & values for values in differences)
    assert not any(inside & values for values in differences)
    report("Lesson", f"differences by mutant={differences}; boundary suite detects 4; interior suite detects 0")

    partition_examples = [-1, 0, 4, 9, 13]
    results = []
    for n in partition_examples:
        try:
            results.append(fee(n))
        except ValueError:
            results.append("ValueError")
    assert results == ["ValueError", 0, 150, 300, "ValueError"]
    report("ST-E01", list(zip(partition_examples, results)))

    rows = [(count, member, count * (30 if member else 40))
            for count, member in product((1, 2, 3), (False, True))]
    assert rows == [(1, False, 40), (1, True, 30),
                    (2, False, 80), (2, True, 60),
                    (3, False, 120), (3, True, 90)]
    report("ST-E02", rows)

    good = run_contract(fee)
    faulty = run_contract(lambda n: fee(n, first=5))
    assert good.testsRun == faulty.testsRun == 2
    assert good.wasSuccessful()
    assert len(faulty.failures) == 1 and "count=4" in str(faulty.failures[0][0])
    assert not faulty.errors
    report("ST-E03", "contract passes on the original; count=4 fails on the delayed-first-threshold mutant")

    branch_sets = {n: internal_branches(n) for n in (1, 6, 11)}
    assert branch_sets[1] == {("n < 4", True)}
    assert len(set().union(*branch_sets.values())) == 4
    assert [fee(n, second=10) for n in (1, 6, 11)] == [0, 150, 300]
    assert fee(9, second=10) == 150 and fee(9) == 300
    report("ST-E04", "branch outcomes=4/4; second-cut shift detected with n=9")

    eligibility = {(pickup, n): pickup and n <= 3
                   for pickup, n in product((False, True), (3, 4))}
    assert list(eligibility.values()) == [False, False, True, False]
    assert eligibility[(True, 3)] != eligibility[(False, 3)]
    assert eligibility[(True, 3)] != eligibility[(True, 4)]
    report("ST-E05", eligibility)

    inputs = list(product(range(-3, 9), range(1, 6)))
    assert len(inputs) == 60
    assert check_cap(cap) == ([], [], [])
    weak_range, weak_idempotence, weak_preservation = check_cap(lambda n, maximum: 0)
    assert not weak_range and not weak_idempotence and (2, 3) in weak_preservation
    report("ST-E06", f"60 cases; constant zero fails preservation on {len(weak_preservation)} cases")

    lines = [(2, 11), (1, 7)]
    split = [(1, 11), (1, 11), (1, 7)]
    doubled = [(quantity * 2, price) for quantity, price in lines]
    totals = [subtotal(order) for order in (lines, split, doubled)]
    assert totals == [29, 29, 58]
    report("ST-E07", f"original, split, doubled={totals}")

    counts = {}
    for draws in (5, 10):
        exact = 1 - Fraction(12, 13)**draws
        samples = random_experiment(draws, 1000, 2026)
        assert random_experiment(draws, 1000, 2026) == samples
        counts[draws] = (exact, samples)
    assert counts[5][0] == Fraction(122461, 371293)
    assert counts[10][0] > counts[5][0]
    assert fee(4, first=5) != EXPECTED[4]
    report("ST-E08", f"draws -> (theoretical detection, observed hits/1000): {counts}; targeted=1000/1000")

    sample_pairs = list(product(range(9), (1, 2, 3)))
    disagreements = [(n, k, n//k, boxes_by_repeated_subtraction(n, k))
                     for n, k in sample_pairs if n//k != boxes_by_repeated_subtraction(n, k)]
    assert len(sample_pairs) == 27 and len(disagreements) == 10
    assert disagreements[0] == (1, 2, 0, 1)
    assert [sum(row[1] == k for row in disagreements) for k in (1, 2, 3)] == [0, 4, 6]
    assert all(boxes_by_repeated_subtraction(n, k) == (n + k - 1)//k for n, k in sample_pairs)
    report("ST-E09", f"27 comparisons; first disagreement={disagreements[0]}; total=10")

    def fails(values):
        return len(set(values)) != len(values)

    failed = [2, 3, 2, 4]
    reductions = shrink_by_deleting(failed, fails)
    assert reductions == [[2, 3, 2, 4], [2, 2, 4], [2, 2]]
    shortest = reductions[-1]
    assert (len(failed), len(set(failed))) == (4, 3)
    assert (len(shortest), len(set(shortest))) == (2, 1)
    assert all(not fails(shortest[:i] + shortest[i + 1:]) for i in range(len(shortest)))
    report("ST-E10", f"shrink history={reductions}; expected 2, received 1")

    def apply(total, coupon):
        return total - 25 if coupon and total >= 150 else total

    def checkout_before(order, coupon):
        return apply(subtotal(order), False)

    def checkout_after(order, coupon):
        return apply(subtotal(order), coupon)

    order = [(2, 65), (1, 20)]
    assert subtotal(order) == 150 and apply(150, True) == 125
    assert checkout_before(order, True) == 150
    assert checkout_after(order, True) == 125 and checkout_after(order, False) == 150
    report("ST-E11", "units=150/125; buggy integration=150; repaired with/without coupon=125/150")

    assert [equivalent_fee(n) for n in VALID] == EXPECTED
    scores = []
    for test_cases in ({3, 8, 11}, {3, 4, 8, 9, 11}):
        scores.append(Fraction(sum(bool(test_cases & witnesses) for witnesses in differences), len(differences)))
    assert scores == [Fraction(1, 2), 1]
    report("ST-E12", f"mutation detection scores={scores}; equivalent variant excluded")


if __name__ == "__main__":
    main()
