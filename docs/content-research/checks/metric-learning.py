"""Verify Metric Learning examples using only invented coordinates and exact arithmetic."""

from fractions import Fraction as Q
from statistics import mean


def print_answer(label, result):
    print(f"{label}: {result}")


def squared(x, y):
    return sum((a - b) ** 2 for a, b in zip(x, y, strict=True))


def weighted_squared(x, y, weights):
    return sum(w * (a - b) ** 2 for a, b, w in zip(x, y, weights, strict=True))


def subtraction(x, y):
    return tuple(a - b for a, b in zip(x, y, strict=True))


def scale(x, factor):
    return tuple(factor * a for a in x)


def triplet_violation(a, p, n, margin):
    return squared(a, p) - squared(a, n) + margin


def triplet_loss(a, p, n, margin):
    return max(0, triplet_violation(a, p, n, margin))


def weighted_update(a, p, n, weights, margin, eta):
    coeffs = tuple(pos ** 2 - neg ** 2 for pos, neg in zip(subtraction(a, p), subtraction(a, n), strict=True))
    violation = sum(w * coefficient for w, coefficient in zip(weights, coeffs, strict=True)) + margin
    gradient = coeffs if violation > 0 else (0,) * len(weights)
    updated = tuple(max(0, w - eta * g) for w, g in zip(weights, gradient, strict=True))
    return updated, gradient


def choose_triplets(points, labels, anchors, margin):
    triplets = []
    for anchor in anchors:
        distances = {name: squared(points[anchor], val) for name, val in points.items() if name != anchor}
        positives = [name for name in distances if labels[name] == labels[anchor]]
        if not positives:
            continue
        positive = min(positives, key=lambda name: (distances[name], name))
        positive_distance = distances[positive]
        negatives = [name for name in distances if labels[name] != labels[anchor]
                     and positive_distance < distances[name] < positive_distance + margin]
        if not negatives:
            continue
        negative = min(negatives, key=lambda name: (distances[name], name))
        triplets.append((anchor, positive, negative, positive_distance - distances[negative] + margin))
    return triplets


def retrieval_scores(ranking, relevant, cutoff):
    r = len(relevant)
    hit_count = len(set(ranking[:cutoff]) & relevant)
    ap_values = [
        Q(len(set(ranking[:i]) & relevant), i)
        for i, result in enumerate(ranking[:r], 1)
        if result in relevant
    ]
    return Q(hit_count > 0), Q(hit_count, r), sum(ap_values, Q(0)) / r


a, p, n, margin = (1, 0), (1, 2), (2, 1), 1
initial = triplet_violation(a, p, n, margin)
gradient = scale(subtraction(n, p), 2)
separation = squared(n, p)
threshold = Q(initial, 4 * separation)
assert (squared(a, p), squared(a, n), initial, gradient, separation, threshold) == (4, 2, 3, (2, -2), 2, Q(3, 8))
worked = []
for eta in (Q(1, 4), Q(3, 8), Q(1, 2)):
    moved = subtraction(a, scale(gradient, eta))
    pos, neg = squared(moved, p), squared(moved, n)
    violation = triplet_violation(moved, p, n, margin)
    assert violation == initial - 4 * eta * separation
    worked.append((moved, pos, neg, violation, max(0, violation)))
assert worked == [
    ((Q(1, 2), Q(1, 2)), Q(5, 2), Q(5, 2), 1, 1),
    ((Q(1, 4), Q(3, 4)), Q(17, 8), Q(25, 8), 0, 0),
    ((0, 1), 2, 4, -1, 0),
]
assert triplet_violation(a, p, p, margin) == margin
print_answer("worked anchor gradient, step threshold, and updates", (gradient, threshold, worked))

q, p, n = (0, 0), (1, 0), (0, 3)
coeffs = (2, Q(1, 2))
weights = tuple(coeff ** 2 for coeff in coeffs)
raw = squared(q, p), squared(q, n)
learned = weighted_squared(q, p, weights), weighted_squared(q, n, weights)
assert weights == (4, Q(1, 4)) and raw == (1, 9) and learned == (4, Q(9, 4))
print_answer("ML-E01 weights and initial / transformed squared distances", (weights, raw, learned))

def projected_distance(x, y):
    return abs(sum(x) - sum(y))


assert projected_distance((1, 0), (0, 1)) == 0
line = [(0, 0), (1, 0), (2, 0)]
edges = projected_distance(line[0], line[2]) ** 2, projected_distance(line[0], line[1]) ** 2, projected_distance(line[1], line[2]) ** 2
assert edges == (4, 1, 1) and edges[0] > sum(edges[1:])
print_answer("ML-E02 collision and squared-distance counterexample", (0, edges))

pair_loss = [d ** 2 if y else max(0, 2 - d) ** 2
             for y, d in [(1, Q(3, 2)), (0, Q(1, 2)), (0, Q(2))]]
assert pair_loss == [Q(9, 4), Q(9, 4), 0] and mean(pair_loss) == Q(3, 2)
print_answer("ML-E03 pair losses and mean", (pair_loss, mean(pair_loss)))

triplet = [(0, 0), (1, 2), (2, 0)]
a, p, n = triplet
loss_gradients = (scale(subtraction(n, p), 2), scale(subtraction(p, a), 2), scale(subtraction(a, n), 2))
assert (squared(a, p), squared(a, n), triplet_loss(a, p, n, 2)) == (5, 4, 3)
assert loss_gradients == ((2, -4), (2, 4), (-4, 0))
h = Q(1, 100)
for role, coords in enumerate(triplet):
    for axis in range(len(coords)):
        plus, minus = list(triplet), list(triplet)
        plus[role] = tuple(value + h if i == axis else value for i, value in enumerate(coords))
        minus[role] = tuple(value - h if i == axis else value for i, value in enumerate(coords))
        estimate = (triplet_loss(*plus, 2) - triplet_loss(*minus, 2)) / (2 * h)
        assert estimate == loss_gradients[role][axis]
