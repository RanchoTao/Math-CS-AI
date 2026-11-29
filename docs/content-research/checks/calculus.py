"""Recompute the worked example, exercises and project checkpoints with Python 3."""

from fractions import Fraction as Q
from math import asinh, comb, cos, exp, isclose, sin, sqrt


def verify(label, result, expected):
    if result != expected:
        raise AssertionError(f"{label}: expected {expected}, got {result}")
    print(f"{label}: {result}")


def derivative_at(function, point, step=1e-5):
    return (function(point + step) - function(point - step)) / (2 * step)


def integrate_simpson(function, low, high, intervals=200):
    width = (high - low) / intervals
    weighted = sum(
        (4 if i % 2 else 2) * function(low + i * width)
        for i in range(1, intervals)
    )
    return width * (function(low) + weighted + function(high)) / 3


def example():
    def primitive(t):
        return t**3 - t**2 + t

    value = primitive(4) - primitive(-1)
    slope = 2 * 2 * (3 * 4**2 - 2 * 4 + 1)
    linear_terms = (comb(6, 1) * 2**5, -comb(4, 1) * 2**3, comb(2, 1) * 2)
    verify('Example | endpoint difference, slope, difference quotient numerator terms',
           (value, slope, linear_terms, sum(linear_terms)), (55, 164, (192, -32, 4), 164))
    assert isclose(integrate_simpson(lambda t: 3*t*t-2*t+1, -1, 4), value, abs_tol=1e-10)
    verify('Misconceptions | signed and geometric areas', (-2 * 3, abs(-2) * 3), (-6, 6))
    assert isclose(derivative_at(lambda x: x*x, 2), 4, abs_tol=1e-9)


def right_sum(n):
    width = Q(2, n)
    return sum((3 * (k * width)**2 - 1) * width for k in range(1, n + 1))


def geometric_truncation(x, degree):
    return sum((-2 * x)**k for k in range(degree + 1))


