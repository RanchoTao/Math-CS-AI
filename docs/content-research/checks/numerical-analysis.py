"""Recompute all numerical-analysis fixtures using exact fractions where possible."""

from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import isclose, sqrt


def bisect(function, left, right, steps):
    left, right = F(left), F(right)
    f_left, f_right = function(left), function(right)
    for point, value in ((left, f_left), (right, f_right)):
        if value == 0:
            return (point, point), []
    if f_left * f_right >= 0:
        raise ValueError('initial interval lacks opposite signs')
    trace = []
    for _ in range(steps):
        center = (left + right) / 2
        value = function(center)
        if value == 0:
            trace.append((center, value, center, center))
            return (center, center), trace
        if f_left * value < 0:
            right, f_right = center, value
        else:
            left, f_left = center, value
        assert f_left * f_right < 0
        trace.append((center, value, left, right))
    return (left, right), trace


def newton(function, derivative, initial, steps):
    current = F(initial)
    trace = []
    for _ in range(steps):
        residual = function(current)
        if residual == 0:
            break
        slope = derivative(current)
        if slope == 0:
            raise ZeroDivisionError('zero Newton slope at a nonroot')
        current -= residual / slope
        trace.append((current, function(current)))
    return trace


def lagrange(nodes, target):
    answer = F(0)
    for i, (current, value) in enumerate(nodes):
        contribution = F(value)
        for j, (other, _) in enumerate(nodes):
            if i != j:
                contribution *= F(target - other, current - other)
        answer += contribution
    return answer


def trapezoid(function, left, right, bins):
    step = F(right - left, bins)
    return step * (F(function(left) + function(right), 2) +
                   sum(function(left + index*step) for index in range(1, bins)))


def simpson_two(function, left, right):
    half_width = F(right - left, 2)
    middle = left + half_width
    return half_width / 3 * (function(left) + 4*function(middle) + function(right))


def main():
    function = lambda x: x**3 + x - 3
    interval, trace = bisect(function, 1, 2, 4)
    approximation = sum(interval) / 2
    bound = (interval[1] - interval[0]) / 2
    assert [row[1] for row in trace] == [F(15, 8), F(13, 64), F(-231, 512), F(-565, 4096)]
    assert interval == (F(19, 16), F(5, 4)) and (approximation, bound) == (F(39, 32), F(1, 32))
    assert function(interval[0]) < 0 < function(interval[1])
    print('Lesson example:', trace, approximation, bound)

    for count in range(1, 25):
        (left, right), _ = bisect(function, 1, 2, count)
        assert right - left == F(1, 2**count) and function(left) < 0 < function(right)
    print('Lesson derivation: checked invariant and width for 24 successive depths')

    true, approx = F(16), F('15.6')
    absolute = abs(approx - true)
    relative = absolute / true
    assert absolute == F(2, 5) and relative == F(1, 40)
    print('NA-E01:', absolute, relative, 'or', relative * 100, '%')

    small = 1e-16
    direct = sqrt(1 + small) - 1
    reliable = small / (sqrt(1 + small) + 1)
    with localcontext() as context:
        context.prec = 75
        reference = (Decimal(1) + Decimal('1e-16')).sqrt() - 1
    assert direct == 0 and reliable == 5e-17
    assert isclose(reliable, float(reference), rel_tol=1e-15)
    print('NA-E02:', direct, reliable, reference)

    start, end = F(2), F('2.01')
    g = lambda x: 1 / (x - 1)
    change_in = (end - start) / start
    change_out = abs(g(end) - g(start)) / g(start)
    finite_ratio = change_out / change_in
    condition = abs(start * (-1 / (start - 1)**2) / g(start))
    assert g(start) == 1 and g(end) == F(100, 101)
    assert (change_in, change_out, finite_ratio, condition) == (F(1, 200), F(1, 101), F(200, 101), 2)
    print('NA-E03:', g(start), g(end), change_in, change_out, finite_ratio, condition)

    residual = F(1, 10**6) * (0 - 3)
    position_error = abs(0 - 3)
    assert residual == F(-3, 10**6) and position_error / abs(residual) == 10**6
    print('NA-E04:', residual, position_error, position_error / abs(residual))

    square = lambda value: value*value - 5
    cut, _ = bisect(square, 2, 3, 3)
    center, half = sum(cut) / 2, (cut[1] - cut[0]) / 2
    assert cut == (F(17, 8), F(9, 4)) and (center, half) == (F(35, 16), F(1, 16))
    print('NA-E05:', cut, center, half)

    steps = newton(square, lambda x: 2*x, 2, 2)
    assert [pair[0] for pair in steps] == [F(9, 4), F(161, 72)]
    assert steps[-1][1] == F(1, 5184)
    print('NA-E06:', steps)

    points = [(-1, 3), (0, 1), (2, 9)]
    polynomial = lambda x: 2*x*x + 1
    assert all(lagrange(points, value) == polynomial(value) for value in range(-4, 5))
    assert lagrange(points, 1) == 3 and all(polynomial(x) == y for x, y in points)
    print('NA-E07:', [2, 0, 1], polynomial(1), 'fits all three nodes')

    curve = lambda x: polynomial(x) + (x+1)*x*(x-2)
    assert all(curve(x) == y for x, y in points)
    assert polynomial(1) == 3 and curve(1) == 1
    print('NA-E08:', [curve(x) for x, _ in points], [polynomial(1), curve(1)])

    function9 = lambda x: x*x
    reference9 = F(8, 3)
    integration = trapezoid(function9, 0, 2, 2), simpson_two(function9, 0, 2)
    errors = tuple(abs(value - reference9) for value in integration)
    assert integration == (3, F(8, 3)) and errors == (F(1, 3), 0)
    print('NA-E09:', integration, errors)

    integrated = [trapezoid(lambda x: x**3, 0, 1, n) for n in (2, 4)]
    difference = [abs(value - F(1, 4)) for value in integrated]
    assert integrated == [F(5, 16), F(17, 64)]
    assert difference == [F(1, 16), F(1, 64)] and difference[0] / difference[1] == 4
    print('NA-E10:', integrated, difference, difference[0] / difference[1])

    steps11 = [F(1, 10), F(1, 100)]
    forwards = [((1+h)**2 - 1) / h for h in steps11]
    centers = [((1+h)**2 - (1-h)**2) / (2*h) for h in steps11]
    assert forwards == [F(21, 10), F(201, 100)] and centers == [2, 2]
    print('NA-E11:', forwards, centers)

    f12 = lambda x: x**3 - F(1, 1000)
    difficult, _ = bisect(f12, -1, 1, 8)
    midpoint = sum(difficult)/2
    error_bound = (difficult[1] - difficult[0]) / 2
    assert error_bound == F(1, 256)
    assert abs(midpoint - F(1, 10)) <= error_bound
    try:
        newton(f12, lambda x: 3*x*x, 0, 1)
    except ZeroDivisionError as error:
        print('NA-E12:', difficult, midpoint, error_bound, str(error))
    else:
        raise AssertionError('Newton test should be indeterminate at starting point')

    assert bisect(lambda x: x - 2, 2, 5, 4) == ((2, 2), [])
    assert bisect(lambda x: x - 3, 2, 4, 4)[0] == (3, 3)
    print('Project: exact endpoint and exact midpoint recognized without extra bisections')


if __name__ == '__main__':
    main()
