"""Check integer calculations and finite instances of the number theory lesson."""

from fractions import Fraction
from itertools import combinations, product
from math import ceil, floor, gcd, isqrt, lcm, prod


def extended_gcd(first, second):
    old_r, r = first, second
    old_u, u = 1, 0
    old_v, v = 0, 1
    divisions = []
    while r:
        quotient, remainder = divmod(old_r, r)
        divisions.append((old_r, r, quotient, remainder))
        old_r, r = r, remainder
        old_u, u = u, old_u - quotient * u
        old_v, v = v, old_v - quotient * v
    return old_r, old_u, old_v, divisions


def merge_congruences(a, m, b, n):
    divisor = gcd(m, n)
    gap, remainder = divmod(b - a, divisor)
    if remainder:
        return None
    reduced_m, reduced_n = m // divisor, n // divisor
    common, coefficient, _, _ = extended_gcd(reduced_m, reduced_n)
    assert common == 1
    period = m * reduced_n
    return (a + m * coefficient * gap) % period, period


def trial_factors(value):
    factors = []
    candidate = 2
    while candidate * candidate <= value:
        if value % candidate:
            candidate += 1
        else:
            factors.append(candidate)
            value //= candidate
    if value > 1:
        factors.append(value)
    return factors


def is_prime(value):
    return value > 1 and all(value % candidate for candidate in range(2, isqrt(value) + 1))


def roots_of_square(value, prime):
    return [root for root in range(prime) if (root * root - value) % prime == 0]


def legendre_from_roots(value, prime):
    if value % prime == 0:
        return 0
    return 1 if roots_of_square(value, prime) else -1


