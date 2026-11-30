"""Verify the scientific-computing grid example and exercises."""

from fractions import Fraction as Q
from math import log2
from platform import python_version
from sys import float_info


def grid(n):
    return [Q(i, n) for i in range(n + 1)]


def central_second(left, center, right, h):
    return (left - 2 * center + right) / (h * h)


def solve_dirichlet(points, rhs, left, right):
    """Propagate the interior recurrence, then adjust its initial slope."""
    h = points[1] - points[0]
    intervals = len(points) - 1
    trial = [Q(left), Q(left)]
    for x in points[1:-1]:
        trial.append(2 * trial[-1] - trial[-2] + h * h * rhs(x))
    slope_adjustment = (right - trial[-1]) / intervals
    return [value + i * slope_adjustment for i, value in enumerate(trial)]


def max_residual(points, values, rhs):
    h = points[1] - points[0]
    interior = (
        central_second(values[i - 1], values[i], values[i + 1], h) - rhs(points[i])
        for i in range(1, len(points) - 1)
    )
    return max(map(abs, interior))


def exact_solution(x):
    return x ** 4 - x


def forcing(x):
    return 12 * x * x


def manufactured(n):
    points = grid(n)
    approximate = solve_dirichlet(points, forcing, 0, 0)
    exact = [exact_solution(x) for x in points]
    errors = [v - u for v, u in zip(approximate, exact)]
    h = Q(1, n)
    assert errors == [h * h * x * (1 - x) for x in points]
    assert approximate[0] == approximate[-1] == 0
    assert max_residual(points, approximate, forcing) == 0
    return points, approximate, exact, errors


def heat_step(old, r, *, periodic=False):
    """Return the next time layer without modifying the current layer."""
    if periodic:
        return [
            r * old[i - 1] + (1 - 2 * r) * center + r * old[(i + 1) % len(old)]
            for i, center in enumerate(old)
        ]
    return [
        old[0],
        *(r * old[i - 1] + (1 - 2 * r) * old[i] + r * old[i + 1]
          for i in range(1, len(old) - 1)),
        old[-1],
    ]


def max_abs(values):
    return max(map(abs, values))


