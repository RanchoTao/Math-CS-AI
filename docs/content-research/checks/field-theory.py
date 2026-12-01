"""Exact arithmetic for the original Field Theory lesson and exercises."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import gcd


def show(label, value):
    print(f"{label}: {value}")


def trim(poly, characteristic=0):
    values = [a % characteristic if characteristic else a for a in poly] or [0]
    while len(values) > 1 and values[-1] == 0:
        values.pop()
    return tuple(values)


def add(a, b, characteristic=0):
    out = [0] * max(len(a), len(b))
    for poly in (a, b):
        for i, value in enumerate(poly):
            out[i] += value
    return trim(out, characteristic)


def multiply(a, b, characteristic=0):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out, characteristic)


def reduce(poly, monic_modulus, characteristic=0):
    out = list(trim(poly, characteristic))
    degree = len(monic_modulus) - 1
    while len(out) > degree:
        offset = len(out) - len(monic_modulus)
        lead = out[-1]
        for i, coefficient in enumerate(monic_modulus):
            out[i + offset] -= lead * coefficient
        out = list(trim(out, characteristic))
    return tuple(out)


def ring_product(modulus, characteristic=0):
    def mul(a, b):
        return reduce(multiply(a, b, characteristic), modulus, characteristic)
    return mul


def power(x, exponent, mul):
    value = (1,)
    for _ in range(exponent):
        value = mul(value, x)
    return value


def eval_at(coefficients, x, mul, characteristic=0):
    value = (0,)
    for constant in reversed(coefficients):
        value = add(mul(value, x), (constant,), characteristic)
    return value


def scalar_eval(poly, x, characteristic=0):
    result = sum(coeff * x ** i for i, coeff in enumerate(poly))
    return result % characteristic if characteristic else result


def rational_root_candidates(poly):
    assert poly[-1] == 1 and poly[0]
    constant = abs(poly[0])
    return [sign * i for i in range(1, constant + 1) if constant % i == 0 for sign in (-1, 1)]


def irreducible_by_rational_roots(poly):
    assert len(poly) in (3, 4)
    return all(scalar_eval(poly, x) != 0 for x in rational_root_candidates(poly))


def derivative(poly, characteristic=0):
    return trim((i * x for i, x in enumerate(poly) if i), characteristic)


def tensor_product(a, b, x_modulus, y_modulus):
    """Sparse bivariate multiplication with two independent monic relations."""
    out = defaultdict(int)
    for (i, j), first in a.items():
        for (k, ell), second in b.items():
            xs = reduce([0] * (i + k) + [1], x_modulus)
            ys = reduce([0] * (j + ell) + [1], y_modulus)
            for u, x in enumerate(xs):
                for v, y in enumerate(ys):
                    out[(u, v)] += x * y * first * second
    return {exponents: c for exponents, c in out.items() if c}


def tensor_sum(*items):
    out = defaultdict(int)
    for item in items:
        for exponents, c in item.items():
            out[exponents] += c
    return {exponents: c for exponents, c in out.items() if c}


def all_residues(p, degree):
    return tuple(trim(item, p) for item in product(range(p), repeat=degree))


alpha_mod, beta_mod = (-5, 0, 1), (-7, 0, 0, 1)
assert all(irreducible_by_rational_roots(poly) for poly in (alpha_mod, beta_mod))
m, n = len(alpha_mod) - 1, len(beta_mod) - 1
assert gcd(m, n) == 1 and [d for d in range(1, m * n + 1) if d % m == d % n == 0] == [6]
ab = {(1, 0): 1, (0, 1): 1}
cube = tensor_product(tensor_product(ab, ab, alpha_mod, beta_mod), ab, alpha_mod, beta_mod)
coordinates = tuple(cube.get((i, j), 0) for j, i in product(range(n), range(m)))
assert coordinates == (7, 5, 15, 0, 0, 3)
show("worked independent degrees, compositum degree, and coordinates", (m, n, m * n, coordinates))

poly = (-7, 0, 1)
mul = ring_product(poly)
assert irreducible_by_rational_roots(poly)
result = mul((3, 2), (1, -1))
inverse = (-Q(1, 6), -Q(1, 6))
assert result == (-11, -1) and mul((1, -1), inverse) == (1,)
show("FT-E01 degree, product, inverse", (len(poly) - 1, result, inverse))

mod13 = (-13, 0, 1)
mul = ring_product(mod13)
beta = (Q(2, 3), Q(1, 3))
candidate = (-1, -Q(4, 3), 1)
assert irreducible_by_rational_roots(mod13) and eval_at(candidate, beta, mul) == (0,)
assert add(mul((3,), beta), (-2,)) == (0, 1)
show("FT-E02 minimal polynomial coefficients and recovered square root", (candidate, (0, 1)))

quartic = (-3, 0, 0, 0, 1)
assert quartic[-1] % 3 and all(x % 3 == 0 for x in quartic[:-1]) and quartic[0] % 9
assert irreducible_by_rational_roots((-3, 0, 1))
mul = ring_product(quartic)
degrees = 4, 2, 4 // 2
assert degrees == (4, 2, 2)
assert mul((0, 1), (0, 1)) == (0, 0, 1)
prod = mul((1, 0, 1), (2, 1))
assert prod == (2, 1, 2, 1)
show("FT-E03 tower degrees and product", (degrees, prod))

mod6 = (-6, 0, 1)
assert irreducible_by_rational_roots(mod6)
u, v = (0, 1), (1, 1)
mul = ring_product(mod6)
candidate = (-5, -2, 1)
assert eval_at(candidate, v, mul) == (0,) and add(v, (-1,)) == u and v[1] != 0
assert mul(u, v) == (6, 1)
show("FT-E04 minimum-polynomial coefficients, product, degrees", (candidate, mul(u, v), (2, 2, 2)))

assert len(range(0, 7)) == 7 > 6 and 6 % 4 != 0
assert trim([0] * 6 + [1]) != (0,)  # A formal nonzero polynomial does not vanish at t.
show("FT-E05 ambient degree, number of powers, possible intermediate degrees", (6, 7, [d for d in range(1, 7) if 6 % d == 0]))

real_mod, zeta_mod = (-11, 0, 0, 1), (1, 1, 1)
assert irreducible_by_rational_roots(real_mod) and zeta_mod[1] ** 2 - 4 * zeta_mod[0] < 0
root_1 = {(1, 0): 1}
root_2 = {(1, 1): 1}
root_3 = {(1, 0): -1, (1, 1): -1}
for root in (root_1, root_2, root_3):
    square = tensor_product(root, root, real_mod, zeta_mod)
    assert tensor_product(square, root, real_mod, zeta_mod) == {(0, 0): 11}
assert tensor_sum(root_1, root_2, root_3) == {}
root_product = tensor_product(tensor_product(root_1, root_2, real_mod, zeta_mod), root_3, real_mod, zeta_mod)
assert root_product == {(0, 0): 11}
show("FT-E06 two extension steps, total degree, and product", ((3, 2), 3 * 2, root_product[(0, 0)]))

f, g = (1, 0, 0, 2, 0, 0, 1), (0, 2, 0, 1)
poly3 = lambda a, b: multiply(a, b, 3)
assert power((1, 1), 6, poly3) == f
assert poly3(poly3((0, 1), (2, 1)), (1, 1)) == g
assert derivative(f, 3) == (0,) and derivative(g, 3) == (2,)
root_sets = [[x for x in range(3) if scalar_eval(poly, x, 3) == 0] for poly in (f, g)]
assert root_sets == [[2], [0, 1, 2]]
show("FT-E07 derivative coefficients, roots, and multiplicities", (derivative(f, 3), derivative(g, 3), root_sets, [[6], [1, 1, 1]]))

mod8 = (1, 0, 1, 1)
assert all(scalar_eval(mod8, a, 2) != 0 for a in range(2))
mul8 = ring_product(mod8, 2)
t = (0, 1)
elements8 = all_residues(2, 3)
assert len(elements8) == 8
t3, t4 = (power(t, exponent, mul8) for exponent in (3, 4))
assert (t3, t4) == ((1, 0, 1), (1, 1, 1))
inverses = [b for b in elements8 if mul8((1, 1), b) == (1,)]
assert inverses == [(0, 0, 1)]
assert all(sum(mul8(a, b) == (1,) for b in elements8) == 1 for a in elements8 if a != (0,))
show("FT-E08 field size, t^3, t^4, inverse coefficients", (len(elements8), t3, t4, inverses[0]))

mod9 = (1, 0, 1)
assert all(scalar_eval(mod9, a, 3) != 0 for a in range(3))
mul9 = ring_product(mod9, 3)
elements9 = all_residues(3, 2)
values9 = power((1, 1), 2, mul9), power(t, 3, mul9), power((1, 1), 3, mul9)
fixed9 = [a for a in elements9 if power(a, 3, mul9) == a]
assert values9 == ((0, 2), (0, 2), (1, 2)) and fixed9 == [(0,), (1,), (2,)]
show("FT-E09 powers and Frobenius fixed residues", (values9, fixed9))

mod16 = (1, 1, 0, 0, 1)
quad = (1, 1, 1)
assert all(scalar_eval(mod16, a, 2) != 0 for a in range(2))
monic_irred_quadratics = [(*prefix, 1) for prefix in product(range(2), repeat=2) if all(scalar_eval((*prefix, 1), a, 2) for a in range(2))]
assert monic_irred_quadratics == [quad] and reduce(mod16, quad, 2) == (1,)
mul16 = ring_product(mod16, 2)
s = power(t, 5, mul16)
subfield = {(0,), (1,), s, add(s, (1,), 2)}
assert len(subfield) == 4 and s == (0, 1, 1) and power(s, 2, mul16) == (1, 1, 1)
assert {a for a in all_residues(2, 4) if power(a, 4, mul16) == a} == subfield
assert {add(a, b, 2) for a, b in product(subfield, repeat=2)} <= subfield
assert {mul16(a, b) for a, b in product(subfield, repeat=2)} <= subfield
assert 4 % 3 != 0
show("FT-E10 s, s^2, four-element subfield, possible relative degrees", (s, power(s, 2, mul16), sorted(subfield), [1, 2, 4]))

assert all(scalar_eval(quad, a, 2) != 0 for a in range(2))
# Sample exponents provide concrete witnesses of the parity argument.
even = {2 * n for n in range(6)}
odd = {2 * n + 1 for n in range(6)}
assert not even & odd and (-2) % 2 == 0
# Use X-coefficients in F_2[t]: (X - gamma)^2 has middle coefficient zero.
assert multiply((1, 1), (1, 1), 2) == (1, 0, 1)
show("FT-E11 residue values of g, exponent parity, extension degree and root multiplicity", ([scalar_eval(quad, a, 2) for a in range(2)], (0, 1), 2, 2))

orbits = []
for base in (t, (1, 1)):
    orbit = [base]
    for _ in range(2):
        orbit.append(mul8(orbit[-1], orbit[-1]))
    assert mul8(orbit[-1], orbit[-1]) == base
    orbits.append(orbit)
assert orbits == [[(0, 1), (0, 0, 1), (1, 1, 1)], [(1, 1), (1, 0, 1), (0, 1, 1)]]
assert {x for orbit in orbits for x in orbit} | {(0,), (1,)} == set(elements8)
sums = [add(add(orbit[0], orbit[1], 2), orbit[2], 2) for orbit in orbits]
assert sums == [(1,), (0,)]
other = (1, 1, 0, 1)
assert all(eval_at(other, value, mul8, 2) == (0,) for value in orbits[1])
assert all(scalar_eval(other, a, 2) != 0 for a in range(2))
assert all(power(a, 8, mul8) == a for a in elements8)
show("FT-E12 square orbits, orbit sums, shifted minimal polynomial coefficients", (orbits, sums, other))