assert tuple(map(sum, zip(*loss_gradients))) == (0, 0)
print_answer("ML-E04 anchor, positive, negative gradients; summed", (loss_gradients, (0, 0)))

a, p, n = (0, 0), (2, 0), (0, 1)
proposals = [(1, 1), (Q(1, 4), 2), (0, 1)]
violations = [weighted_squared(a, p, w) - weighted_squared(a, n, w) + 1 for w in proposals]
assert violations == [4, 0, 0]
assert weighted_squared((0, 0), (2, 0), proposals[-1]) == 0
print_answer("ML-E05 selected weight proposals and losses", list(zip(proposals, map(lambda x: max(x, 0), violations))))

a, p = (0, 0, 0), (1, 0, 0)
negatives = [(Q(1, 2), 0, 0), (1, 1, 0), (2, 0, 0), (1, 1, 1)]
d_pos = squared(a, p)
d_neg = [squared(a, n) for n in negatives]
kinds = ["hard" if d <= d_pos else "semi-hard" if d < d_pos + 2 else "satisfied" for d in d_neg]
values = [triplet_loss(a, p, n, 2) for n in negatives]
assert d_pos == 1 and d_neg == [Q(1, 4), 2, 4, 3]
assert kinds == ["hard", "semi-hard", "satisfied", "satisfied"] and values == [Q(11, 4), 1, 0, 0]
print_answer("ML-E06 paired distances, categories and losses", (d_pos, d_neg, kinds, values))

scales_squared = [Q(0), Q(1, 4), Q(1, 2), Q(1)]
results = [max(0, 1 - 2 * s2) for s2 in scales_squared]
assert results == [1, Q(1, 2), 0, 0]
unit = (1, 0)
assert squared(unit, unit) == 0 and squared(unit, scale(unit, -1)) == 4
zero = (0, 0)
assert triplet_loss(zero, zero, zero, 1) == 1 and scale(subtraction(zero, zero), 2) == zero
print_answer("ML-E07 sampled squared scales and losses, unit-vector extremes", (scales_squared, results, (0, 4)))

points = {"A0": (0, 0), "A1": (1, 0), "A2": (2, 0), "B0": (1, 1), "B1": (0, 1), "B2": (3, 0)}
labels = {name: name[0] for name in points}
choices = choose_triplets(points, labels, ["A0", "A1", "A2"], 2)
assert choices == [("A0", "A1", "B0", 1), ("A1", "A0", "B1", 1), ("A2", "A1", "B0", 1)]
assert all((squared(points[a], points[p]), squared(points[a], points[n])) == (1, 2) for a, p, n, _ in choices)
assert choose_triplets({"A0": (0,), "B0": (1,)}, labels, ["A0"], 2) == []
assert choose_triplets({"A0": (0,), "A1": (1,), "B0": (5,)}, labels, ["A0"], 2) == []
assert squared(points["A0"], points["B1"]) == 1
print_answer("ML-E08 selected triplets across anchors; missing-positive and missing-negative checks passed", choices)

result_lists = [(["n1", "p1", "p2"], {"p1", "p2", "p3"}), (["n2", "n3", "p4"], {"p4"})]
metrics = [retrieval_scores(ranking, relevant, 2) for ranking, relevant in result_lists]
macro = tuple(map(mean, zip(*metrics)))
assert metrics == [(1, Q(1, 3), Q(7, 18)), (0, 0, 0)]
assert macro == (Q(1, 2), Q(1, 6), Q(7, 36))
print_answer("ML-E09 per-query hit, recall, AP at R, followed by mean", (metrics, macro))

train, initial = [(0, 0), (3, 1), (0, 2)], (1, 1)
learned, gradient = weighted_update(*train, initial, 1, Q(1, 12))
assert gradient == (9, -3) and learned == (Q(1, 4), Q(5, 4))
a, p, n = train
old = weighted_squared(a, p, initial) - weighted_squared(a, n, initial) + 1
new = weighted_squared(a, p, learned) - weighted_squared(a, n, learned) + 1
assert (old, new, max(0, new)) == (7, -Q(1, 2), 0)
assert weighted_update(*train, learned, 1, Q(1, 12)) == (learned, (0, 0))
assert weighted_update(*train, initial, 1, Q(1))[0] == (0, 4)
print_answer("ML-E10 gradient, learned weights and losses", (gradient, learned, old, max(0, new)))

tests = [((10, 0), (12, 0), (10, 1)), ((-10, 0), (-9, 1), (-10, Q(1, 2)))]
distances = [[(weighted_squared(a, p, w), weighted_squared(a, n, w)) for a, p, n in tests]
             for w in (initial, learned)]
hits = [mean(Q(pos < neg) for pos, neg in dist) for dist in distances]
assert distances == [[(4, 1), (2, Q(1, 4))], [(1, Q(5, 4)), (Q(3, 2), Q(5, 16))]]
assert hits == [0, Q(1, 2)]
print_answer("ML-E11 holdout distances for both methods and hit at one", (distances, hits))

positive, negative = [Q(1, 4), Q(3, 4), Q(5, 4)], [Q(1, 2), Q(3, 2), 2]
rates = [(Q(sum(x <= threshold for x in negative), len(negative)),
          Q(sum(x > threshold for x in positive), len(positive)))
         for threshold in (Q(1, 3), 1)]
assert rates == [(0, Q(2, 3)), (Q(1, 3), Q(1, 3))]
print_answer("ML-E12 false acceptance and rejection for the two thresholds", rates)
