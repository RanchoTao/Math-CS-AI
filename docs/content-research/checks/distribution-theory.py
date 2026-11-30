"""Recalculate distribution-theory arithmetic and test-function pairings."""
from cmath import exp as complex_exp
from fractions import Fraction as F
from math import exp, isclose, pi


def record(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def close(label, value, expected, tolerance=1e-9):
    assert abs(value - expected) <= tolerance, (label, value, expected)
    print(f"{label}: {value}")


def eval_polynomial(coefficients, x):
    return sum(value * x**power for power, value in enumerate(coefficients))


def differentiate(coefficients):
    return tuple(i * value for i, value in enumerate(coefficients) if i > 0)


def integrate_polynomial(coefficients, left, right):
    return sum(F(c, i + 1) * (right**(i + 1) - left**(i + 1)) for i, c in enumerate(coefficients))


def simpson(function, left, right, intervals=2048):
    h = (right - left) / intervals
    interior = sum((4 if i % 2 else 2) * function(left + h * i) for i in range(1, intervals))
    return h / 3 * (function(left) + interior + function(right))


def bump(t):
    if abs(t) >= 1:
        return 0.0
    return exp(1 - 1 / (1 - t**2))


def main_probe_second_derivative(x):
    t = x - 1
    if abs(t) >= 1:
        return 0.0
    factor = 1 - t**2
    log_d = -2 * t / factor**2
    log_dd = -2 / factor**2 - 8 * t**2 / factor**3
    return bump(t) * (2 + 2 * (2 * x + 2) * log_d + (x * x + 2 * x - 1) * (log_d**2 + log_dd))


def delta_pairing(terms, coefficients):
    result = 0
    for weight, location, order in terms:
        jet = coefficients
        for _ in range(order):
            jet = differentiate(jet)
        result += weight * (-1)**order * eval_polynomial(jet, location)
    return result


polynomial = (-1, 2, 1)
left, right = (1, -2), (-1, 3)
value_jump = eval_polynomial(right, 1) - eval_polynomial(left, 1)
slope_jump = right[1] - left[1]
point_result = delta_pairing([(slope_jump, 1, 0), (value_jump, 1, 1)], polynomial)
record("example jumps, test value/derivative, pairing", (value_jump, slope_jump, eval_polynomial(polynomial, 1), eval_polynomial(differentiate(polynomial), 1), point_result), (3, 5, 2, 4, -2))
integral_result = sum(simpson(lambda x: eval_polynomial(piece, x) * main_probe_second_derivative(x), a, b)
                      for piece, a, b in [(left, 0, 1), (right, 1, 2)])
close("example independent piecewise integral", integral_result, point_result)

total = simpson(bump, -1, 1)
pairing = simpson(lambda x: (2 * x + 1) * bump(x) / total, -1, 1)
close("DS-E01 normalized even test pairing", pairing, 1)
p = (1, -1, 0, 1)
record("DS-E02 two jets and total pairing", (eval_polynomial(p, -1), eval_polynomial(differentiate(p), 2), delta_pairing([(3, -1, 0), (-2, 2, 1)], p)), (1, 11, 25))
slopes = [3 * s + 1 for s in (-1, 1)]
jump = slopes[1] - slopes[0]
record("DS-E03 slopes, point coefficient, pairing", (slopes, jump, delta_pairing([(jump, 2, 0)], (1, 1))), ([-2, 4], 6, 18))
record("DS-E04 interval endpoint pairing", delta_pairing([(1, -1, 0), (-1, 3, 0)], (0, 1, 1)), -12)

g = (1, 0, 1)
phi = (1, 1)
a = 2
g_value, g_derivative = eval_polynomial(g, a), eval_polynomial(differentiate(g), a)
product = [0] * (len(g) + len(phi) - 1)
for i, coefficient in enumerate(g):
    for j, probe_coefficient in enumerate(phi):
        product[i + j] += coefficient * probe_coefficient
record("DS-E05 multipliers and product pairing", (g_value, -g_derivative, delta_pairing([(1, a, 1)], product)), (5, -4, -17))
widths = [F(1, 2), F(1, 4)]
record("DS-E06 box kernel masses and pairings", [(integrate_polynomial((1,), -eps, eps) / (2 * eps), integrate_polynomial((1, 3, 2), -eps, eps) / (2 * eps)) for eps in widths], [(1, F(7, 6)), (1, F(25, 24))])

boundaries = [-1, 1]
indicator = lambda x: int(abs(x) >= 1)
values = [indicator(x) for x in (-2, 0, 2)]
jumps = [indicator(x + F(1, 4)) - indicator(x - F(1, 4)) for x in boundaries]
record("DS-E07 indicator interval values and boundary jumps", (values, jumps), ([1, 0, 1], [-1, 1]))
print("DS-E07 1 + delta: support R, singular support {0}; constant persists off the atom.")

eta = (2, 0, 0, 1)
translated = (2 + 3**3, -3 * 3**2, 3 * 3, -1)
record("DS-E08 translated-probe derivative and convolution pairing", (eval_polynomial(differentiate(eta), 3 - 2), delta_pairing([(1, 2, 1)], translated)), (3, 3))
source = [(-1, 1), (2, 2)]
values = [sum(weight * max(x - location, 0) for location, weight in source) for x in (-2, 0, 4)]
record("DS-E09 reconstructed point-source solution", values, [0, 1, 9])

a = 2
for n in (2, 4, 8):
    probe = lambda x: bump(n * (x - a))
    approximate_pairing = simpson(probe, a - 1 / n, a + 1 / n)
    assert approximate_pairing < 2 / n
    close(f"DS-E10 delta pairing at n={n}", probe(a), 1)
    print(f"DS-E10 regular constant function at n={n}: {approximate_pairing:.12g}")

location, frequency = 2, F(1, 4)
phase = complex_exp(-2j * pi * location * frequency)
close("DS-E11 delta Fourier value", phase, -1)
close("DS-E11 derivative Fourier value", (2j * pi * frequency) * phase, -0.5j * pi)

for eps in (F(1, 4), F(1, 16), F(1, 64)):
    positive = simpson(lambda t: bump(t) / t, float(eps), 1)
    negative = simpson(lambda t: bump(t) / t, -1, -float(eps))
    close(f"DS-E12 symmetric truncated PV, eps={eps}", positive + negative, 0)
    truncated_mass = 2 * simpson(bump, float(eps), 1)
    assert isclose(truncated_mass + simpson(bump, -float(eps), float(eps)), total, abs_tol=1e-9)
    print(f"DS-E12 (x-1)*PV test, eps={eps}: truncated={truncated_mass:.12g}, total={total:.12g}")
