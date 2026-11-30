"""Exact graph and point transformations for the geometric deep learning page."""
from fractions import Fraction as F
from itertools import combinations, product
from math import exp, isclose, log, pi, sqrt


def record(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def path(n):
    return [[int(abs(i - j) == 1) for j in range(n)] for i in range(n)]


def row_apply(rows, x):
    return tuple(sum(a * b for a, b in zip(row, x)) for row in rows)


def reorder(rows, features, order):
    return [[rows[i][j] for j in order] for i in order], tuple(features[i] for i in order)


def layer(rows, features):
    return tuple(2 * node + incoming for node, incoming in zip(features, row_apply(rows, features)))


def mean_neighbors(rows, features):
    return tuple(F(sum(a * b for a, b in zip(row, features)), sum(row)) if any(row) else F(0)
                 for row in rows)


def average(values):
    return F(sum(values), len(values))


def add(p, q):
    return tuple(a + b for a, b in zip(p, q))


def subtract(p, q):
    return tuple(a - b for a, b in zip(p, q))


def squared_norm(p):
    return sum(x**2 for x in p)


def rotate(p, quarter_turns):
    x, y = p
    for _ in range(quarter_turns % 4):
        x, y = -y, x
    return x, y


def transform(points, turns, t):
    return [add(rotate(point, turns), t) for point in points]


def weighted_mean(values, weights):
    return F(sum(x * w for x, w in zip(values, weights)), sum(weights))


rows, features = path(3), (1, 4, -2)
first = layer(rows, features)
rev_rows, rev_features = reorder(rows, features, (2, 1, 0))
second = layer(rev_rows, rev_features)
record("example original, relabelled, readouts", (first, second, sum(first), sum(second)), ((6, 7, 0), (0, 7, 6), 13, 13))

x = (3, 1)
operator = lambda v: (sum(v), v[0] - v[1])
record("GD-E01 input swap and sign representation", (operator(x), operator(x[::-1])), ((4, 2), (4, -2)))
new_rows, new_features = reorder(rows, features, (1, 0, 2))
record("GD-E02 matrix, features and output after relabelling", (new_rows, new_features, layer(new_rows, new_features)), ([[0, 1, 1], [1, 0, 0], [1, 0, 0]], (4, 1, -2), (7, 6, 0)))

rows, features = path(4), (1, 3, -1, 2)
before = mean_neighbors(rows, features)
changed, moved = reorder(rows, features, (2, 1, 0, 3))
after = mean_neighbors(changed, moved)
record("GD-E03 node and graph means before/after relabelling", (before, after, average(before), average(after)), ((3, 0, F(5, 2), -1), (F(5, 2), 0, 3, -1), F(9, 8), F(9, 8)))
neighbors = [(2,), (2, 2, 2)]
record("GD-E04 multiset sums, means and counts", [(sum(xs), average(xs), len(xs)) for xs in neighbors], [(2, 2, 1), (6, 2, 3)])

p, q = (1, 2), (4, -2)
p1, q1 = transform([p, q], 1, (3, -1))
record("GD-E05 transformed points and squared distances", (p1, q1, squared_norm(subtract(q, p)), squared_norm(subtract(q1, p1))), ((1, 0), (5, 3), 25, 25))
points = [(0, 0), (2, 0)]
pairs = [points, transform(points, 1, (4, -3))]
out = []
for source, target in pairs:
    direction = subtract(target, source)
    out.append(tuple(F(component, 1 + squared_norm(direction)) for component in direction))
record("GD-E06 relative outputs and rotation", (out, rotate(out[0], 1)), ([(F(2, 5), 0), (0, F(2, 5))], (0, F(2, 5))))
record("GD-E07 ordinary and squared means", [(average(xs), average(tuple(x*x for x in xs))) for xs in [(1, 3), (2, 2)]], [(2, 5), (2, 4)])

space = sqrt(squared_norm(subtract((1, 0), (0, 1))))
surface = min(abs(pi / 2 + 2 * k * pi) for k in range(-2, 3))
assert isclose(space, sqrt(2)) and isclose(surface, pi / 2)
print("GD-E08 extrinsic chord and intrinsic arc:", space, surface)

laplace = [[1, -1], [-1, 1]]
steady, mode = (2, 2), (2, -2)
record("GD-E09 Laplacian of the two components", (row_apply(laplace, steady), row_apply(laplace, mode)), ((0, 0), (4, -4)))
t = log(2) / 2
coefficient = exp(-2 * t)
state = add(steady, tuple(coefficient * value for value in mode))
record("GD-E09 attenuation, diffused values and conserved mean", (coefficient, state, sum(state) / len(state)), (0.5, (3, 1), 2))
original = ([1, 3], [2, 1])
split = ([1, 1, 3], [1, 1, 1])
record("GD-E10 weighted and unweighted means", [(weighted_mean(values, weights), average(values)) for values, weights in (original, split)], [(F(5, 3), 2), (F(5, 3), F(5, 3))])

relu = lambda x: tuple(max(value, 0) for value in x)
x = (1, -2)
first, second = relu(rotate(x, 1)), rotate(relu(x), 1)
record("GD-E11 two orders and residual", (first, second, subtract(first, second)), ((2, 1), (0, 1), (2, 0)))


def shape_statistics(points):
    return (sum(squared_norm(subtract(p, q)) for p, q in combinations(points, 2)),
            sum(squared_norm(p) for p in points))


points = [(0, 0), (1, 0), (0, 2)]
reference = shape_statistics(points)
all_values = []
for quarter_turns, shift, reverse in product(range(4), [(0, 0), (1, 0)], [False, True]):
    moved = transform(points, quarter_turns, shift)
    all_values.append(shape_statistics(moved[::-1] if reverse else moved))
residuals = [max(abs(value[i] - reference[i]) for value in all_values) for i in range(2)]
record("GD-E12 reference, number of transforms and maximum residuals", (reference, len(all_values), residuals), ((10, 5), 16, [0, 7]))
record("GD-E12 largest anchored moment", max(x[1] for x in all_values), 12)
