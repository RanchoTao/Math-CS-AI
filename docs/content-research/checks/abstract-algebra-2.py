"""Verify the ring-and-field computations with standard-library Python."""

from fractions import Fraction
from itertools import product
from math import gcd


def trim(coefficients, modulus=None):
    coefficients = list(coefficients)
    if modulus is not None:
        coefficients = [value % modulus for value in coefficients]
    while coefficients and coefficients[-1] == 0:
        coefficients.pop()
    return tuple(coefficients)


def multiply(left, right, modulus=None):
    if not left or not right:
        return ()
    coefficients = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            coefficients[i + j] += a * b
    return trim(coefficients, modulus)


def divide(dividend, divisor, prime):
    remainder = list(trim(dividend, prime))
    divisor = trim(divisor, prime)
    inverse_leading = pow(divisor[-1], -1, prime)
    quotient = [0] * max(0, len(remainder) - len(divisor) + 1)
    while len(remainder) >= len(divisor):
        index = len(remainder) - len(divisor)
        coefficient = remainder[-1] * inverse_leading % prime
        quotient[index] = coefficient
        for i, item in enumerate(divisor):
            remainder[index + i] -= coefficient * item
        remainder = list(trim(remainder, prime))
    return trim(quotient, prime), tuple(remainder)


def residue_mul(left, right, divisor, prime):
    return divide(multiply(left, right, prime), divisor, prime)[1]


def value_at(polynomial, x):
    return sum(coefficient * x**power for power, coefficient in enumerate(polynomial))


def quotient_table(divisor, prime):
    elements = [trim(a, prime) for a in product(range(prime), repeat=len(divisor) - 1)]
    table = {(a, b): residue_mul(a, b, divisor, prime) for a in elements for b in elements}
    inverses = {a: b for (a, b), outcome in table.items() if outcome == (1,)}
    return elements, table, inverses


def main():
    p = (1, 0, 1)
    roots = [value_at(p, i) % 3 for i in range(3)]
    elements, table, inverses = quotient_table(p, 3)
    assert roots == [1, 2, 2]
    assert len(elements) == 9 and len(inverses) == 8
    assert inverses[1, 1] == (2, 1) and table[(1, 1), (2, 1)] == (1,)
    print('Lesson example:', roots, len(elements), 'elements;', inverses[1, 1], 'inverse of (1,1)')

    units = {a: b for a, b in product(range(14), repeat=2) if a*b % 14 == 1}
    assert units == {1: 1, 3: 5, 5: 3, 9: 11, 11: 9, 13: 13}
    assert set(units) == {i for i in range(14) if gcd(i, 14) == 1}
    assert 2 * 7 % 14 == 0
    print('RF-E01:', units, '2 * 7 = 0 mod 14')

    sums = {18*a + 30*b for a, b in product(range(-10, 11), repeat=2)}
    common = [n for n in range(-180, 181) if n % 18 == 0 and n % 30 == 0]
    assert all(n % 6 == 0 for n in sums) and 2 * 18 - 30 == 6
    assert common == [-180, -90, 0, 90, 180]
    print('RF-E02:', gcd(18, 30), common[3], 'positive generators')

    representatives = [(5, 7), (-3, -1)]
    answers = [((a + b) % 8, a * b % 8) for a, b in representatives]
    assert answers == [(4, 3), (4, 3)]
    print('RF-E03:', answers)

    f = (2, -5, 0, 1)
    q = (-1, 2, 1)
    assert value_at(f, 2) == 0 and multiply((-2, 1), q) == f
    print('RF-E04:', q, 'coefficients in ascending order; f(2) = 0')

    ideals = [sorted({generator * q % 12 for q in range(12)}) for generator in (2, 4)]
    assert ideals == [[0, 2, 4, 6, 8, 10], [0, 4, 8]]
    assert ideals == [[a for a in range(12) if a % modulus == 0] for modulus in (2, 4)]
    assert 2 not in ideals[1] and 2 * 2 % 12 in ideals[1]
    print('RF-E05:', ideals, 'odd element invertible mod 2; 2 * 2 = 0 mod 4')

    q, r = divide((3, 4, 2, 1), (1, 0, 1), 5)
    assert q == (2, 1) and r == (1, 3)
    print('RF-E06:', q, r, 'ascending quotient and remainder coefficients')

    cubic, quartic = (1, 1, 0, 1), (1, 0, 1, 0, 1)
    values = [[value_at(f, x) % 2 for x in (0, 1)] for f in (cubic, quartic)]
    assert values == [[1, 1], [1, 1]] and multiply((1, 1, 1), (1, 1, 1), 2) == quartic
    print('RF-E07:', values, 'quartic equals the square of (1,1,1)')

    divisor8 = (2, 0, 1)
    a, b = (2, 1), (1, 1)
    assert residue_mul(a, b, divisor8, 3) == ()
    assert residue_mul((0, 1), (0, 1), divisor8, 3) == (1,)
    print('RF-E08:', a, b, 'zero product; x self-inverse')

    squares = {x*x % 5 for x in range(5)}
    assert squares == {0, 1, 4}
    assert residue_mul((2, 1), (2, 4), (2, 0, 1), 5) == (1,)
    print('RF-E09:', sorted(squares), (2, 4), 'inverse coefficients')

    assert 2 * 27 == 9 * 6 == 54
    answer = Fraction(2, 9) / Fraction(-4, 15)
    assert answer == Fraction(-5, 6)
    print('RF-E10:', answer)

    counterexample = multiply((1, 2), (1, 4), 8)
    assert counterexample == (1, 6)
    print('RF-E11:', counterexample, 'of degree', len(counterexample) - 1)

    expected = [{(1,): (1,), (0, 1): (1, 1), (1, 1): (0, 1)}, {(1,): (1,), (0, 1): (0, 1)}]
    divisors2 = [(1, 1, 1), (1, 0, 1)]
    small = [quotient_table(modulus, 2) for modulus in divisors2]
    assert [run[2] for run in small] == expected and [len(run[0]) for run in small] == [4, 4]
    assert small[1][1][(1, 1), (1, 1)] == ()
    print('RF-E12:', [len(run[2]) for run in small], 'units;', expected)

    for all_elements, all_products, all_inverses in [(elements, table, inverses), *small]:
        assert len(all_products) == len(all_elements)**2
        assert all(all_products[a, b] == (1,) for a, b in all_inverses.items())
    print('Project:', [len(elements), *[len(run[0]) for run in small]], 'classes;',
          [len(table), *[len(run[1]) for run in small]], 'products checked')


if __name__ == '__main__':
    main()
