"""Exact checks for the algebraic-number-theory lesson and exercises."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, prod


def verify(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def multiply(left, right, d):
    a, b = left
    c, e = right
    return a * c + d * b * e, a * e + b * c


def trace(element):
    return 2 * element[0]


def norm(element, d):
    a, b = element
    return a * a - d * b * b


def det(left, right):
    return left[0] * right[1] - left[1] * right[0]


def discriminant(basis, d):
    trace_matrix = [tuple(trace(multiply(a, b, d)) for b in basis) for a in basis]
    return det(*trace_matrix)


def index(vectors):
    return gcd(*(det(a, b) for a, b in combinations(vectors, 2)))


def same_ideal(left, right):
    # Their sum has the same index exactly when the two full-rank lattices agree.
    return index(left) == index(right) == index(left + right)


def principal(element, d):
    return [element, multiply(element, (0, 1), d)]


def linear_prime(p, root):
    return [(p, 0), (-root, 1)]


def ideal_product(left, right, d):
    return [multiply(a, b, d) for a, b in product(left, right)]


def roots(p, linear, constant):
    return [x for x in range(p) if (x * x + linear * x + constant) % p == 0]


def prime_data(p, linear, constant):
    candidates = roots(p, linear, constant)
    if not candidates:
        return "inert", [], [(1, 2, p * p)]
    if len(candidates) == 1:
        assert (2 * candidates[0] + linear) % p == 0
        return "ramified", candidates, [(2, 1, p)]
    return "split", candidates, [(1, 1, p)] * 2


def norm_representations(n, d):
    assert n > 0 and d < 0
    return [(a, b) for a in range(-isqrt(n), isqrt(n) + 1)
            for b in range(-isqrt(n // -d), isqrt(n // -d) + 1)
            if norm((a, b), d) == n]


def evaluate(element, p, root):
    a, b = element
    return (a + b * root) % p


def residue_product(left, right, p, d):
    return tuple(value % p for value in multiply(left, right, d))


def check_lesson():
    d = -10
    basis = [(1, 0), (0, 1)]
    verify("lesson basis discriminant", discriminant(basis, d), -40)
    verify("lesson root data for 2, 3, 7",
           [prime_data(p, 0, -d) for p in (2, 3, 7)],
           [("ramified", [0], [(2, 1, 2)]), ("inert", [], [(1, 2, 9)]),
            ("split", [2, 5], [(1, 1, 7), (1, 1, 7)])])

    p2, p72, p75 = linear_prime(2, 0), linear_prime(7, 2), linear_prime(7, 5)
    a = (2, 1)
    report_value = (
        [index(ideal) for ideal in (p2, p72, p75)], norm(a, d), index(principal(a, d)),
        evaluate(a, 2, 0), evaluate(a, 7, 2), evaluate(a, 7, 5),
    )
    verify("lesson index/norm and residues", report_value, ([2, 7, 7], 14, 14, 0, 4, 0))
    verify("lesson norm-2 and norm-7 generator candidates",
           [norm_representations(n, d) for n in (2, 7)], [[], []])
    verify("lesson three exact ideal equalities",
           (same_ideal(principal((2, 0), d), ideal_product(p2, p2, d)),
            same_ideal(principal((7, 0), d), ideal_product(p72, p75, d)),
            same_ideal(principal(a, d), ideal_product(p2, p75, d))),
           (True, True, True))


def check_exercises():
    d = -10
    elements = [(Fraction(1, 2), Fraction(1, 2)), (Fraction(1, 3), Fraction(1, 3))]
    verify("AN-E01 trace/norm/minimal polynomial coefficients (linear, constant)",
           [(trace(a), norm(a, 13), (-trace(a), norm(a, 13))) for a in elements],
           [(1, -3, (-1, -3)), (Fraction(2, 3), Fraction(-4, 3), (Fraction(-2, 3), Fraction(-4, 3)))])

    theta = (Fraction(1, 2), Fraction(1, 2))
    trace_data = [
        discriminant([(1, 0), theta], 17),
        discriminant([(1, 0), (0, 1)], 17),
        abs(det((1, 0), (-1, 2))),
    ]
    verify("AN-E02 field/order discriminants and index", trace_data, [17, 68, 2])

    a, b = (2, 1), (1, -2)
    ab = multiply(a, b, d)
    verify("AN-E03 product and element/ideal norms",
           (ab, norm(a, d), norm(b, d), norm(ab, d), index(principal(ab, d))),
           ((22, -3), 14, 41, 574, 574))

    p = 7
    test = (4, 2)
    verify("AN-E04 roots, residues, distinguishing element and quotient size",
           (roots(p, 0, -d), tuple(evaluate(test, p, r) for r in (2, 5)),
            tuple(evaluate((-2, 1), p, r) for r in (2, 5)),
            tuple(index(linear_prime(p, r)) for r in (2, 5))),
           ([2, 5], (1, 0), (0, 3), (7, 7)))

    field = list(product(range(3), repeat=2))
    inverses = [x for x in field if residue_product((1, 1), x, 3, d) == (1, 0)]
    verify("AN-E05 mod-3 roots, field size and inverse", (roots(3, 0, -d), len(field), inverses),
           ([], 9, [(2, 1)]))

    primes = (2, 3, 5, 7, 11, 17)
    output = [prime_data(p, 0, -d) for p in primes]
    verify("AN-E06 splitting data", output,
           [("ramified", [0], [(2, 1, 2)]), ("inert", [], [(1, 2, 9)]),
            ("ramified", [0], [(2, 1, 5)]), ("split", [2, 5], [(1, 1, 7)] * 2),
            ("split", [1, 10], [(1, 1, 11)] * 2), ("inert", [], [(1, 2, 289)])])
    verify("AN-E06 dimension and norm identities",
           [(sum(e * f for e, f, _ in facts), prod(n ** e for e, _, n in facts)) for _, _, facts in output],
           [(2, p * p) for p in primes])

    ideal3 = linear_prime(3, 0)
    verify("AN-E07 discriminant/index/generators and square",
           (discriminant([(1, 0), (0, 1)], -6), index(ideal3), norm_representations(3, -6),
            same_ideal(ideal_product(ideal3, ideal3, -6), principal((3, 0), -6))),
           (-24, 3, [], True))

    beta = (3, 2)
    first = linear_prime(7, 2)
    verify("AN-E08 factor supported at root 2",
           (norm(beta, d), [evaluate(beta, 7, r) for r in (2, 5)],
            same_ideal(principal(beta, d), ideal_product(first, first, d))),
           (49, [0, 6], True))

    verify("AN-E09 full/order data at p=2",
           (abs(det((1, 0), (-1, 2))), prime_data(2, -1, -3), prime_data(2, 0, -13),
            tuple(x % 2 for x in (-1, 2))),
           (2, ("inert", [], [(1, 2, 4)]), ("ramified", [1], [(2, 1, 2)]), (1, 0)))

    plus, minus = (1, 1), (1, -1)
    p11a, p11b = linear_prime(11, 1), linear_prime(11, 10)
    verify("AN-E10 split generators",
           (roots(11, 0, -d), multiply(plus, minus, d), norm(plus, d), norm(minus, d),
            [evaluate(plus, 11, r) for r in (1, 10)],
            [evaluate(minus, 11, r) for r in (1, 10)],
            same_ideal(principal(plus, d), p11b), same_ideal(principal(minus, d), p11a)),
           ([1, 10], (11, 0), 11, 11, [2, 0], [0, 2], True, True))

    delta = abs(discriminant([(1, 0), (0, 1)], d))
    assert 4 * delta < (5 * 3) ** 2  # pi > 3 then gives 2*sqrt(delta)/pi < 5.
    prime_norms = [n for p in (2, 3) for _, _, n in prime_data(p, 0, -d)[2]]
    candidates = [2 ** exponent for exponent in range(3) if 2 ** exponent <= 4]
    verify("AN-E11 prime norms over 2 and 3, possible integral representative norms",
           (prime_norms, candidates), ([2, 9], [1, 2, 4]))

    s = (0, 1)
    s_cube = residue_product(residue_product(s, s, 3, d), s, 3, d)
    conjugate_residues = [(-r) % 7 for r in roots(7, 0, -d)]
    all_degree_two_match = all(
        residue_product(residue_product(x, x, 3, d), x, 3, d) == (x[0], (-x[1]) % 3)
        for x in field
    )
    verify("AN-E12 inert cube, conjugate roots and Frobenius on all residues",
           (s_cube, conjugate_residues, all_degree_two_match), ((0, 2), [5, 2], True))


if __name__ == "__main__":
    check_lesson()
    check_exercises()
