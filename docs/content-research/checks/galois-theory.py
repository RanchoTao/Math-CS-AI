"""Check the Galois examples using exact arithmetic and finite permutations."""

from fractions import Fraction as F
from functools import reduce
from itertools import permutations, product
from math import comb, isqrt
import json
from pathlib import Path


ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
ALPHA = (0, 1, 0, 0)
BETA = (0, 0, 1, 0)
AB = (0, 0, 0, 1)
SIGNS = tuple(product((-1, 1), repeat=2))


def add(u, v):
    return tuple(x + y for x, y in zip(u, v))


def scale(u, value):
    return tuple(x * value for x in u)


def multiply(u, v):
    result = [0] * 4
    for i, x in enumerate(u):
        for j, y in enumerate(v):
            coefficient = x * y * (6 if i & j & 1 else 1) * (10 if i & j & 2 else 1)
            result[i ^ j] += coefficient
    return tuple(result)


def change_sign(value, signs):
    a, b = signs
    return tuple(coefficient * sign for coefficient, sign in zip(value, (1, a, b, a * b)))


def root_polynomial(roots):
    coefficients = [ONE]
    for root in roots:
        following = [ZERO] * (len(coefficients) + 1)
        for i, coefficient in enumerate(coefficients):
            following[i] = add(following[i], scale(multiply(coefficient, root), -1))
            following[i + 1] = add(following[i + 1], coefficient)
        coefficients = following
    return coefficients


def compose(p, q):
    return tuple(p[j] for j in q)


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def derived(group):
    inverses = {p: inverse(p) for p in group}
    commutators = {
        compose(compose(p, q), compose(inverses[p], inverses[q]))
        for p in group for q in group
    }
    generated = {tuple(range(len(next(iter(group)))))}
    queue = list(generated)
    while queue:
        x = queue.pop()
        for generator in commutators:
            value = compose(x, generator)
            if value not in generated:
                generated.add(value)
                queue.append(value)
    return generated


def cyclotomic_product(a, b):
    a0, a1 = a
    b0, b1 = b
    return a0 * b0 - a1 * b1, a0 * b1 + a1 * b0 - a1 * b1


def binary_remainder(value, modulus):
    while value.bit_length() >= modulus.bit_length():
        value ^= modulus << (value.bit_length() - modulus.bit_length())
    return value


def binary_multiply(a, b, modulus):
    raw = 0
    while b:
        if b & 1:
            raw ^= a
        a <<= 1
        b >>= 1
    return binary_remainder(raw, modulus)


def frobenius_orbit(generator, modulus):
    orbit = [generator]
    current = binary_multiply(generator, generator, modulus)
    while current != generator:
        orbit.append(current)
        current = binary_multiply(current, current, modulus)
    return orbit


