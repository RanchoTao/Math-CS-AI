"""Recompute the lesson's exact rational examples and exercise thresholds."""

from fractions import Fraction as Q
from itertools import combinations, pairwise


def check(label, actual, expected):
    assert actual == expected, f"{label}: {actual!r} != {expected!r}"
    print(f"{label}: {actual}")


def darboux(function, partition, corners=()):
    """Compute exact extrema from the ends and corners of piecewise-linear pieces."""
    lower = upper = Q(0)
    for left, right in pairwise(partition):
        values = [function(x) for x in (left, right, *(x for x in corners if left < x < right))]
        lower += (right - left) * min(values)
        upper += (right - left) * max(values)
    return lower, upper


def linear_area(function, partition):
    return sum((right - left) * (function(left) + function(right)) / 2
               for left, right in pairwise(partition))


def verify_lesson():
    uniform_partition = tuple(Q(index, 12) for index in range(25))
    for n in range(1, 26):
        def peak(x):
            return max(Q(0), Q(1, n) - 2 * abs(x - 1))

        nodes = (Q(0), 1 - Q(1, 2 * n), Q(1), 1 + Q(1, 2 * n), Q(2))
        peak_height = max(peak(x) for x in nodes)
        area = linear_area(peak, nodes)
        assert peak_height == Q(1, n) and area == Q(1, 2 * n * n)
        assert 0 <= area <= 2 * peak_height

        # The lesson's inequality for Darboux widths, verified on exact polygonal data.
        def approximant(x):
            return peak(x) + x / (4 * n)

        delta = max(abs(approximant(x) - peak(x)) for x in nodes)
        peak_lower, peak_upper = darboux(peak, uniform_partition, nodes)
        app_lower, app_upper = darboux(approximant, uniform_partition, nodes)
        assert peak_upper - peak_lower <= app_upper - app_lower + 4 * delta
        assert abs(linear_area(approximant, nodes) - area) <= 2 * delta
        if n == 5:
            check("worked n=5 peak, integral, global bound", (peak_height, area, 2 * peak_height),
                  (Q(1, 5), Q(1, 50), Q(2, 5)))


def verify_sequences():
    values = [7 - Q(3, n + 1) for n in range(1, 65)]
    assert all(first < second < 7 for first, second in pairwise(values))
    minimum_n = next(n for n in range(1, 65) if Q(3, n + 1) < Q(1, 10))
    check("RA-E01 first value, first admissible index and boundary gap",
          (values[0], minimum_n, Q(3, minimum_n)), (Q(11, 2), 30, Q(1, 10)))

    values = [Q(1)]
    for _ in range(20):
        values.append((2 * values[-1] + 3) / 4)
    fixed_point = Q(3, 2)
    assert (2 * fixed_point + 3) / 4 == fixed_point
    assert all(first < second < fixed_point for first, second in pairwise(values))
    errors = [fixed_point - value for value in values]
    assert errors == [Q(1, 2**n) for n in range(1, 22)]
    first_n = next(n for n, error in enumerate(errors, 1) if error < Q(1, 100))
    check("RA-E02 fixed point, threshold and neighboring errors",
          (fixed_point, first_n, errors[5], errors[6]), (Q(3, 2), 7, Q(1, 64), Q(1, 128)))

    partial = Q(0)
    for index in range(1, 101):
        partial += Q(1, (2 * index + 1) * (2 * index + 3))
        assert partial == (Q(1, 3) - Q(1, 2 * index + 3)) / 2
        assert Q(1, 6) - partial == Q(1, 4 * index + 6)
    threshold = next(index for index in range(1, 100) if Q(1, 4 * index + 6) < Q(1, 100))
    check("RA-E03 limit, threshold and bound", (Q(1, 6), threshold, Q(1, 4 * threshold + 6)),
          (Q(1, 6), 24, Q(1, 102)))

    centers = set()
    for index in range(1, 101):
        value = (-1)**index * (2 - Q(1, index)) + Q(1, 2 * index)
        correction = Q(3, 2 * index) if index % 2 else -Q(1, 2 * index)
        centers.add(value - correction)
        assert -2 <= value <= 2
    check("RA-E04 centers after subtracting exact vanishing corrections", centers, {-2, 2})


