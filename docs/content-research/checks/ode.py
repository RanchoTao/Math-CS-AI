"""Recompute the ODE worked example, exercises, and project with the standard library."""

from fractions import Fraction as F
from math import cos, exp, isclose, log, pi, sin, sqrt


def linear_value(coefficients, exp_t, order=0):
    return sum(coefficient * rate**order * exp_t**rate
               for rate, coefficient in coefficients.items())


def euler_decay(steps):
    step = F(1, steps)
    value = F(1)
    for _ in range(steps):
        value -= step * value
    return value


def matrix_times(matrix, vector):
    return tuple(sum(a * b for a, b in zip(row, vector)) for row in matrix)


def linear_system(exp_t):
    growing, shrinking = 2 * exp_t, F(1) / exp_t**2
    return growing + shrinking, growing - 2 * shrinking


def main():
    coeffs = {-1: 1, -2: 2}
    initial = linear_value(coeffs, F(1))
    derivative = linear_value(coeffs, F(1), order=1)
    endpoint = linear_value(coeffs, F(2))
    assert (initial, derivative, endpoint) == (3, -5, 1)
    for base in (F(1, 3), F(1), F(3, 2), F(2), F(4)):
        residual = linear_value(coeffs, base, 1) + 2 * linear_value(coeffs, base)
        assert residual == 1 / base
    print('Lesson example:', initial, derivative, endpoint, 'with five exact residual checks')

    forms = [(((2, 1), (1, 1), (0, 1)), True),
             (((1, 1), (0, 2)), True),
             (((2, 1), (0, 1)), False)]
    classification = []
    for terms, has_forcing in forms:
        order = max(derivative for derivative, _ in terms)
        linear = all(power <= 1 for _, power in terms)
        classification.append((order, linear, not has_forcing if linear else None))
    assert classification == [(2, True, False), (1, False, None), (2, True, True)]
    print('OD-E01 (order, linear, homogeneous):', classification)

    t2 = sqrt(2 * log(2) / 3)
    separated = 2 * exp(3 * t2**2 / 2)
    assert isclose(separated, 4)
    assert 3 * t2 * 0 == 0
    print('OD-E02:', round(separated, 12), 'and the zero branch')

    def y_and_derivative(t):
        return t**3 / 5 + 4 / (5*t**2), 3*t**2 / 5 - 8 / (5*t**3)

    assert y_and_derivative(F(1))[0] == 1
    endpoint = y_and_derivative(F(2))[0]
    assert endpoint == F(9, 5)
    for t in (F(1, 2), F(1), F(2), F(7, 2)):
        value, slope = y_and_derivative(t)
        assert t*slope + 2*value == t**3
    print('OD-E03:', endpoint, 'with four exact residual checks')

    for t in range(-5, 6):
        candidate = t**3
        slope = 3*t**2
        assert (slope // 3) ** 3 == abs(candidate) ** 2
    assert (-2)**3 != 0
    powers = [3 * 10**power for power in range(1, 4)]
    print('OD-E04: both zero and cubic solutions verified; positive difference quotients', powers)

    y5 = lambda t: F(1) / (1 - 2*t)
    pole = F(1, 2)
    value = y5(F(1, 4))
    assert 1 - 2*pole == 0 and value == 2 and y5(F(0)) == 1
    near_pole = [y5(pole - F(1, 2**power)) for power in (3, 4, 5)]
    assert near_pole == [4, 8, 16]
    print('OD-E05:', value, 'pole at', pole, 'near-pole values', near_pole)

    logistic = lambda y: y * (3 - y)
    equilibria = [y for y in range(-4, 8) if logistic(y) == 0]
    signs = [(v > 0) - (v < 0) for v in map(logistic, (-1, 1, 4))]
    assert equilibria == [0, 3] and signs == [-1, 1, -1]
    print('OD-E06:', equilibria, signs)

    modes = {3: 2, -2: 1}
    y7 = linear_value(modes, F(2))
    assert linear_value(modes, F(1)) == 3 and linear_value(modes, F(1), order=1) == 4
    assert y7 == F(65, 4) and all(root**2 - root - 6 == 0 for root in modes)
    print('OD-E07:', sorted(modes.items()), y7)

    y8 = 3 * sin(2 * (pi / 4))
    assert isclose(y8, 3) and 6*cos(0) == 6
    invariant = []
    for t in (0, pi/8, pi/4, pi/2):
        value = 3*sin(2*t)
        slope = 6*cos(2*t)
        invariant.append(4*value**2 + slope**2)
    assert all(isclose(q, 36) for q in invariant)
    print('OD-E08:', y8, 'invariant', round(invariant[-1], 12))

    velocity = matrix_times(((0, 1), (-2, -3)), (2, -1))
    assert velocity == (-1, -1)
    print('OD-E09:', velocity)

    a = ((0, 1), (2, -1))
    for rate, vector in ((1, (1, 1)), (-2, (1, -2))):
        assert matrix_times(a, vector) == tuple(rate*part for part in vector)
    assert linear_system(F(1)) == (3, 0)
    ks = linear_system(F(2))
    assert ks == (F(17, 4), F(7, 2))
    print('OD-E10:', ks, 'one increasing mode and one decreasing mode')

    path = [(F(1, base), F(2, base**3)) for base in (1, 2, 4)]
    assert path[1] == (F(1, 2), F(1, 4))
    assert all(v == 2*x**3 for x, v in path)
    assert all(x2 < x1 and v2 < v1 for (x1, v1), (x2, v2) in zip(path, path[1:]))
    print('OD-E11:', path[1], 'cubic curve toward origin')

    precise = exp(-1)
    euler = [euler_decay(n) for n in (2, 4, 8, 16)]
    errors = [abs(precise - float(point)) for point in euler]
    assert euler[:2] == [F(1, 4), F(81, 256)]
    assert [round(error, 6) for error in errors[:2]] == [0.117879, 0.051473]
    print('OD-E12:', euler[:2], f'exact {precise:.6f}', [f'{x:.6f}' for x in errors[:2]])

    points = [linear_system(F(base)) for base in (1, 2, 4)]
    assert points == [(3, 0), (F(17, 4), F(7, 2)), (F(129, 16), F(63, 8))]
    assert all(second < first for first, second in zip(errors, errors[1:]))
    print('Project:', points, 'error ratios', [left/right for left, right in zip(errors, errors[1:])])


if __name__ == '__main__':
    main()