def check_page_numbering():
    root = Path(__file__).resolve().parents[3]
    page = json.loads((root / "content/pages/galois-theory.json").read_text(encoding="utf-8"))
    assert len(page["exercises"]) == 12
    for i, exercise in enumerate(page["exercises"], 1):
        question, answer, check = exercise["description"].splitlines()
        assert question.startswith(f"GT-E{i:02d}｜题目：")
        assert answer.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_page_numbering()
    assert all(isqrt(n)**2 != n for n in (6, 10, 60))
    assert multiply(ALPHA, BETA) == AB and multiply(AB, AB) == scale(ONE, 60)
    double_alpha = scale(ALPHA, 2)
    generator = add(double_alpha, BETA)
    other = add(double_alpha, scale(BETA, -1))
    assert multiply(generator, generator) == (34, 0, 0, 4)
    assert multiply(generator, other) == scale(ONE, 14)
    conjugates = {change_sign(generator, signs) for signs in SIGNS}
    assert len(conjugates) == 4
    assert root_polynomial(conjugates) == [scale(ONE, n) for n in (196, 0, -68, 0, 1)]
    reciprocal = scale(other, F(1, 14))
    assert multiply(generator, reciprocal) == ONE
    assert scale(add(generator, scale(reciprocal, 14)), F(1, 4)) == ALPHA
    assert scale(add(generator, scale(reciprocal, -14)), F(1, 2)) == BETA
    print("lesson: four sign conjugates; generator polynomial X^4-68X^2+196 and radical recovery")

    assert {12, 27, 12 * 27} == {2**2 * 3, 3**2 * 3, 18**2}
    assert [(2 * sign, 3 * sign) for sign in (1, -1)] == [(2, 3), (-2, -3)]
    print("GT-E01: two generators are 2 and 3 times the same radical; square root of product is 18")

    element = (2, 3, -1, 2)
    sigma, tau = (-1, 1), (1, -1)
    assert change_sign(element, sigma) == (2, -3, -1, -2)
    assert change_sign(element, tau) == (2, 3, 1, -2)
    assert change_sign(change_sign(element, tau), sigma) == (2, -3, 1, 2)
    assert change_sign(change_sign(element, sigma), tau) == (2, -3, 1, 2)
    print("GT-E02: sign images (2,-3,-1,-2), (2,3,1,-2), (2,-3,1,2); maps commute")

    element, smaller = (5, 2, -3, 7), (5, 0, 0, 7)
    first = {s for s in SIGNS if change_sign(element, s) == element}
    second = {s for s in SIGNS if change_sign(smaller, s) == smaller}
    assert first == {(1, 1)} and second == {(1, 1), (-1, -1)}
    assert scale(add(smaller, scale(ONE, -5)), F(1, 14)) == scale(AB, F(1, 2))
    print("GT-E03: general element has trivial stabilizer; second element lies exactly in Q(sqrt(15))")

    element = (2, 1, 0, 0)
    images = [change_sign(element, s) for s in SIGNS]
    assert reduce(add, images) == scale(ONE, 8)
    assert reduce(multiply, images) == scale(ONE, 4)
    assert root_polynomial(set(images)) == [scale(ONE, n) for n in (-2, -4, 1)]
    print("GT-E04: trace 8, norm 4, orbit polynomial X^2-4X-2")

    basis = (ONE, ALPHA, BETA, AB)
    fixed_alpha = {i for i, x in enumerate(basis) if change_sign(x, tau) == x}
    fixed_beta = {i for i, x in enumerate(basis) if change_sign(x, sigma) == x}
    assert fixed_alpha == {0, 1} and fixed_beta == {0, 2} and fixed_alpha & fixed_beta == {0}
    generated = {(a, b) for a, b in product((1, -1), repeat=2)}
    assert generated == set(SIGNS) and multiply(ALPHA, BETA) == AB
    print("GT-E05: intersection fixes only scalars; the union of generators produces the product basis")

    kernel = {s for s in SIGNS if change_sign(AB, s) == AB}
    assert kernel == {(1, 1), (-1, -1)}
    assert {s[0] * s[1] for s in SIGNS} == {-1, 1}
    for s, t in product(SIGNS, repeat=2):
        assert (s[0] * t[0]) * (s[1] * t[1]) == (s[0] * s[1]) * (t[0] * t[1])
    print("GT-E06: restriction has a two-element kernel and two-element image")

    assert all(x**3 - 2 for x in (-2, -1, 1, 2))
    roots_as_powers = ((1, 0), (0, 1), (-1, -1))
    assert len(set(roots_as_powers)) == 3
    assert all(cyclotomic_product(cyclotomic_product(z, z), z) == (1, 0) for z in roots_as_powers)
    actions = {tuple((sign * j + k) % 3 for j in range(3)) for sign in (1, -1) for k in range(3)}
    assert actions == set(permutations(range(3)))
    print("GT-E07: no rational cubic root; three formal roots and six splitting-field permutations")

    assert cyclotomic_product((1, 2), (1, 2)) == (-3, 0)
    rotations = {tuple((j + k) % 3 for j in range(3)) for k in range(3)}
    assert len(rotations) == 3
    conjugate = (0, 2, 1)
    root_stabilizer = {p for p in actions if p[0] == 0}
    assert root_stabilizer == {(0, 1, 2), conjugate}
    rotation = (1, 2, 0)
    assert compose(compose(rotation, conjugate), inverse(rotation)) not in root_stabilizer
    print("GT-E08: rotation subgroup order 3, (1+2*zeta)^2=-3; root stabilizer is not normal")

    modulus = 0b1011
    assert binary_remainder(modulus, 0b10) and binary_remainder(modulus, 0b11)
    orbit = frobenius_orbit(0b10, modulus)
    assert orbit == [0b10, 0b100, 0b110]
    assert [x for x in range(8) if binary_multiply(x, x, modulus) == x] == [0, 1]
    print("GT-E09: F8 Frobenius orbit alpha,alpha^2,alpha^2+alpha; prime field fixed")

    modulus = 0b10011
    assert all(binary_remainder(modulus, factor) for factor in (0b10, 0b11, 0b111))
    orbit = frobenius_orbit(0b10, modulus)
    assert len(orbit) == 4
    beta = 0b110
    assert binary_multiply(beta, beta, modulus) == beta ^ 1
    fixed = []
    for x in range(16):
        square = binary_multiply(x, x, modulus)
        if binary_multiply(square, square, modulus) == x:
            fixed.append(x)
    assert set(fixed) == {0, 1, beta, beta ^ 1}
    print("GT-E10: F16 Frobenius order four; square fixes exactly four field elements")

    assert [comb(3, i) * (-1)**(3 - i) % 3 for i in range(4)] == [2, 0, 0, 1]
    assert {(3 * n) % 3 for n in range(-5, 6)} == {0}
    assert {(1 + 3 * n) % 3 for n in range(-5, 6)} == {1}
    print("GT-E11: one triple root in characteristic three; valuation exponents differ modulo 3")

    s3 = set(permutations(range(3)))
    a3 = derived(s3)
    assert (len(s3), len(a3), len(derived(a3))) == (6, 3, 1)
    s5 = set(permutations(range(5)))
    a5 = derived(s5)
    assert (len(s5), len(a5), len(derived(a5))) == (120, 60, 60)
    print("GT-E12: derived series orders 6,3,1 and 120,60,60")

    for sign in SIGNS:
        for first, second in product(basis, repeat=2):
            assert change_sign(multiply(first, second), sign) == multiply(
                change_sign(first, sign), change_sign(second, sign)
            )
    print("project: four sign automorphisms preserve all 64 basis-product cases")


if __name__ == "__main__":
    main()
