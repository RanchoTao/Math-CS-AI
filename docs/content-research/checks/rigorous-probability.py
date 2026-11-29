"""Recompute the worked example and exercise fixtures using exact arithmetic."""

from fractions import Fraction as F
from itertools import product
from math import comb, prod


def integral(values, weights, indices):
    return sum((values[i] * weights[i] for i in indices), F(0))


def block_means(values, weights, partition, zero=0):
    means = []
    for block in partition:
        mass = sum(weights[i] for i in block)
        means.append(integral(values, weights, block) / mass if mass else F(zero))
    return tuple(means)


def expand(means, partition, size):
    values = [F(0)] * size
    for mean, block in zip(means, partition):
        for i in block:
            values[i] = mean
    return tuple(values)


def check_conditional_integrals(values, estimate, weights, partition):
    for selected in product((False, True), repeat=len(partition)):
        event = [i for take, block in zip(selected, partition) if take for i in block]
        assert integral(values, weights, event) == integral(estimate, weights, event)


def law(values, weights):
    result = {}
    for value, weight in zip(values, weights):
        result[value] = result.get(value, F(0)) + weight
    return result


def cdf(values, weights, t):
    return sum((weight for value, weight in zip(values, weights) if value <= t), F(0))


def summarize_joint(values, table):
    row_count, col_count = len(table), len(table[0])
    rows = tuple(map(sum, table))
    cols = tuple(sum(row[j] for row in table) for j in range(col_count))
    column_integrals = tuple(
        sum(values[i] * table[i][j] for i in range(row_count)) for j in range(col_count)
    )
    means = tuple(total / mass if mass else F(0) for total, mass in zip(column_integrals, cols))
    assert tuple(mean * mass for mean, mass in zip(means, cols)) == column_integrals
    independent = all(
        table[i][j] == rows[i] * cols[j] for i in range(row_count) for j in range(col_count)
    )
    return rows, cols, means, independent, sum(column_integrals)