def main():
    counts = [0, 0]
    for m, n in product(range(2, 17), repeat=2):
        period = lcm(m, n)
        for a, b in product(range(m), range(n)):
            by_search = [x for x in range(period) if x % m == a and x % n == b]
            merged = merge_congruences(a, m, b, n)
            assert len(by_search) <= 1
            assert merged == ((by_search[0], period) if by_search else None)
            counts[bool(by_search)] += 1
    assert sum(counts) == 18225 and all(counts)
    assert merge_congruences(-5, 4, 3, 8) == (3, 8)
    assert merge_congruences(3, 8, -5, 4) == (3, 8)
    print("lesson proof (inconsistent, consistent):", counts, "total", sum(counts))

    example = merge_congruences(5, 14, 9, 20)
    assert example == (89, 140) and gcd(14, 20) == 2 and 14*20 == 280
    assert (9-5)//2 == 2 and 7*3-2*10 == 1
    assert pow(7, -1, 10) * 2 % 10 == 6
    solutions = [x for x in range(280) if (x % 14, x % 20) == (5, 9)]
    assert solutions == [89, 229] and solutions[1] - solutions[0] == 140
    print("lesson example (residue, period and solutions in one product interval):", example, solutions)

    assert divmod(52, 9) == (5, 7) and 2 % 9 != 0
    answer = divmod(-173, 12)
    assert answer == (-15, 7) and -173 - 12*(-14) == -5
    possible = [(q, r) for q, r in product(range(-40, 41), range(12)) if 12*q+r == -173]
    assert possible == [answer]
    print("NT-E01 (quotient, remainder):", answer)

    divisor, u, v, divisions = extended_gcd(391, 299)
    assert (divisor, u, v) == (23, -3, 4)
    assert divisions == [(391, 299, 1, 92), (299, 92, 3, 23), (92, 23, 4, 0)]
    assert u * 391 + v * 299 == gcd(391, 299) == divisor
    multiple = lcm(391, 299)
    assert multiple == 5083 and multiple % 391 == multiple % 299 == 0 and 299 // 23 == 13
    print("NT-E02 (divisions, gcd, coefficients, lcm):", divisions, divisor, (u, v), multiple)

    assert gcd(84, 66) == 6 and (84 // 6, 66 // 6, 30 // 6) == (14, 11, 5)
    assert 14 % 11 == 3 and pow(3, -1, 11) == 4 and 4*5 % 11 == 9
    parametric = [(11*t-2, 3-14*t) for t in range(-50, 51)]
    assert all(84*x + 66*y == 30 for x, y in parametric)
    brute = [(x, y) for x, y in product(range(-40, 41), repeat=2) if 84*x + 66*y == 30]
    assert set(brute) == {(x, y) for x, y in parametric if -40 <= x <= 40 and -40 <= y <= 40}
    bounds = (ceil(Fraction(2, 11)), floor(Fraction(3, 14)))
    assert bounds == (1, 0)
    print("NT-E03 (particular solution, signed steps, incompatible bounds):", (-2, 3), (11, -14), bounds)

    factors = [trial_factors(value) for value in (1573, 247)]
    assert factors == [[11, 11, 13], [13, 19]] and [prod(term) for term in factors] == [1573, 247]
    assert all(is_prime(p) and p < 25 for p in (11, 13, 19))
    assert divmod(1573, 11) == (143, 0) and divmod(143, 11) == (13, 0)
    assert (gcd(1573, 247), lcm(1573, 247)) == (13, 29887)
    print("NT-E04 (factors, gcd, lcm):", factors, 13, 29887)

    modulus, a, b = 21, 6, 14
    assert a*b == 84 == 4*modulus and gcd(a, modulus) == 3
    assert a*b % modulus == 0 and a % modulus and b % modulus
    print("NT-E05 (composite counterexample product, gcd):", a*b, gcd(a, modulus))

    assert gcd(18, 30) == 6 and (18//6, 12//6, 30//6) == (3, 2, 5)
    assert pow(3, -1, 5) == 2
    linear = [[x for x in range(30) if (18*x - target) % 30 == 0] for target in (12, 13)]
    assert linear == [[4, 9, 14, 19, 24, 29], []]
    print("NT-E06 (right sides 12 and 13):", linear)

    compatible = merge_congruences(8, 18, 20, 30)
    assert gcd(18, 30) == 6 and ((20-8) % 6, (21-8) % 6) == (0, 1)
    assert compatible == (80, 90) and (80 % 18, 80 % 30) == (8, 20)
    assert merge_congruences(8, 18, 21, 30) is None
    assert pow(3, -1, 5)*2 % 5 == 4
    print("NT-E07 (compatible, incompatible):", compatible, None)

    pair = merge_congruences(1, 4, 3, 7)
    assert pair == (17, 28) and pow(4, -1, 7) == 2 and 17 % 9 == 8 and 28 % 9 == 1
    triple = merge_congruences(*pair, 2, 9)
    assert triple == (101, 252)
    within_interval = [x for x in range(100, 1001) if (x % 4, x % 7, x % 9) == (1, 3, 2)]
    assert within_interval == [101, 353, 605, 857]
    assert within_interval[0]-252 == -151 and within_interval[-1]+252 == 1109
    print("NT-E08 (pair, triple, restricted solutions):", pair, triple, within_interval)

    assert is_prime(29) and gcd(7, 29) == 1 and divmod(345, 28) == (12, 9)
    powers = [pow(7, exponent, 29) for exponent in (2, 4, 8, 9, 345)]
    assert powers == [20, 23, 7, 20, 20] and pow(29, 28, 29) == 0
    print("NT-E09 (powers of 7, power of 29):", powers, 0)

    multiples = [sum(k % d == 0 for k in range(1, 73)) for d in (2, 3, 6)]
    phi = sum(gcd(k, 72) == 1 for k in range(1, 73))
    assert trial_factors(72) == [2, 2, 2, 3, 3] and gcd(5, 72) == 1
    assert multiples == [36, 24, 12] and phi == 24 and 83 % phi == 11
    powers = [pow(5, exponent, 72) for exponent in (2, 4, 8, 11, 83)]
    assert 25*25*5 == 3125 and powers == [25, 49, 25, 29, 29]
    print("NT-E10 (multiples, totient, powers):", multiples, phi, powers)

    assert is_prime(17)
    squares = [pow(x, 2, 17) for x in range(1, 9)]
    roots = roots_of_square(13, 17)
    power = [pow(3, exponent, 17) for exponent in (2, 4, 8)]
    assert squares == [1, 4, 9, 16, 8, 2, 15, 13] and roots == [8, 9]
    assert power == [9, 13, 16] and not roots_of_square(3, 17)
    print("NT-E11 (squares, roots of 13, powers of 3):", squares, roots, power)

    assert all(is_prime(p) and p % 4 == 3 for p in (7, 23, 19))
    squares_mod_7 = {pow(x, 2, 7) for x in range(1, 7)}
    assert squares_mod_7 == {1, 2, 4} and (23 % 7, 19 % 7) == (2, 5)
    symbols = [legendre_from_roots(7, prime) for prime in (23, 19)]
    assert symbols == [-1, 1] and [roots_of_square(7, prime) for prime in (23, 19)] == [[], [8, 11]]
    primes = [candidate for candidate in range(3, 40, 2) if is_prime(candidate)]
    for p, q in combinations(primes, 2):
        exponent = ((p-1)//2) * ((q-1)//2)
        assert legendre_from_roots(p, q) * legendre_from_roots(q, p) == (-1)**exponent
    print("NT-E12 (symbols, roots modulo 19):", symbols, [8, 11])
    print("PASS: lesson and all 12 exercise checks")


if __name__ == "__main__":
    main()
