"""Verify coordinates, classifications and exact sample calculations."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt


def add(left, right):
    return tuple(x + y for x, y in zip(left, right))


def subtract(left, right):
    return tuple(x - y for x, y in zip(left, right))


def scale(vector, factor):
    return tuple(factor * x for x in vector)


def dot(left, right):
    return sum(x * y for x, y in zip(left, right))


def squared_distance(left, right):
    offset = subtract(left, right)
    return dot(offset, offset)


def midpoint(left, right):
    return scale(add(left, right), Fraction(1, 2))


def exact_root(value):
    value = Fraction(value)
    numerator = isqrt(value.numerator)
    denominator = isqrt(value.denominator)
    assert numerator**2 == value.numerator and denominator**2 == value.denominator
    return Fraction(numerator, denominator)


def line_value(line, point):
    a, b, c = line
    return a * point[0] + b * point[1] + c


def circle_line_data(center, radius_squared, line):
    a, b, _ = line
    normal = (a, b)
    q = dot(normal, normal)
    assert q > 0
    u = line_value(line, center)
    foot = subtract(center, scale(normal, Fraction(u, q)))
    return foot, q, u, radius_squared * q - u * u


def rational_circle_line_intersections(center, radius_squared, line):
    a, b, _ = line
    foot, q, _, delta = circle_line_data(center, radius_squared, line)
    if delta < 0:
        return ()
    if delta == 0:
        return (foot,)
    offset = scale((-b, a), exact_root(delta) / q)
    return (add(foot, offset), subtract(foot, offset))


def solve_two_lines(first, second):
    a, b, c = first
    d, e, f = second
    determinant = a * e - b * d
    assert determinant != 0
    return Fraction(b * f - c * e, determinant), Fraction(c * d - a * f, determinant)


def main():
    cases = Counter()
    for a, b, c, h, k, radius_squared in product(
            range(-2, 3), range(-2, 3), range(-2, 3), range(-1, 2), range(-1, 2), (1, 4, 9)):
        if (a, b) == (0, 0):
            continue
        line = (a, b, c)
        center = (h, k)
        foot, q, u, delta = circle_line_data(center, radius_squared, line)
        assert line_value(line, foot) == 0
        direction = (-b, a)
        assert dot(subtract(center, foot), direction) == 0
        assert squared_distance(center, foot) == Fraction(u**2, q)
        # Substitute from a known point of the line without using the foot.
        start = (Fraction(-c, a), 0) if a else (0, Fraction(-c, b))
        offset = subtract(start, center)
        coefficient = 2 * dot(offset, direction)
        constant = dot(offset, offset) - radius_squared
        assert coefficient**2 - 4 * q * constant == 4 * delta
        cases[(delta > 0) - (delta < 0)] += 1
    assert cases.total() == 3240 and set(cases) == {-1, 0, 1}
    print("lesson derivation:", cases.total(), "lines and circles;", dict(sorted(cases.items())))

    circle_center, radius_squared, line = (1, -2), 13, (3, 4, 15)
    foot, q, u, delta = circle_line_data(circle_center, radius_squared, line)
    points = rational_circle_line_intersections(circle_center, radius_squared, line)
    assert (q, u, delta) == (25, 10, 225)
    assert foot == (Fraction(-1, 5), Fraction(-18, 5))
    assert points == ((Fraction(-13, 5), Fraction(-9, 5)),
                      (Fraction(11, 5), Fraction(-27, 5)))
    assert exact_root(delta) / q == Fraction(3, 5)
    assert midpoint(*points) == foot and squared_distance(circle_center, foot) == 4
    for point in points:
        assert line_value(line, point) == 0 and squared_distance(circle_center, point) == 13
    print("lesson example:", foot, points)

    a, b = (-5, 6), (1, -2)
    translation = subtract(b, a)
    middle = midpoint(a, b)
    length = exact_root(squared_distance(a, b))
    assert (translation, middle, length) == ((6, -8), (-2, 2), 10)
    assert subtract(middle, a) == subtract(b, middle) == (3, -4)
    assert isqrt(5**2 + 12**2) == 13
    assert all(x**2 - 6*x == (x-3)**2 - 9 for x in range(-5, 6))
    print("AG-E01 (displacement, midpoint, length):", translation, middle, length)

    line, normal = (1, 0, 2), (0, 1, -1)
    assert line_value(line, (-2, -3)) == line_value(line, (-2, 5)) == 0
    assert line_value(normal, (4, 1)) == dot(line[:2], normal[:2]) == 0
    intersection = solve_two_lines(line, normal)
    assert intersection == (-2, 1)
    print("AG-E02 (line coefficients, intersection):", line, normal, intersection)

    line, parallel, perpendicular = (3, -2, -5), (6, -4, 1), (2, 3, -7)
    assert scale(line[:2], 2) == parallel[:2] and 2 * line[-1] != parallel[-1]
    assert dot(line[:2], perpendicular[:2]) == 0
    intersection = solve_two_lines(line, perpendicular)
    assert intersection == (Fraction(29, 13), Fraction(11, 13))
    assert line_value(line, intersection) == line_value(perpendicular, intersection) == 0
    print("AG-E03 (perpendicular intersection):", intersection)

    center = (-Fraction(-8, 2), -Fraction(6, 2))
    norms = [dot(center, center) - constant for constant in (16, 25, 26)]
    assert center == (4, -3) and norms == [9, 0, -1] and exact_root(norms[0]) == 3
    for x, y in product(range(-5, 6), repeat=2):
        for constant, rhs in zip((16, 25, 26), norms):
            assert x*x+y*y-8*x+6*y+constant == squared_distance((x, y), center) - rhs
    print("AG-E04 (center, squared right sides):", center, norms)

    intersections = [rational_circle_line_intersections((2, 1), 25, (0, 1, -y))
                     for y in (4, 6, 7)]
    assert intersections == [((-2, 4), (6, 4)), ((2, 6),), ()]
    print("AG-E05:", intersections)

    focus = (1, -1)
    vertex = midpoint(focus, (-5, -1))
    assert vertex == (-2, -1) and squared_distance(vertex, focus) == 9
    for x, y in product(range(-7, 8), repeat=2):
        assert squared_distance((x, y), focus) - (x+5)**2 == (y+1)**2 - 12*(x+2)
    point = (Fraction((5+1)**2, 12) - 2, 5)
    assert point == (1, 5) and exact_root(squared_distance(point, focus)) == abs(point[0]+5) == 6
    print("AG-E06 (vertex, point, distance):", vertex, point, 6)

    foci = ((-5, 2), (3, 2))
    center = midpoint(*foci)
    semi_major = Fraction(10, 2)
    semi_minor = exact_root(semi_major**2 - squared_distance(center, foci[0]))
    major = tuple(add(center, (sign * semi_major, 0)) for sign in (-1, 1))
    minor = tuple(add(center, (0, sign * semi_minor)) for sign in (-1, 1))
    assert center == (-1, 2) and semi_minor == 3
    assert major == ((-6, 2), (4, 2)) and minor == ((-1, -1), (-1, 5))
    for x, y in major + minor:
        assert (x+1)**2 / 25 + (y-2)**2 / 9 == 1
        assert sum(exact_root(squared_distance((x, y), focus)) for focus in foci) == 10
    print("AG-E07 (center, major ends, minor ends, focal sum):", center, major, minor, 10)

    center = (-3, 2)
    a, b = exact_root(16), exact_root(9)
    c = exact_root(a*a+b*b)
    vertices = tuple(add(center, (0, sign * a)) for sign in (1, -1))
    foci = tuple(add(center, (0, sign * c)) for sign in (1, -1))
    slope = a / b
    assert vertices == ((-3, 6), (-3, -2)) and foci == ((-3, 7), (-3, -3))
    assert (a, b, c, slope) == (4, 3, 5, Fraction(4, 3))
    x, y = Fraction(-3, 4), 7
    assert Fraction((y-2)**2, 16) - (x+3)**2 / 9 == 1
    on_asymptote = 2 + slope * (x+3)
    assert y > center[1] and on_asymptote == 5 and y - on_asymptote == 2
    for x in range(-7, 8):
        for sign in (1, -1):
            y = 2 + sign * slope * (x+3)
            assert (y-2)**2 / 16 - Fraction((x+3)**2, 9) == 0
    print("AG-E08 (center, vertices, foci, absolute slope, vertical difference):",
          center, vertices, foci, slope, 2)

    for x, y in product(range(-7, 8), repeat=2):
        original = x*x-4*x-y*y-2*y+3
        assert original == (x-y-3)*(x+y-1)
        assert (original == 0) == (y == x-3 or y == 1-x)
    intersection = solve_two_lines((1, -1, -3), (1, 1, -1))
    assert intersection == (2, -1)
    print("AG-E09 (lines meet at):", intersection)

    p, q = (1, -2, 3), (5, 0, -1)
    displacement = subtract(q, p)
    middle = midpoint(p, q)
    quarter = add(p, scale(displacement, Fraction(1, 4)))
    length = exact_root(squared_distance(p, q))
    assert (displacement, middle, quarter, length) == (
        (4, 2, -4), (3, -1, 1), (2, Fraction(-3, 2), 2), 6)
    assert dot(displacement, (1, 0, 1)) == 0
    print("AG-E10 (displacement, midpoint, quarter, distance):", displacement, middle, quarter, length)

    p, direction, normal = (-1, 4, 0), (2, -1, 3), (1, 2, 1)
    factor = Fraction(5 - dot(normal, p), dot(normal, direction))
    point = add(p, scale(direction, factor))
    assert factor == Fraction(-2, 3) and point == (Fraction(-7, 3), Fraction(14, 3), -2)
    assert (dot(normal, point), dot(normal, p), dot(normal, (2, -1, 0))) == (5, 7, 0)
    print("AG-E11 (intersection parameter and point, other line has none):", factor, point)

    point, line = (7, -1), (2, -1, -5)
    foot, q, u, _ = circle_line_data(point, 1, line)
    reflection = subtract(scale(foot, 2), point)
    assert (q, u, foot, reflection) == (5, 10, (3, 1), (-1, 3))
    assert midpoint(point, reflection) == foot and line_value(line, foot) == 0
    assert line_value(line, point) == -line_value(line, reflection) == 10
    assert squared_distance(foot, point) == squared_distance(foot, reflection) == 20
    print("AG-E12 (foot, reflection, squared distance):", foot, reflection, 20)
    print("PASS: lesson and all 12 exercise checks")


if __name__ == "__main__":
    main()