def main():
    weights = tuple(F(w, 12) for w in (1, 2, 3, 4, 2, 0))
    values = (-2, 3, 6, -1, 5, 77)
    fine = ((0, 1), (2, 3), (4,), (5,))
    coarse = ((0, 1, 2, 3), (4, 5))
    universe = range(len(values))
    assert sum(weights) == 1
    assert tuple(sum(weights[i] for i in block) for block in fine) == (
        F(3, 12), F(7, 12), F(2, 12), F(0)
    )
    assert tuple(sum(weights[i] for i in block) for block in coarse) == (F(10, 12), F(2, 12))
    assert tuple(integral(values, weights, block) for block in fine) == (
        F(4, 12), F(14, 12), F(10, 12), F(0)
    )
    assert tuple(integral(values, weights, block) for block in coarse) == (F(18, 12), F(10, 12))
    fine_means = block_means(values, weights, fine)
    coarse_means = block_means(values, weights, coarse)
    y = expand(fine_means, fine, len(values))
    h = expand(coarse_means, coarse, len(values))
    assert fine_means == (F(4, 3), 2, 5, 0)
    assert coarse_means == (F(9, 5), 5)
    assert block_means(y, weights, coarse) == coarse_means
    assert integral(values, weights, universe) == F(7, 3)
    for estimate, partition in [(y, fine), (h, coarse)]:
        check_conditional_integrals(values, estimate, weights, partition)
        assert integral(estimate, weights, universe) == F(7, 3)
    alternate = expand(block_means(values, weights, fine, zero=23), fine, len(values))
    check_conditional_integrals(values, alternate, weights, fine)
    assert weights[-1] == 0 and y[-1] == 0 and alternate[-1] == 23 and h[-1] == 5
    const = (F(7, 3),) * len(values)
    assert integral(const, weights, fine[0]) == F(7, 12) != F(4, 12)
    print("Example: G=(4/3, 2, 5, 0), H=(9/5, 5), E[X]=7/3; all events and null versions pass")

    discrete = (-1, 1, 3)
    p = (F(1, 8), F(3, 8), F(4, 8))
    squares = tuple(x**2 for x in discrete)
    assert law(squares, p) == {1: F(1, 2), 9: F(1, 2)}
    assert integral(discrete, p, range(3)) == F(7, 4)
    assert integral(squares, p, range(3)) == 5
    left = sum(mass for x, mass in zip(discrete, p) if x < 1)
    at = cdf(discrete, p, 1)
    assert (left, at, at - left) == (F(1, 8), F(1, 2), F(3, 8))
    print("RP-E01: X^2 masses=(1/2, 1/2), E[X]=7/4, E[X^2]=5, CDF=(1/8, 1/2)")

    x, other, p = (0, 1, 2), (2, 1, 0), (F(1, 3),) * 3
    assert law(x, p) == law(other, p) == dict.fromkeys(x, F(1, 3))
    mean_x = integral(x, p, range(3))
    mean_y = integral(other, p, range(3))
    mean_xy = integral(tuple(a * b for a, b in zip(x, other)), p, range(3))
    joint = law(tuple(zip(x, other)), p)[(0, 2)]
    assert (mean_x, mean_y, mean_xy, mean_xy - mean_x * mean_y) == (1, 1, F(1, 3), F(-2, 3))
    assert joint == F(1, 3) and law(x, p)[0] * law(other, p)[2] == F(1, 9)
    print("RP-E02: E[XY]=1/3, covariance=-2/3, joint=1/3, product=1/9")

    indicator = tuple(int(value >= 3) for value in values)
    assert tuple(i for i, bit in enumerate(indicator) if bit) == (1, 2, 4, 5)
    assert block_means(indicator, weights, fine) == (F(2, 3), F(3, 7), 1, 0)
    assert block_means(indicator, weights, coarse) == (F(1, 2), 1)
    assert integral(indicator, weights, universe) == F(7, 12)
    print("RP-E03: G=(2/3, 3/7, 1, 0), H=(1/2, 1), E[I]=7/12")

    assert block_means(h, weights, fine, zero=5) == (F(9, 5), F(9, 5), 5, 5)
    assert block_means(y, weights, coarse)[0] == h[0] == F(9, 5)
    assert h[0] - y[0] == F(7, 15) and weights[0] == F(1, 12)
    print("RP-E04: both nested orders give 9/5 at a; fine estimate differs by 7/15")

    z = tuple(value + (i in fine[0]) for i, value in enumerate(y))
    y_squares = tuple((value - prediction) ** 2 for value, prediction in zip(values, y))
    z_squares = tuple((value - prediction) ** 2 for value, prediction in zip(values, z))
    assert tuple(integral(y_squares, weights, block) for block in fine) == (F(25, 18), 7, 0, 0)
    assert integral(y_squares, weights, universe) == F(151, 18)
    assert integral(z_squares, weights, universe) == F(311, 36)
    assert integral(z_squares, weights, universe) - integral(y_squares, weights, universe) == F(1, 4)
    print("RP-E05: residual costs 151/18 and 311/36, increase=1/4")

    for n in (1, 2, 3, 10, 50):
        mass, peak = F(1, 2**n), 2**n
        assert sum(F(1, 2**m) for m in range(1, n + 1)) + mass == 1
        signal, probabilities = (0, peak), (1 - mass, mass)
        assert 1 - cdf(signal, probabilities, 1) == mass
        assert integral(signal, probabilities, range(2)) == 1
        assert integral((0, peak**2), probabilities, range(2)) == 2**n
    print("RP-E06: sampled geometric fixtures yield 2^-n, 1, 2^n; path argument is analytic")

    position = F(5, 8)
    indices = []
    for level in (1, 2, 3):
        count = 3**level
        intervals = [(F(j, count), F(j + 1, count)) for j in range(count)]
        assert set(right - left for left, right in intervals) == {F(1, count)}
        active = [j for j, (left, right) in enumerate(intervals) if left <= position < right]
        assert len(active) == 1 and count > 1
        indices.extend(active)
    assert indices == [1, 5, 16]
    print("RP-E07: x=5/8 hits j=1, 5, 16; each interval mass=3^-k")

    baseline, sequence = (-2, 1, 1), (1, -2, 1)
    assert law(baseline, p) == law(sequence, p) == {-2: F(1, 3), 1: F(2, 3)}
    differences = tuple(abs(a - b) for a, b in zip(baseline, sequence))
    assert differences == (3, 3, 0)
    assert 1 - cdf(differences, p, 1) == F(2, 3)
    print("RP-E08: identical marginal laws; P(|X_n-X|>1)=2/3")

    def none_probability(start, end):
        return prod(1 - F(1, i + 2) for i in range(start, end + 1))

    for start, end in [(1, 2), (2, 7), (5, 100)]:
        assert none_probability(start, end) == F(start + 1, end + 2)
    assert none_probability(2, 7) == F(1, 3)
    print("RP-E09: P(no B in [2, 7])=1/3; infinite-event results follow by continuity")

    success, epsilon = F(1, 4), F(1, 8)
    variance = success * (1 - success)
    assert variance == F(3, 16)
    for size, expected_bound in [(48, F(1, 4)), (192, F(1, 16))]:
        grid = tuple(F(k, size) for k in range(size + 1))
        masses = tuple(
            comb(size, k) * success**k * (1 - success) ** (size - k)
            for k in range(size + 1)
        )
        assert sum(masses) == 1
        assert integral(grid, masses, range(size + 1)) == success
        observed_variance = integral(tuple((x - success) ** 2 for x in grid), masses, range(size + 1))
        tail_mass = sum(mass for x, mass in zip(grid, masses) if abs(x - success) >= epsilon)
        bound = observed_variance / epsilon**2
        assert observed_variance == variance / size
        assert tail_mass < bound == expected_bound == F(12, size)
    print("RP-E10: exact binomial variance=3/(16n), bounds 1/4 at n=48 and 1/16 at n=192")

    p = (F(3, 4), F(1, 4))
    for size in (1, 4, 5, 20):
        assert cdf((-1, 2 + F(2, size)), p, 2) == F(3, 4)
    assert cdf((-1, 2), p, 2) == 1
    assert cdf((-1, F(5, 2)), p, F(12, 5)) == F(3, 4)
    assert cdf((-1, F(12, 5)), p, F(12, 5)) == 1
    print("RP-E11: F_n(2)=3/4, F(2)=1; at 12/5 F_4=3/4 and F_5=1")

    first = ((F(1, 12), F(1, 6)), (F(1, 4), F(1, 2)))
    second = ((F(1, 4), 0), (F(1, 12), F(2, 3)))
    for table, means, independent in [(first, (F(5, 2), F(5, 2)), True),
                                      (second, (F(-1, 2), 4), False)]:
        rows, cols, actual, flag, mean = summarize_joint((-2, 4), table)
        assert rows == (F(1, 4), F(3, 4)) and cols == (F(1, 3), F(2, 3))
        assert actual == means and flag is independent and mean == F(5, 2)
    print("RP-E12: same marginals; independent (5/2, 5/2), dependent (-1/2, 4); total mean=5/2")


if __name__ == "__main__":
    main()
