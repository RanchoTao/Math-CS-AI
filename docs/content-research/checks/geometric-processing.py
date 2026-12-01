"""Recompute geometric-processing exercises using exact small mesh systems."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import isqrt


def record(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def subtract(a, b):
    return tuple(x - y for x, y in zip(a, b))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross2(a, b):
    return a[0] * b[1] - a[1] * b[0]


def cross3(a, b):
    return tuple(a[(i + 1) % 3] * b[(i + 2) % 3] - a[(i + 2) % 3] * b[(i + 1) % 3]
                 for i in range(3))


def area_normal(a, b, c):
    normal = cross3(subtract(b, a), subtract(c, a))
    norm_squared = dot(normal, normal)
    if norm_squared == 0:
        return F(0), normal, None
    root = isqrt(norm_squared)
    assert root * root == norm_squared
    return F(root, 2), normal, tuple(F(q, root) for q in normal)


def cotangent(a, b, opposite):
    first, second = subtract(a, opposite), subtract(b, opposite)
    return F(dot(first, second), abs(cross2(first, second)))


def planar_mesh_properties(points, faces):
    mass = [F(0)] * len(points)
    weights = defaultdict(F)
    for face in faces:
        a, b, c = (points[i] for i in face)
        area = F(abs(cross2(subtract(b, a), subtract(c, a))), 2)
        for i in face:
            mass[i] += area / 3
        for k in face:
            i, j = sorted(v for v in face if v != k)
            weights[i, j] += cotangent(points[i], points[j], points[k]) / 2
    return mass, dict(weights)


def stiffness(n, weights):
    matrix = [[F(0)] * n for _ in range(n)]
    for (i, j), w in weights.items():
        matrix[i][i] += w
        matrix[j][j] += w
        matrix[i][j] -= w
        matrix[j][i] -= w
    return matrix


def act(matrix, vector):
    return tuple(dot(row, vector) for row in matrix)


def solve_two(matrix, rhs):
    (a, b), (c, d) = matrix
    determinant = a * d - b * c
    return determinant, ((d * rhs[0] - b * rhs[1]) / determinant, (a * rhs[1] - c * rhs[0]) / determinant)


def quadratic_energy(matrix, vector):
    return dot(vector, act(matrix, vector)) / 2


corners = [(0, 0), (2, 0), (2, 2), (0, 2), (1, 1)]
fan = [(i, (i + 1) % 4, 4) for i in range(4)]
mass, weights = planar_mesh_properties(corners, fan)
stiff = stiffness(len(corners), weights)
boundary = [0, 2, 6, 4]
z = -dot(stiff[-1][:-1], boundary) / stiff[-1][-1]
record("example fan internal/boundary weights and central mass", ([weights[i, 4] for i in range(4)], [weights[i, j] for i, j in weights if j != 4], mass[-1]), ([1] * 4, [0] * 4, F(4, 3)))
example_values = boundary + [z]
record("example centre, central residual and energy", (z, act(stiff, example_values)[-1], quadratic_energy(stiff, example_values)), (3, 0, 10))

a, b, c = (0, 0, 0), (3, 0, 0), (0, 4, 0)
record("GP-E01 areas, signed cross products and normals", (area_normal(a, b, c), area_normal(a, c, b)), ((6, (0, 0, 12), (0, 0, 1)), (6, (0, 0, -12), (0, 0, -1))))
faces = [(0, 1, 2), (0, 2, 3)]
counts = Counter(e for face in faces for e in combinations(sorted(face), 2))
record("GP-E02 boundary, interior, edges and Euler characteristic", (sorted(e for e, n in counts.items() if n == 1), sorted(e for e, n in counts.items() if n == 2), len(counts), 4 - len(counts) + len(faces)), ([(0, 1), (0, 3), (1, 2), (2, 3)], [(0, 2)], 5, 1))

a, b, c = (0, 0), (2, 0), (1, 1)
for d, expected in [((1, -2), (F(3, 4), F(3, 8))), ((1, F(-1, 2)), (F(-3, 4), F(-3, 8)))]:
    cot_c, cot_d = cotangent(a, b, c), cotangent(a, b, d)
    record(f"GP-E03 far point {d}: two cotangents and edge weight", (cot_c, cot_d, (cot_c + cot_d) / 2), (0, *expected))

chain = stiffness(3, {(0, 1): 1, (1, 2): 2})
f = (1, 4, 2)
record("GP-E04 stiffness, action and constant output", (chain, act(chain, f), act(chain, (1, 1, 1))), ([[1, -1, 0], [-1, 3, -2], [0, -2, 2]], (-3, 7, -4), (0, 0, 0)))
mass, _ = planar_mesh_properties([(0, 0), (3, 0), (3, 2), (0, 2)], faces)
record("GP-E05 lumped masses and total", (mass, sum(mass)), ([2, 1, 2, 1], 6))
explicit = tuple(x - F(1, 4) * d for x, d in zip(f, act(chain, f)))
record("GP-E06 explicit output and old/new total", (explicit, sum(f), sum(explicit)), ((F(7, 4), F(9, 4), 3), 7, 7))

mass = [1, 2]
laplace = stiffness(2, {(0, 1): 1})
system = [[F(1, 2) * laplace[i][j] + (mass[i] if i == j else 0) for j in range(2)] for i in range(2)]
old = (4, 1)
rhs = tuple(w * u for w, u in zip(mass, old))
det, result = solve_two(system, rhs)
record("GP-E07 implicit matrix, RHS, determinant, solution and kept mass", (system, rhs, det, result, dot(mass, result)), ([[F(3, 2), F(-1, 2)], [F(-1, 2), F(5, 2)]], (4, 2), F(7, 2), (F(22, 7), F(10, 7)), 6))
system = stiffness(4, {(0, 1): 1, (1, 2): 2, (2, 3): 1})
inside = [row[1:3] for row in system[1:3]]
rhs = tuple(-row[-1] * 6 for row in system[1:3])
_, values = solve_two(inside, rhs)
record("GP-E08 internal solution and residual", (values, act(system, (0, *values, 6))[1:3]), ((F(12, 5), F(18, 5)), (0, 0)))

signed_areas = [F(cross2((1, 0), (0, y)), 2) for y in (1, -1)]
record("GP-E09 signed areas", signed_areas, [F(1, 2), F(-1, 2)])
planes = [(0, 0, 1, 0), (1, 0, 0, -1)]
cost = lambda x: sum(dot(plane, (*x, 1))**2 for plane in planes)
record("GP-E10 two proposals and several points on the minimizing line", ([cost(x) for x in ((2, 5, 1), (1, 5, 0))], [cost((1, y, 0)) for y in (-1, 0, 11)]), ([2, 0], [0, 0, 0]))

a, b = (0, 0, 0), (2, 0, 0)
cases = [(0, 1, 0), (0, F(-1, 2), 0), (0, 0, 0)]
areas, normal_vectors = [], []
for c in cases:
    vector = cross3(subtract(b, a), subtract(c, a))
    areas.append(F(abs(vector[-1]), 2))
    normal_vectors.append(vector)
record("GP-E11 pre/post areas and normal directions", (areas, normal_vectors), ([1, F(1, 2), 0], [(0, 0, 2), (0, 0, -1), (0, 0, 0)]))

signal = boundary + [7]
derivative = act(stiff, signal)[-1]
choices = [7 - step * derivative for step in (F(1, 5), F(1))]
energies = [quadratic_energy(stiff, boundary + [x]) for x in (7, 3, *choices)]
record("GP-E12 residual, next values and energies", (derivative, choices, energies), (16, [F(19, 5), -9], [42, 10, F(282, 25), 298]))
