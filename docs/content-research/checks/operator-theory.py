"""Recompute the finite operator and resolvent examples."""
from fractions import Fraction as F
from math import isclose, sqrt


def check(label, result, expected):
    assert result == expected, (label, result, expected)
    print(f'{label}  {result}')


def multiply(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col)) for col in zip(*b)) for row in a)


def subtract(a, b):
    return tuple(tuple(x - y for x, y in zip(row, other)) for row, other in zip(a, b))


def scale(a, factor):
    return tuple(tuple(x * factor for x in row) for row in a)


def inverse_2x2(m):
    (a, b), (c, d) = m
    det = a * d - b * c
    return scale(((d, -b), (-c, a)), F(1, det))


def diag(n):
    return 2 * n + 1


inverse_diag = [F(1, diag(n) - 2) for n in range(1, 8)]
check('OPT-example', (inverse_diag[:3], max(inverse_diag), tuple(u * v for u, v in zip((1, 3, 5, 0), inverse_diag)),
                      max(inverse_diag[3:])), ([1, F(1, 3), F(1, 5)], 1, (1, 1, 1, 0), F(1, 7)))
compact_diag = [F(1, n + 2) for n in range(1, 10)]
check('OPT-E01', (max(compact_diag), max(compact_diag[4:]), [q / q for q in compact_diag][:3]), (F(1, 3), F(1, 7), [1] * 3))
x = (1, 2, 0)
right = lambda v: (0, *v)
left = lambda v: (*v[1:], 0)
image = right(x)
distance_squared = sum((a - b) ** 2 for a, b in zip(right((1, 0)), right((0, 1))))
check('OPT-E02', (sum(y * y for y in image) == sum(z * z for z in x), left(image)[:-1], distance_squared), (True, x, 2))
n = 8
raw = (1,) * n + (0,)
shifted = right(raw)[:-1]
residual_squared = F(sum((a - b) ** 2 for a, b in zip(raw, shifted)), n)
check('OPT-E03', (residual_squared, sqrt(residual_squared), shifted[0]), (F(1, 4), 1 / 2, 0))
matrix = ((2, 1), (0, 2))
identity = ((1, 0), (0, 1))
r3 = inverse_2x2(subtract(matrix, scale(identity, 3)))
r4 = inverse_2x2(subtract(matrix, scale(identity, 4)))
check('OPT-E04', (r3, r4, subtract(r3, r4), scale(multiply(r3, r4), 3 - 4)),
      (((-1, -1), (0, -1)), ((F(-1, 2), F(-1, 4)), (0, F(-1, 2))),
       ((F(-1, 2), F(-3, 4)), (0, F(-1, 2))), ((F(-1, 2), F(-3, 4)), (0, F(-1, 2)))))
q = F(3, 5)
check('OPT-E05', (F(1, 5) / (1 - q), F(1, 5) * q ** 2 / (1 - q)), (F(1, 2), F(9, 50)))
u, x = (1, 2), (3, -1)
eigenvalue = sum(a * a for a in u)
overlap = sum(a * b for a, b in zip(u, x))
check('OPT-E06', (eigenvalue, tuple(F(overlap * a, eigenvalue) for a in u), tuple(overlap * a for a in u)),
      (5, (F(1, 5), F(2, 5)), (1, 2)))
indices = (2, 5)
check('OPT-E07', tuple(F(diag(n), n) for n in indices), (F(5, 2), F(11, 5)))
check('OPT-E08', tuple(F(diag(n), n * n) for n in indices), (F(5, 4), F(11, 25)))
denom_squared = min(diag(n) ** 2 + 1 for n in range(1, 10))
z = 1 / (diag(1) - 1j)
assert isclose(abs(z), 1 / sqrt(denom_squared))
check('OPT-E09', (denom_squared, (F(z.real).limit_denominator(), F(z.imag).limit_denominator())),
      (10, (F(3, 10), F(1, 10))))
epsilon = F(1, 12)
second_moment = (epsilon ** 3 / 3 - (-epsilon) ** 3 / 3) / (2 * epsilon)
check('OPT-E10', (F(1, 3) - epsilon, F(1, 3) + epsilon, second_moment), (F(1, 4), F(5, 12), F(1, 432)))
p = scale(((1, 1), (1, 1)), F(1, 2))
t = subtract(scale(identity, 5), scale(p, 3))
p_t = subtract(multiply(t, t), identity)
check('OPT-E11', (p_t, multiply(p_t, ((1,), (-1,)))),
      (((F(27, 2), F(-21, 2)), (F(-21, 2), F(27, 2))), ((24,), (-24,))))
r0 = [F(1, diag(n)) for n in range(1, 11)]
finite_zero_padded = [diag(n) if n <= 4 else 0 for n in range(1, 11)]
check('OPT-E12', (max(r0[4:]), diag(1), finite_zero_padded[4]), (F(1, 11), 3, 0))