def main():
    print("Python", python_version())
    sizes = (4, 8, 16)
    runs = {n: manufactured(n) for n in sizes}
    max_errors = [max_abs(runs[n][3]) for n in sizes]
    midpoints = [runs[n][1][n // 2] for n in sizes]
    two_ratios = [a / b for a, b in zip(max_errors, max_errors[1:])]
    assert exact_solution(Q(1, 2)) == -Q(7, 16)
    assert max_errors == [Q(1, 64), Q(1, 256), Q(1, 1024)]
    assert midpoints == [-Q(27, 64), -Q(111, 256), -Q(447, 1024)]
    assert two_ratios == [4, 4] and [log2(ratio) for ratio in two_ratios] == [2, 2]
    print("主例", "中点", *midpoints, "误差", *max_errors, "误差比", *two_ratios)

    points = grid(4)
    h, diffusivity, timestep = points[1] - points[0], Q(1, 8), Q(1, 8)
    r = diffusivity * timestep / h ** 2
    max_step = h ** 2 / (2 * diffusivity)
    assert (h, len(points), len(points[1:-1]), r, max_step) == (Q(1, 4), 5, 3, Q(1, 4), Q(1, 4))
    print("SC-E01", h, len(points), len(points[1:-1]), r, max_step)

    x = Q(1, 4)

    def polynomial(x):
        return x ** 3 + 2 * x * x

    estimates = [
        central_second(polynomial(x - h), polynomial(x), polynomial(x + h), h)
        for h in (Q(1, 8), Q(1, 4))
    ]
    expected = 6 * x + 4
    assert estimates == [expected, expected] == [Q(11, 2), Q(11, 2)]
    print("SC-E02", *estimates, "误差 0、0")

    n = 3
    points = grid(n)
    solution = solve_dirichlet(points, lambda x: 2, 0, 3)
    left_equation = solution[2] - 2 * solution[1]
    right_equation = solution[1] - 2 * solution[2]
    assert solution == [x * x + 2 * x for x in points] == [0, Q(7, 9), Q(16, 9), 3]
    assert (left_equation, right_equation) == (Q(2, 9), Q(-25, 9))
    assert max_residual(points, solution, lambda x: 2) == 0
    print("SC-E03", left_equation, right_equation, *solution[1:-1])

    odd_points, _, _, odd_errors = manufactured(5)
    peak_error = max_abs(odd_errors)
    locations = [x for x, error in zip(odd_points, odd_errors) if abs(error) == peak_error]
    assert peak_error == Q(6, 625) < Q(1, 100)
    assert locations == [Q(2, 5), Q(3, 5)]
    print("SC-E04", peak_error, *locations)

    coarse, medium, fine = Q(29, 36), Q(55, 72), Q(217, 288)
    diff1, diff2 = coarse - medium, medium - fine
    ratio = diff1 / diff2
    extrapolated = (ratio * fine - medium) / (ratio - 1)
    assert (diff1, diff2, ratio) == (Q(1, 24), Q(1, 96), 4)
    assert log2(ratio) == 2 and extrapolated == Q(3, 4)
    assert [value - extrapolated for value in (coarse, medium, fine)] == [
        Q(2, n * n) for n in (6, 12, 24)
    ]
    print("SC-E05", diff1, diff2, "p", log2(ratio), "外推", extrapolated)

    points, discrete, sampled, errors = runs[4]
    residuals = [max_residual(points, values, forcing) for values in (discrete, sampled)]
    sample_errors = [max_abs(errors), max_abs(a - b for a, b in zip(sampled, sampled))]
    assert residuals == [0, Q(1, 8)] and sample_errors == [Q(1, 64), 0]
    print("SC-E06", "残差", *residuals, "样本误差", *sample_errors)

    initial = [0, 3, 1, 2, 0]
    first = heat_step(initial, Q(1, 4))
    second = heat_step(first, Q(1, 4))
    assert first == [0, Q(7, 4), Q(7, 4), Q(5, 4), 0]
    assert second == [0, Q(21, 16), Q(13, 8), Q(17, 16), 0]
    assert 0 <= min(second) <= max(second) <= max(first) <= max(initial)
    assert initial == [0, 3, 1, 2, 0]
    print("SC-E07", *(str(x) for x in first), "下一层", *(str(x) for x in second))

    alternating = [1, -1, 1, -1]
    norms = []
    for r in (Q(1, 4), Q(3, 4)):
        first = heat_step(alternating, r, periodic=True)
        second = heat_step(first, r, periodic=True)
        g = 1 - 4 * r
        assert first == [g * value for value in alternating]
        assert second == [g * g * value for value in alternating]
        norms.append(max_abs(second))
    assert norms == [0, 4]
    print("SC-E08", "两步最大绝对值", *norms)

    run_stats = []
    for n in (4, 8):
        h = Q(1, n)
        timestep = Q(1, 4) * h * h
        steps = Q(1, 8) / timestep
        assert steps.denominator == 1
        steps = int(steps)
        values = [Q(i * (n - i)) for i in range(n + 1)]
        updates = 0
        for _ in range(steps):
            values = heat_step(values, Q(1, 4))
            updates += len(values[1:-1])
        run_stats.append((timestep, steps, updates))
    assert run_stats == [(Q(1, 64), 8, 24), (Q(1, 256), 32, 224)]
    work_ratio = Q(run_stats[1][2], run_stats[0][2])
    assert work_ratio == Q(28, 3)
    print("SC-E09", [tuple(map(str, stat)) for stat in run_stats], work_ratio)

    assert float_info.radix == 2 and float_info.mant_dig == 53
    precision_cases = []
    for power in (26, 54):
        h = Q(1, 2 ** power)
        exact = ((1 + h) ** 2 - 1) / h
        step = float(h)
        rounded = Q(((1.0 + step) ** 2 - 1.0) / step)
        assert exact == 2 + h
        precision_cases.append((exact, rounded, abs(rounded - 2), 1.0 + step == 1.0))
    assert precision_cases == [
        (2 + Q(1, 2 ** 26), 2 + Q(1, 2 ** 26), Q(1, 2 ** 26), False),
        (2 + Q(1, 2 ** 54), 0, 2, True),
    ]
    print("SC-E10", [tuple(map(str, case)) for case in precision_cases])

    x = Q(1, 2)
    true_value = forcing(x)
    correct, wrong = [], []
    for h in (Q(1, 4), Q(1, 8)):
        left, center, right = (exact_solution(point) for point in (x - h, x, x + h))
        correct.append(central_second(left, center, right, h))
        wrong.append((left - 2 * center + right) / h)
    err_c = [abs(result - true_value) for result in correct]
    err_w = [abs(result - true_value) for result in wrong]
    assert true_value == 3 and err_c == [Q(1, 8), Q(1, 32)] and err_c[0] / err_c[1] == 4
    assert wrong == [Q(25, 32), Q(97, 256)] and err_w == [Q(71, 32), Q(671, 256)]
    print("SC-E11", "正确误差", *err_c, "错误值", *wrong, "错误值的误差", *err_w)

    observation = -Q(2, 5)
    tolerance = Q(1, 100)
    discrepancies = [
        abs(value - observation) for value in (*midpoints[:2], exact_solution(Q(1, 2)))
    ]
    assert discrepancies == [Q(7, 320), Q(43, 1280), Q(3, 80)]
    assert all(discrepancy > tolerance for discrepancy in discrepancies)
    assert discrepancies[0] < discrepancies[1] and max_errors[0] > max_errors[1]
    print("SC-E12", *discrepancies, "均超过", tolerance)


if __name__ == "__main__":
    main()