def exercises():
    for denominator in (2, 8, 32, 128):
        x = 2 - Q(1, denominator)
        assert (x*x+x-6) / (x-2) == x+3
        assert x+3 < 5 < (2 + Q(1, denominator))**2 + 1
    verify('CAL-E01 | continuous extensions from left and right', (2+3, 2**2+1), (5, 5))

    epsilon = Q(7, 20)
    delta = min(1, epsilon / 7)
    for i in range(-19, 20):
        x = 1 + delta * Q(i, 20)
        assert 3*x*x-2*x-1 == (x-1)*(3*x+1)
        assert abs(3*x*x-2*x-1) < epsilon
    verify('CAL-E02 | delta for epsilon = 7/20', delta, Q(1, 20))

    h = Q(1, 100)
    first_quotients = tuple((v*abs(v))/v for v in (-h, h))
    second_quotients = tuple(2*abs(v)/v for v in (-h, h))
    verify('CAL-E03 | first small-step quotients, second one-sided slopes',
           (first_quotients, second_quotients), ((h, h), (-2, 2)))
    assert first_quotients[0] / 10 == ((h / 10) * abs(h / 10)) / (h / 10)

    def damped_wave(x):
        return (1 + sin(2*x)) * exp(-3*x)

    def damped_wave_slope(x):
        return exp(-3*x) * (2*cos(2*x) - 3*(1 + sin(2*x)))

    for x in (-0.5, 0, 0.25):
        assert isclose(derivative_at(damped_wave, x), damped_wave_slope(x),
                       rel_tol=1e-8, abs_tol=1e-8)
    verify('CAL-E04 | tangent intercept and slope', (damped_wave(0), damped_wave_slope(0)), (1, -1))

    lower = 1 / (2 * sqrt(17))
    increment = 1 / (sqrt(17) + 4)
    upper = Q(1, 8)
    assert lower < increment < upper
    verify('CAL-E05 | absolute-value secant slope', Q(abs(2)-abs(-1), 3), Q(1, 3))
    print('CAL-E05 | increase and its bounds:', lower, increment, upper)

    candidates = (0, 1, 3, 4)
    verify('CAL-E06 | endpoint and critical-point function values',
           tuple(x**3 - 6*x*x + 9*x + 1 for x in candidates), (1, 5, 1, 5))
    assert [x for x in range(1, 4) if 3*x*x-12*x+9 == 0] == [1, 3]

    for n in range(1, 33):
        assert right_sum(n) == 6 + Q(12, n) + Q(4, n*n)
    verify('CAL-E07 | two-strip sum and exact integral', (right_sum(2), 2**3-2), (13, 6))

    def sqrt_primitive(t):
        return (t*sqrt(1+t*t) + asinh(t)) / 2

    def moving_integral(x):
        return sqrt_primitive(x*x) - sqrt_primitive(x)

    for x in (0.4, 1.0, 1.25):
        predicted = 2*x*sqrt(1+x**4) - sqrt(1+x*x)
        assert isclose(derivative_at(moving_integral, x), predicted, abs_tol=1e-8)
    verify('CAL-E08 | H(1) and H-prime(1)', (moving_integral(1), 2*sqrt(2)-sqrt(2)),
           (0, sqrt(2)))

    numerical_integral = integrate_simpson(lambda x: x**3 * exp(x*x), 0, 1)
    assert isclose(numerical_integral, 0.5, abs_tol=1e-8)
    verify('CAL-E09 | integral from the post-substitution endpoint calculation',
           Q(1, 2) * ((1-1)*exp(1) - (0-1)*exp(0)), Q(1, 2))
    print('CAL-E09 | independent Simpson approximation:', numerical_integral)

    # x=u^3 removes the singularity, yielding 3u-6u^2 on [0,1].
    def transformed_primitive(u):
        return Q(3, 2)*u*u - 2*u**3

    zero = Q(1, 2)
    positive = transformed_primitive(zero) - transformed_primitive(0)
    negative = transformed_primitive(zero) - transformed_primitive(1)
    verify('CAL-E10 | zero x, positive/negative area, net, geometric',
           (zero**3, positive, negative, positive-negative, positive+negative),
           (Q(1, 8), Q(1, 8), Q(5, 8), Q(-1, 2), Q(3, 4)))

    results = []
    for n in (1, 2, 3, 5, 20):
        partial = sum(Q(3, k*(k+3)) for k in range(1, n + 1))
        remainder = sum(Q(1, k) for k in range(n + 1, n + 4))
        assert partial == Q(11, 6) - remainder
        results.append((n, partial, remainder))
    assert all(Q(1, 3*k+2) >= Q(1, 5*k) for k in range(1, 301))
    print('CAL-E11 | exact sum:', Q(11, 6), '| n, partial sums and tails:', results)

    x = Q(1, 8)
    polynomial = geometric_truncation(x, 3)
    actual = 1 / (1 + 2*x)
    verify('CAL-E12 | cubic, function, signed truncation error, endpoint term magnitudes',
           (polynomial, actual, actual-polynomial, tuple(abs((-2*t)**4) for t in (Q(-1, 2), Q(1, 2)))),
           (Q(51, 64), Q(4, 5), Q(1, 320), (1, 1)))
    for x in (Q(-1, 4), Q(0), Q(1, 8), Q(1, 4)):
        assert 1 / (1 + 2*x) - geometric_truncation(x, 3) == 16*x**4 / (1+2*x)


def projects():
    sums = [right_sum(n) for n in (4, 8, 16, 32)]
    verify('Project 1 | four right-endpoint sums', sums,
           [Q(37, 4), Q(121, 16), Q(433, 64), Q(1633, 256)])
    errors = [value-6 for value in sums]
    verify('Project 1 | adjacent error ratios',
           [later/earlier for earlier, later in zip(errors, errors[1:])],
           [Q(25, 52), Q(49, 100), Q(97, 196)])
    for n in (1, 2, 4, 8, 16, 32, 128):
        assert right_sum(n) - 6 <= Q(16, n)
    degree = 9
    bound = Q(1, 2)**(degree+1)
    errors = [abs(1/(1+2*x) - geometric_truncation(x, degree)) for x in (Q(1, 8), Q(1, 4))]
    verify('Project 2 | uniform bound and errors at 1/8 and 1/4',
           (bound, errors), (Q(1, 1024), [Q(1, 1310720), Q(1, 1536)]))
    assert bound < Q(1, 1000)


if __name__ == '__main__':
    example()
    exercises()
    projects()
    print('PASS: lesson, CAL-E01–CAL-E12 and both projects')
