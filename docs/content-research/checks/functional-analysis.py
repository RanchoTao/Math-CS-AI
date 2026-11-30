"""Independent arithmetic checks for norms, duality and orthogonal projection."""
from fractions import Fraction as F
from math import isqrt, sqrt


def record(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def squared(x):
    return dot(x, x)


def matrix_apply(matrix, vector):
    return tuple(dot(row, vector) for row in matrix)


def maximum_norm(values):
    return max(map(abs, values))


def project_orthogonal(x, basis):
    coefficients = [F(dot(x, v), squared(v)) for v in basis]
    projection = tuple(dot(coefficients, column) for column in zip(*basis))
    residual = tuple(a - b for a, b in zip(x, projection))
    return coefficients, projection, residual


def poly_multiply(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, a_i in enumerate(a):
        for j, b_j in enumerate(b):
            result[i + j] += a_i * b_j
    return result


def integrate_unit(coefficients):
    return sum(F(c, k + 1) for k, c in enumerate(coefficients))


x, v = (3, 2, -1), (2, -1, 2)
coeffs, projection, residual = project_orthogonal(x, [v])
record("example dot, direction norm squared, projection coefficient", (dot(x, v), squared(v), coeffs[0]), (2, 9, F(2, 9)))
record("example projection, residual, original and projected norm squared", (projection, residual, squared(x), squared(projection)), ((F(4, 9), F(-2, 9), F(4, 9)), (F(23, 9), F(20, 9), F(-13, 9)), 14, F(4, 9)))
record("example residual dot and distance squared", (dot(v, residual), squared(residual)), (0, F(122, 9)))

value = (3, -4)
record("FA-E01 l1, l2, infinity norms", (sum(map(abs, value)), isqrt(squared(value)), maximum_norm(value)), (7, 5, 4))
n, m = 2, 5
terms = [F(1, 2**k) for k in range(1, m + 1)]
partial = terms[:n] + [0] * (m - n)
difference = squared([a - b for a, b in zip(terms, partial)])
record("FA-E02 squared finite distance and infinite tail bound", (difference, F(1, 3 * 4**n)), (F(21, 1024), F(1, 48)))

matrix = [(2, -1, 0), (0, 3, -4)]
rows = [sum(map(abs, row)) for row in matrix]
x = (0, 1, -1)
record("FA-E03 row sums, witness norm and action", (rows, maximum_norm(x), matrix_apply(matrix, x)), ([3, 7], 1, (-1, 7)))
coeff = (2, -3, 1)
x = (0, -1, 0)
record("FA-E04 l1-dual norm, witness l1 norm and value", (maximum_norm(coeff), sum(map(abs, x)), dot(coeff, x)), (3, 1, 3))

v = (1, 2)
on_line_norm = F(4, maximum_norm(v))
extensions = [(0, 2), (4, 0)]
record("FA-E05 original norm, restrictions and extension norms", (on_line_norm, [dot(coeff, v) for coeff in extensions], [sum(map(abs, coeff)) for coeff in extensions]), (2, [4, 4], [2, 4]))
for n, answer in [(1, 1), (4, 2), (9, 3)]:
    witness_xn = F(1, isqrt(n))
    record(f"FA-E06 n={n} functional norm and response", (n * 1, n * witness_xn), (n, answer))
for n in (1, 4, 16, 64):
    witness = [F(1, n)] * n
    record(f"FA-E07 N={n}, l1 and squared l2 norms", (sum(map(abs, witness)), squared(witness)), (1, F(1, n)))
    print(f"FA-E07 N={n}, l2 norm:", sqrt(squared(witness)))

x, basis = (2, 3, 4), [(1, 1, 0), (1, -1, 0)]
assert dot(*basis) == 0
coeffs, projection, residual = project_orthogonal(x, basis)
record("FA-E08 norm squares, coefficients, projection, residual and distance", ([squared(v) for v in basis], coeffs, projection, residual, isqrt(int(squared(residual)))), ([2, 2], [F(5, 2), F(-1, 2)], (2, 3, 0), (0, 0, 4), 4))
ns = [2, 4, 8]
test = [F(1, k) for k in range(1, max(ns) + 1)]
rows = [tuple(int(i == n) for i in range(1, max(ns) + 1)) for n in ns]
record("FA-E09 e_n squared norms and functional readings", ([squared(e) for e in rows], [dot(e, test) for e in rows]), ([1, 1, 1], [F(1, 2), F(1, 4), F(1, 8)]))
record("FA-E10 n e_n squared norms and fixed functional readings", ([squared([n * x for x in e]) for n, e in zip(ns, rows)], [dot([n * x for x in e], test) for n, e in zip(ns, rows)]), ([4, 16, 64], [1, 1, 1]))

x, v = (3, -1), (1, 1)
a, _, representative = project_orthogonal(x, [v])
record("FA-E11 minimizer parameter, representative, quotient norm squared", (a[0], representative, squared(representative)), (1, (2, -2), 8))
print("FA-E11 quotient norm:", sqrt(squared(representative)))

source = (0, 0, 1)
functions = [(1,), (0, 1)]
gram = [[integrate_unit(poly_multiply(a, b)) for b in functions] for a in functions]
rhs = [integrate_unit(poly_multiply(source, a)) for a in functions]
det = gram[0][0] * gram[1][1] - gram[0][1] * gram[1][0]
solution = ((rhs[0] * gram[1][1] - rhs[1] * gram[0][1]) / det,
            (gram[0][0] * rhs[1] - gram[1][0] * rhs[0]) / det)
residual = (-solution[0], -solution[1], 1)
checks = [integrate_unit(poly_multiply(residual, basis_function)) for basis_function in functions]
norm_sq = integrate_unit(poly_multiply(residual, residual))
record("FA-E12 Gram matrix and RHS", (gram, rhs), ([[1, F(1, 2)], [F(1, 2), F(1, 3)]], [F(1, 3), F(1, 4)]))
record("FA-E12 projection, orthogonality and residual norm squared", (solution, checks, norm_sq), ((F(-1, 6), 1), [0, 0], F(1, 180)))
