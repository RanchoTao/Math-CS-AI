
"""Reproduce the example and exercises for one-dimensional Brownian motion."""
from fractions import Fraction as F
from math import cos, exp, pi, sqrt
from random import Random
from statistics import NormalDist, mean, variance

normal = NormalDist()


def check(label, result, expected):
    assert result == expected, (label, result, expected)
    print(label, result, flush=True)


def normal_expectation(t, x, k):
    # Independent midpoint quadrature in standard-normal coordinates.
    n = 20000
    width = 20 / n
    total = 0.0
    for j in range(n):
        z = -10 + (j + 0.5) * width
        total += cos(k * (x + sqrt(t) * z)) * normal.pdf(z)
    return width * total


def close(a, b, tol):
    assert abs(a - b) < tol, (a, b, tol)


def overlap(a, b):
    return max(0, min(a[1], b[1]) - max(a[0], b[0]))


def qv_moments(times):
    lengths = [b - a for a, b in zip(times, times[1:])]
    return sum(lengths), 2 * sum(x * x for x in lengths)


def main():
    check("Intuition: half-time standard deviation factor", round(sqrt(0.5), 3), 0.707)
    x = pi / 3
    target = exp(-1 / 8) / 2
    observed = normal_expectation(0.25, x, 1)
    close(observed, target, 1e-12)
    derivative = (normal_expectation(1e-4, x, 1) - cos(x)) / 1e-4
    close(derivative, -0.25, 1e-5)
    print("Example expectation and right difference quotient", observed, derivative)

    times = [F(0), F(1, 2), F(2), F(3)]
    increments = [b - a for a, b in zip(times, times[1:])]
    covariance = [[sum(increments[:min(a, b)]) for b in (1, 2, 3)] for a in (1, 2, 3)]
    check("BM-E01", (increments, covariance),
          ([F(1, 2), F(3, 2), 1], [[F(1, 2)] * 3, [F(1, 2), 2, 2], [F(1, 2), 2, 3]]))
    a, b = (1, 4), (3, 5)
    vx, vy, cov = a[1] - a[0], b[1] - b[0], overlap(a, b)
    check("BM-E02 (variances, covariance, squared correlation)",
          (vx, vy, cov, F(cov * cov, vx * vy)), (3, 2, 1, F(1, 6)))
    check("BM-E03", round(1 - NormalDist(-2, sqrt(3 - 1)).cdf(0), 8), 0.07864960)
    old_duration = (9 * F(1, 2) + 2) - 2
    check("BM-E04", old_duration * F(1, 3)**2, F(1, 2))
    end_tail = 1 - NormalDist(0, sqrt(4)).cdf(2)
    check("BM-E05", (round(2 * end_tail, 8), round(end_tail, 8)), (0.31731051, 0.15865525))
    reflected = 2 * 1 - F(1, 5)
    check("BM-E06", (reflected, round(1 - normal.cdf(float(reflected)), 8)),
          (F(9, 5), 0.03593032))
    check("BM-E07", qv_moments([F(0), F(1, 4), F(1, 2), F(1)]), (1, F(3, 4)))
    horizon = F(3, 2)
    mesh = 2**7
    check("BM-E08 (sample horizon and theoretical mean-square error)",
          qv_moments([horizon * F(j, mesh) for j in range(mesh + 1)]), (horizon, F(9, 256)))
    value = normal_expectation(0.25, 0, 3)
    close(value, exp(-9 / 8), 1e-12)
    print("BM-E09 expectation and generator coefficient", value, -9 / 2)
    f = cos(2 * x)
    quotient = (normal_expectation(4e-5, x, 2) - f) / 1e-5
    close(quotient, 4.0, 0.0002)
    print("BM-E10 generator and observed right quotient", 4, quotient)

    projection = F(overlap((0, 1), (0, 4)), 4)
    residual_variance = 1 + projection * projection * 4 - 2 * projection * 1
    check("BM-E11 (conditional mean, variance, residual covariance)",
          (2 * projection, residual_variance, 1 - 4 * projection), (F(1, 2), F(3, 4), 0))

    rng = Random(2718)
    results = {n: [] for n in (8, 32, 128)}
    for _ in range(4000):
        increments = [rng.gauss(0, 1 / sqrt(128)) for _ in range(128)]
        for n, samples in results.items():
            width = 128 // n
            samples.append(sum(sum(increments[i:i+width])**2 for i in range(0, 128, width)))
    for n, samples in results.items():
        expected_var = F(2, n)
        estimate, sample_var = mean(samples), variance(samples)
        close(estimate, 1.0, 0.025)
        assert 0.85 <= sample_var / expected_var <= 1.15
        print(f"BM-E12 n={n}: mean={estimate:.8f}, sample variance={sample_var:.8f}, "
              f"theory mean=1, theory variance={expected_var}")


if __name__ == "__main__":
    main()
