"""Exact checks for the worked example and exercises on 初等代数."""

from fractions import Fraction
from itertools import product
from math import isqrt


def quadratic(coefficients, x):
    a, b, c = coefficients
    return (a * x + b) * x + c


def rational_roots(coefficients):
    a, b, c = coefficients
    discriminant = b * b - 4 * a * c
    if discriminant < 0:
        return discriminant, ()
    square_root = isqrt(discriminant)
    assert square_root * square_root == discriminant, 'This check uses rational-root examples'
    roots = {Fraction(-b + sign * square_root, 2 * a) for sign in (-1, 1)}
    assert all(quadratic(coefficients, x) == 0 for x in roots)
    return discriminant, tuple(sorted(roots))


def multiply(a, b):
    coefficients = [0] * (len(a) + len(b) - 1)
    for i, left in enumerate(a):
        for j, right in enumerate(b):
            coefficients[i + j] += left * right
    return coefficients


def main():
    for a, b, c, x in product([-3, 2], [-5, 4], [-2, 7], [Fraction(-2, 3), Fraction(5, 2)]):
        assert (2 * a * x + b) ** 2 - (b * b - 4 * a * c) == 4 * a * quadratic((a, b, c), x)
    discriminant, roots = rational_roots((10, -11, -6))
    assert (discriminant, roots) == (361, (Fraction(-2, 5), Fraction(3, 2)))
    assert multiply([-3, 2], [2, 5]) == [-6, -11, 10]
    print('Example: discriminant=361, sqrt=19, roots=-2/5 and 3/2; factorization verified')

    x = Fraction(7 - (3 * -5 - 4), 3 * 2 - 4)
    assert x == 13 and 3 * (2 * x - 5) == 63 and 4 * (x + 1) == 56
    assert 3 * (2 * x - 5) - 4 * (x + 1) == 7
    print('EA-E01: x=13; 63-56=7')

    coefficient = Fraction(1, 3) + Fraction(1, 6)
    constant = -Fraction(2, 3) + Fraction(4, 6)
    x = (Fraction(5, 2) - constant) / coefficient
    assert (x, coefficient * 6, ((x - 2) / 3, (x + 4) / 6)) == (5, 3, (1, Fraction(3, 2)))
    print('EA-E02: x=5; 1+3/2=5/2')

    equations = [((4, 4 * -2 + k), (4, -5)) for k in (3, 4)]
    assert equations[0][0] == equations[0][1] == (4, -5)
    assert equations[1][0] == (4, -4) and equations[1][1] == (4, -5)
    print('EA-E03: equal coefficient pairs and unequal constants give R and empty set')

    bound = Fraction(9 - 3, -3 * 2 - 1)
    assert bound == Fraction(-6, 7)
    cases = [(-3 * (2 * x - 1), 9 + x) for x in [-1, bound, 0]]
    assert cases[0] == (9, 8) and cases[1][0] == cases[1][1] and cases[2] == (3, 9)
    assert all((-3 * (2 * x - 1) <= 9 + x) == (x >= bound) for x in (Fraction(n, 7) for n in range(-15, 16)))
    print('EA-E04: x >= -6/7; left/right test pairs', cases)

    equal = Fraction(18 - 6, 8 - 5)
    assert equal == 4 and 18 + 5 * equal == 6 + 8 * equal == 38
    assert all((18 + 5 * d < 6 + 8 * d) == (d > equal) for d in (Fraction(n, 2) for n in range(21)))
    print('EA-E05: equal at d=4, fare=38; A cheaper above 4')

    polynomial = [p - q + r for p, q, r in zip([1, -3, 2], [-2, 4, 5], multiply([0, 1], [-1, 1]), strict=True)]
    assert polynomial == [3, -8, -2] and quadratic(tuple(reversed(polynomial)), -1) == 9
    print('EA-E06: coefficients -2,-8,3; value at -1 is 9')

    coefficients = multiply([2, 3], [2, 3])
    coefficients[0] -= 25
    assert coefficients == multiply([-3, 3], [7, 3])
    discriminant, roots = rational_roots(tuple(reversed(coefficients)))
    assert roots == (Fraction(-7, 3), Fraction(1))
    print('EA-E07: roots -7/3,1; coefficients', coefficients, 'and discriminant', discriminant)

    numerator = multiply([-3, 1], [3, 1])
    denominator = multiply([-3, 1], [2, 1])
    _, excluded = rational_roots(tuple(reversed(denominator)))
    assert numerator == [-9, 0, 1] and denominator == [-6, -1, 1]
    assert excluded == (Fraction(-2), Fraction(3)) and Fraction(numerator[0], denominator[0]) == Fraction(3, 2)
    for x in map(Fraction, range(-10, 11)):
        if x not in excluded:
            assert (x * x - 9) / (x * x - x - 6) == (x + 3) / (x + 2)
    print('EA-E08: excludes -2,3; f(0)=3/2')

    a, b, c = 2, -12, 11
    center = Fraction(-b, 2 * a)
    minimum = quadratic((a, b, c), center)
    assert (center, minimum) == (3, -7)
    assert quadratic((a, b, c), 2) == quadratic((a, b, c), 4) == -5
    assert all(quadratic((a, b, c), x) == a * (x - center) ** 2 + minimum for x in range(-5, 6))
    print('EA-E09: center=3, minimum=-7, f(2)=f(4)=-5')

    cases = [rational_roots((1, -4, k)) for k in [7, 4, -5]]
    assert cases == [(-12, ()), (0, (2,)), (36, (-1, 5))]
    print('EA-E10: D=-12 [], D=0 [2], D=36 [-1,5]')

    def piecewise(x):
        if x <= 2:
            return 3 + 2 * x
        return 7 + (x - 2) ** 2

    assert [piecewise(x) for x in (0, 2, 4)] == [3, 7, 11]
    assert Fraction(7 - 3, 2) == 2
    _, ungated_square_roots = rational_roots((1, -4, 4))
    assert all(x <= 2 for x in ungated_square_roots)
    print('EA-E11: f(0),f(2),f(4)=3,7,11; only x=2')

    determinant = 3 * -1 - 2 * 2
    x = Fraction(19 * -1 - 2, determinant)
    y = Fraction(3 - 2 * 19, determinant)
    assert determinant == -7 and (x, y) == (3, 5)
    assert (3 * x + 2 * y, 2 * x - y) == (19, 1)
    print('EA-E12: x=3, y=5; both equations checked independently')

    assert [x for x in (0, 1, 2) if x * x == x] == [0, 1]
    assert 1 < 3 and -1 > -3 and {x for x in (-3, 3) if x ** 2 == 9} == {-3, 3}
    assert (2 - 2) * (2 + 1) == 0 and 2 + 1 == 3
    print('Misconception checks: lost zero, reversed order, two square solutions, undefined original denominator')


if __name__ == '__main__':
    main()
