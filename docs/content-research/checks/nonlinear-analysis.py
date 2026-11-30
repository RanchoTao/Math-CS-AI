"""Exact finite evaluations supporting the nonlinear analysis proofs."""
from fractions import Fraction as F
from math import isclose


def check(label, result, expected):
    assert result == expected, (label, result, expected)
    print(f'{label}  {result}')


def integrate_square(coefficients, scale):
    product = [F(0)] * (2 * len(coefficients) - 1)
    for i, a in enumerate(coefficients):
        for j, b in enumerate(coefficients):
            product[i + j] += a * b
    return [F(1)] + [scale * term / (i + 1) for i, term in enumerate(product)]


q = F(3, 5)
u0 = [F(1)]
u1 = integrate_square(u0, F(1, 5))
u2 = integrate_square(u1, F(1, 5))
first_error = q ** 2 * (sum(u1) - sum(u0)) / (1 - q)
u_exact_at_one = 1 / (1 - F(1, 5))
check('NLA-example', (u1, u2, sum(u2), first_error, u_exact_at_one - sum(u2)),
      ([1, F(1, 5)], [1, F(1, 5), F(1, 25), F(1, 375)], F(466, 375), F(9, 50), F(11, 1500)))


def quadratic_map(x):
    return (x ** 2 + 2) / F(8)


x1 = quadratic_map(0)
x2 = quadratic_map(x1)
q1 = F(1, 4)
check('NLA-E01', (x1, quadratic_map(1), x2, q1 ** 2 * x1 / (1 - q1)), (F(1, 4), F(3, 8), F(33, 128), F(1, 48)))
last = sum(u2) - sum(u1)
posterior = q * last / (1 - q)
check('NLA-E02', (last, posterior, posterior < first_error), (F(16, 375), F(8, 125), True))
x = F(5, 8)
for _ in range(3):
    x /= 2
check('NLA-E03', x, F(5, 64))
x, y = 1, F(3, 4)
fixed = [z for z in (F(0), F(1, 2), F(1)) if z ** 2 == z]
check('NLA-E04', (fixed, (x ** 2 - y ** 2) / (x - y)), ([0, 1], F(7, 4)))
v0, v1 = [F(3, 5), F(4, 5), 0, 0], [0, 0, F(3, 5), F(4, 5)]
check('NLA-E05', (sum(a ** 2 for a in v0), sum((a - b) ** 2 for a, b in zip(v0, v1))), (1, 2))
u, h = F(2), F(1, 10)
linear = 3 * u ** 2 * h
check('NLA-E06', ((u + h) ** 3 - u ** 3 - linear, 3 * u * h ** 2 + h ** 3), (F(61, 1000), F(61, 1000)))
x = F(1)
residual, d_x, d_t = x ** 3 + x - 2, 3 * x ** 2 + 1, -1
cube_root_quotients = [F(root, root ** 3) for root in (F(1, 2), F(1, 4))]
check('NLA-E07', (residual, d_x, -d_t / d_x, cube_root_quotients), (0, 4, F(1, 4), [4, 16]))
a = lambda x: x ** 3 + x
check('NLA-E08', (a(2), a(1), F(2 - 1, a(2) - a(1))), (10, 2, F(1, 8)))
ratio = lambda x: (x ** 3 * x) / x ** 2
check('NLA-E09', [ratio(x) for x in [F(1, 2), F(1, 4), F(1, 8)]], [F(1, 4), F(1, 16), F(1, 64)])
solutions = [max(0, F(b, 2)) for b in (-3, 4)]
check('NLA-E10', (solutions, [all((2 * u - b) * (v - u) >= 0 for v in range(6)) for u, b in zip(solutions, [-3, 4])]),
      ([0, 2], [True, True]))
j = lambda vector: sum(c ** 2 for c in vector) - 2 * vector[0] + 3
check('NLA-E11', (j((1, 0)), j((0, 1))), (2, 4))
energy = lambda x, y: (x * x - 1) ** 2 + y * y
grad = lambda x, y: (4 * x * (x * x - 1), 2 * y)
grid = [F(i, 8) for i in range(-8, 9)]
check('NLA-E12', (energy(-1, 0), energy(1, 0), max(energy(x, 0) for x in grid), grad(0, 0),
                   energy(F(1, 8), 0) < 1 < energy(0, F(1, 8))), (0, 0, 1, (0, 0), True))
