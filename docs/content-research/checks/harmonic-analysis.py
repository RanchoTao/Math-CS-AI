"""Independently check the worked example and all HA exercises with Python 3."""
from cmath import exp as cexp
from fractions import Fraction
from math import cos, exp, pi, sin, sqrt, tau


def simpson(f, a, b, n=4096):
    h = (b - a) / n
    interior = sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n))
    return h * (f(a) + interior + f(b)) / 3


def average(f, n=64):
    return sum(f(j / n) for j in range(n)) / n


def mode(k, x):
    return cexp(1j * tau * k * x)


def kernel(n, x):
    return abs(sum(mode(j, x) for j in range(n))) ** 2 / n


def fejer(f, n, x):
    return average(lambda y: kernel(n, y) * f(x - y))


def close(actual, expected):
    assert abs(actual - expected) < 2e-9, (actual, expected)


def row(label, values, expected):
    assert len(values) == len(expected)
    for actual, wanted in zip(values, expected):
        close(actual, wanted)
    print(f"{label}: {tuple(expected)}")


def main():
    def example(x):
        return 2 + 4 * cos(tau * x) - 2 * sin(2 * tau * x) + 6 * cos(3 * tau * x)

    def expected_fejer(x):
        return 2 + 3 * cos(tau * x) - sin(2 * tau * x) + 1.5 * cos(3 * tau * x)

    row("example f(0), filtered(0), energies",
        (example(0), fejer(example, 4, 0), average(lambda x: example(x)**2),
         average(lambda x: fejer(example, 4, x)**2)),
        (12, Fraction(13, 2), 32, Fraction(81, 8)))
    for j in range(64):
        close(fejer(example, 4, j / 64), expected_fejer(j / 64))

    def e01(x):
        return 1 + 2 * cos(tau * x) + 3 * sin(2 * tau * x)

    row("HA-E01 k=-2,-1,0,1,2; energy",
        [average(lambda x: e01(x) * mode(-k, x)) for k in range(-2, 3)]
        + [average(lambda x: e01(x)**2)],
        (1.5j, 1, 1, 1, -1.5j, Fraction(15, 2)))
    row("HA-E02 full and partial intervals",
        (average(lambda x: mode(3, x) * mode(-2, x).conjugate()),
         simpson(lambda x: mode(1, x), 0, .25)),
        (0, (1 + 1j) / tau))

    def f(x):
        return 2 + 4 * cos(tau * x)

    def g(x):
        return 3 + 2 * cos(tau * x)

    def circular_convolution(x):
        return average(lambda y: f(x - y) * g(y))

    for j in range(64):
        close(circular_convolution(j / 64), 6 + 4 * cos(tau * j / 64))
    row("HA-E03 convolution and pointwise product at zero",
        (circular_convolution(0), f(0) * g(0)), (10, 30))
    row("HA-E04 kernel at 0, 1/4, 1/8; integral",
        (kernel(4, 0), kernel(4, .25), kernel(4, .125), average(lambda x: kernel(4, x))),
        (4, 0, 1 + sqrt(2) / 2, 1))

    def dirichlet(t):
        return sum(mode(j, t) for j in (-1, 0, 1)).real

    row("HA-E05 D1 at 1/2, mass, two zeros",
        (dirichlet(.5), average(dirichlet), dirichlet(1 / 3), dirichlet(2 / 3)),
        (-1, 1, 0, 0))
    l1 = sum(simpson(lambda t: abs(dirichlet(t)), lo, hi)
             for lo, hi in ((0, 1 / 3), (1 / 3, 2 / 3), (2 / 3, 1)))
    assert l1 > 1
    print(f"HA-E05 L1 norm: {l1:.10f} > 1")

    def rect_transform(a, b, xi):
        return simpson(lambda x: mode(-xi, x), a, b)

    row("HA-E06 rectangle spectrum at 0, 1/4, 1/2",
        [rect_transform(-1, 1, xi) for xi in (0, .25, .5)], (2, 4 / pi, 0))
    left, right = (3 + x / 2 for x in (-1, 1))
    for xi in (0, .2, .5, 1):
        close(rect_transform(left, right, xi),
              mode(-xi, 3) * rect_transform(-1, 1, xi / 2) / 2)
    row("HA-E07 support endpoints and spectrum at 1/2",
        (left, right, rect_transform(left, right, .5)), (Fraction(5, 2), Fraction(7, 2), -2 / pi))

    def overlap(x):
        return max(0, min(1, x + 1) - max(-1, x - 1))

    row("HA-E08 overlap at three points, mass, Fourier zero",
        (overlap(0), overlap(.5), overlap(2.5),
         simpson(overlap, -2, 2), simpson(lambda x: overlap(x) * mode(-.5, x), -2, 2)),
        (2, Fraction(3, 2), 0, 4, 0))

    def gaussian(x):
        return exp(-4 * pi * x * x)

    def gaussian_hat(xi):
        return simpson(lambda x: gaussian(x) * mode(-xi, x), -4, 4)

    row("HA-E09 zero frequency, energies",
        (gaussian_hat(0), simpson(lambda x: gaussian(x)**2, -4, 4),
         simpson(lambda xi: (exp(-pi * xi**2 / 4) / 2)**2, -6, 6)),
        (Fraction(1, 2), 1 / sqrt(8), 1 / sqrt(8)))
    for xi in (.25, .5, 1):
        close(gaussian_hat(xi), exp(-pi * xi**2 / 4) / 2)

    def periodic_signal(x):
        return 2 + 3 * cos(tau * x) - 4 * sin(2 * tau * x)

    signed_modes = {
        k: (-1j if k > 0 else 1j) * average(lambda x: periodic_signal(x) * mode(-k, x))
        for k in (-2, -1, 1, 2)
    }

    def hilbert(x):
        return sum(coeff * mode(k, x) for k, coeff in signed_modes.items())

    for j in range(64):
        x = j / 64
        close(hilbert(x), 3 * sin(tau*x) + 4 * cos(2*tau*x))
    row("HA-E10 Hilbert mean and energy",
        (average(hilbert), average(lambda x: abs(hilbert(x))**2)), (0, Fraction(25, 2)))

    def principal_cut(eps):
        def integrand(y):
            return (1 - y + 2*y*y) / y

        return (simpson(integrand, -1, -eps) + simpson(integrand, eps, 1)) / pi

    row("HA-E11 truncated integral and paired limit",
        (principal_cut(.25), simpson(lambda y: ((1-y+2*y*y)-(1+y+2*y*y))/y/pi,
                                     1/4, 1) - 2/(4*pi)),
        (-3 / (2*pi), -2/pi))

    def e12(x):
        return sin(tau * x) + cos(3 * tau * x)

    row("HA-E12 squared errors for N=2,4,8",
        [average(lambda x: (fejer(e12, n, x) - e12(x))**2) for n in (2, 4, 8)],
        (Fraction(5, 8), Fraction(5, 16), Fraction(5, 64)))


if __name__ == "__main__":
    main()