def verify_functions():
    def bounded_inverse(x):
        return Q(3) / (2 + x)

    sample = [Q(index, 24) for index in range(73)]
    epsilon = Q(1, 10)
    delta = 4 * epsilon / 3
    for a, b in combinations(sample, 2):
        change = abs(bounded_inverse(a) - bounded_inverse(b))
        assert change <= Q(3, 4) * (b - a)
        if b - a < delta:
            assert change < epsilon
    check("RA-E05 endpoints and delta", (bounded_inverse(Q(3)), bounded_inverse(Q(0)), delta),
          (Q(3, 5), Q(3, 2), Q(2, 15)))

    def unbounded_inverse(x):
        return x / (1 - x)

    for n in range(1, 101):
        x = 1 - Q(1, 3 * n)
        y = 1 - Q(1, 3 * n + 1)
        assert 0 <= x < y < 1
        assert y - x == Q(1, 3 * n * (3 * n + 1))
        assert unbounded_inverse(x) == 3 * n - 1 and unbounded_inverse(y) == 3 * n
    check("RA-E06 exact output separation", unbounded_inverse(Q(3, 4)) - unbounded_inverse(Q(2, 3)), Q(1))

    def cubic(x):
        return x**3 - x

    grid = [Q(index, 100) for index in range(-50, 51)]
    for x, y in combinations(grid, 2):
        assert -(y - x) <= cubic(y) - cubic(x) <= -(y - x) / 4
    values = cubic(Q(-1, 2)), cubic(Q(1, 2))
    check("RA-E07 endpoints and secant", (*values, values[1] - values[0]), (Q(3, 8), Q(-3, 8), Q(-3, 4)))


def verify_integrals():
    def affine(x):
        return 2 * x + 1

    inverse_counts = []
    for n in range(1, 85):
        partition = [1 + Q(2 * index, n) for index in range(n + 1)]
        lower, upper = darboux(affine, partition)
        assert (lower, upper) == (10 - Q(4, n), 10 + Q(4, n))
        if upper - lower < Q(1, 10):
            inverse_counts.append(n)
    check("RA-E08 integral, first strict gap, and 80-segment gap",
          (linear_area(affine, (Q(1), Q(3))), min(inverse_counts), Q(8, 80)),
          (Q(10), 81, Q(1, 10)))

    jump = Q(1, 3)

    def step(x):
        return -1 if x < jump else 3

    for denominator in (5, 9, 53, 400):
        width = Q(1, denominator)
        lower, upper = darboux(step, (Q(0), jump - width, jump, Q(1)))
        assert lower == Q(5, 3) and upper - lower == 4 * width
    lower, upper = darboux(step, (Q(0), jump - Q(1, 9), jump, Q(1)))
    check("RA-E09 lower sum and gap at h=1/9", (lower, upper - lower), (Q(5, 3), Q(4, 9)))

    peaks = []
    for n in range(1, 26):
        def moving(x):
            return n * x / (1 + (n * x)**2)

        peak_x = Q(1, n)
        peaks.append(moving(peak_x))
        assert moving(Q(0)) == 0
        for step_index in range(1, 41):
            x = Q(step_index, 40)
            assert 0 <= moving(x) <= min(Q(1, 2), 1 / (n * x))
    check("RA-E10 exact maximal errors", set(peaks), {Q(1, 2)})

    areas = []
    for n in range(1, 26):
        m = n + 1

        def moving_trapezoid(x):
            scaled = m * x
            return m * max(Q(0), min(scaled, 1, 3 - scaled))

        knots = (Q(0), Q(1, m), Q(2, m), Q(3, m), Q(2))
        assert [moving_trapezoid(x) for x in knots] == [0, m, m, 0, 0]
        areas.append(linear_area(moving_trapezoid, knots))
    check("RA-E11 exact area versus limiting-function area", (set(areas), Q(0)), ({Q(2)}, Q(0)))


def verify_series():
    old_upper = Q(1, 2 * 3**5)
    new_upper = Q(1, 2 * 3**6)
    tolerance = Q(1, 1000)
    assert new_upper < tolerance <= old_upper
    for n in (1, 2, 5, 6, 9):
        upper = Q(1, 2 * 3**n)
        for index in range(21):
            x = Q(index, 10)
            ratio = (x - 1) / 3
            total = (x - 1) / (4 - x)
            partial = sum(ratio**k for k in range(1, n + 1))
            assert abs(total - partial) <= upper
            if x == 2:
                assert total - partial == upper
    check("RA-E12 sums at 0, 1, 2 and first admissible N",
          ([Q(x - 1, 4 - x) for x in (0, 1, 2)], 6),
          ([Q(-1, 4), Q(0), Q(1, 2)], 6))


if __name__ == "__main__":
    verify_lesson()
    verify_sequences()
    verify_functions()
    verify_integrals()
    verify_series()
