
"""Verify the numerical examples in Analytic Number Theory."""
from collections import Counter
from fractions import Fraction as F
from itertools import accumulate, combinations, product
from math import factorial, gcd, log, prod


def check(label, result, expected):
    assert result == expected, (label, result, expected)
    print(label, result, flush=True)


def factors(n):
    result = Counter()
    k = 2
    while k * k <= n:
        while n % k == 0:
            result[k] += 1
            n //= k
        k += 1
    if n > 1:
        result[n] += 1
    return result


def divisors(n):
    return (d for d in range(1, n + 1) if n % d == 0)


def primes(n):
    return [p for p in range(2, n + 1) if factors(p) == {p: 1}]


def mu(n):
    data = factors(n)
    return 0 if any(k > 1 for k in data.values()) else (-1) ** len(data)


def mangoldt_base(n):
    data = factors(n)
    return next(iter(data)) if len(data) == 1 else 1


def chi(n):
    return (0, 1, 0, -1)[n % 4]


def example():
    included = (2, 3, 5)
    truncated = prod(1 / (1 - F(1, p * p)) for p in included)
    missing = next(k for k in range(1, 100) if set(factors(k)) - set(included))
    upper = truncated + F(1, missing - 1)
    good_bases = [mangoldt_base(d) for d in divisors(180) if mangoldt_base(d) in included]
    check("Example", (truncated, missing, upper, sorted(good_bases), prod(good_bases),
                      mangoldt_base(180)), (F(25, 16), 7, F(83, 48), [2, 2, 3, 3, 5], 180, 1))
    print("Derivation: verified convolution coefficients on n=1..200")
    for n in range(1, 201):
        assert sum(mu(d) for d in divisors(n)) == (n == 1)
        assert prod(mangoldt_base(d) for d in divisors(n)) == n


def exercises():
    table = [(mu(n), sum(gcd(k, n) == 1 for k in range(1, n + 1)),
              len(list(divisors(n))), mangoldt_base(n)) for n in (84, 125)]
    check("AN-E01 (last column is exp(Lambda))", table, [(0, 24, 12, 1), (0, 100, 4, 5)])
    grouped = Counter(gcd(a, 105) for a in range(1, 106))
    check("AN-E02", (sum(grouped.values()), grouped[1], sum(mu(d) * (105 // d) for d in divisors(105))),
          (105, 48, 48))

    values = (2, -1, 3, -2)
    prefix = list(accumulate(values))
    terms = [prefix[i - 1] * (F(1, i) - F(1, i + 1)) for i in range(1, 4)] + [F(prefix[-1], 4)]
    check("AN-E03", (prefix, terms, sum(terms), sum(F(a, j) for j, a in enumerate(values, 1))),
          ([2, 1, 4, 2], [1, F(1, 6), F(1, 3), F(1, 2)], 2, 2))
    n = 16
    zeta_bound, derivative_bound = F(1, n), (1 + log(n)) / n
    assert sum(1 / (k * k) for k in range(n + 1, 20_001)) < zeta_bound
    assert sum(log(k) / (k * k) for k in range(n + 1, 20_001)) < derivative_bound
    check("AN-E04 (integral bounds, second decimal)", (zeta_bound, round(derivative_bound, 9)),
          (F(1, 16), 0.235786795))

    parts = [F(1, n*n) - (F(1, n) - F(1, n + 1)) for n in (1, 2)]
    check("AN-E05 (residue, pieces, total)", (1, parts, sum(parts)), (1, [F(1, 2), F(1, 12)], F(7, 12)))
    assert all(chi(a*b) == chi(a)*chi(b) for a, b in product(range(4), repeat=2))
    partial = [sum(chi(n) for n in range(1, m + 1)) for m in (17, 18, 19)]
    local = prod(1 / (1 - F(chi(p), p*p)) for p in (3, 5))
    check("AN-E06", (partial, local), ([1, 1, 0], F(15, 16)))

    lower = sum(F((-1) ** i, 2*i + 1) for i in range(4))
    upper = lower + F(1, 9)
    check("AN-E07", (lower, upper, upper - lower), (F(76, 105), F(263, 315), F(1, 9)))

    survivors = [n for n in range(1, 66) if gcd(n, 2*3*5) == 1]
    exceptions = [n for n in survivors if n not in primes(65)]
    exact = sum((-1)**r * (65 // prod(q)) for r in range(4)
                for q in combinations((2, 3, 5), r))
    check("AN-E08", (len(survivors), exact, exceptions, len(primes(65))), (17, 17, [1, 49], 18))

    layers = [sum((-1)**r * (80 // prod(q)) for q in combinations((2, 3, 7), r))
              for r in range(4)]
    bounds = list(accumulate(layers))
    check("AN-E09", (bounds[1:], sum(gcd(n, 42) == 1 for n in range(1, 81))), ([3, 24, 23], 23))

    p25 = primes(25)
    prime_power_product = prod(mangoldt_base(n) for n in range(1, 26))
    check("AN-E10 (counts, exp theta, exp difference)",
          (len(p25), prod(p25), prime_power_product // prod(p25)), (9, 223092870, 120))

    base_exponents = Counter()
    for m in range(2, 11):
        base = mangoldt_base(m)
        if base > 1:
            base_exponents[base] += 10 // m
    weighted_prod = prod(p**e for p, e in base_exponents.items())
    check("AN-E11", (sorted(base_exponents.items()), weighted_prod, factorial(10)),
          ([(2, 8), (3, 4), (5, 2), (7, 1)], 3628800, 3628800))

    p16 = primes(16)
    edge = log(prod(p16)) / log(16)
    integral = sum(sum(log(p) for p in p16 if p <= a) * (1 / log(a) - 1 / log(b))
                   for a, b in zip(p16, p16[1:] + [16]))
    assert abs(integral - (len(p16) - edge)) < 1e-12
    check("AN-E12 (product, prime count, integral identity)",
          (prod(p16), len(p16), round(edge + integral, 12)), (30030, 6, 6))


if __name__ == "__main__":
    example()
    exercises()
