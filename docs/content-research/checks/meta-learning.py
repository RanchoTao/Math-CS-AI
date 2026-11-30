"""Exact arithmetic checks for the scalar tasks; standard library only."""
from fractions import Fraction as F
from math import exp


def check(label, value, expected):
    assert value == expected, (label, value, expected)
    print(f'{label}  {value}')


def update(theta, alpha=F(1, 4), target=1, curvature=2):
    return theta - alpha * curvature * (theta - target)


def outer_loss(theta, alpha=F(1, 4)):
    return (update(theta, alpha) - 4) ** 2 / F(2)


theta, beta = F(2), F(1, 5)
adapted = update(theta)
query_gradient = adapted - 4
gradient = (1 - F(1, 4) * 2) * query_gradient
check('META-example', (adapted, outer_loss(theta), gradient, theta - beta * gradient, query_gradient),
      (F(3, 2), F(25, 8), F(-5, 4), F(9, 4), F(-5, 2)))
ways, shots, queries = 3, 2, 4
check('META-E01', (ways * shots, ways * queries, ways * (shots + queries)), (6, 12, 18))
path = [F(3)]
for _ in range(2):
    path.append(update(path[-1]))
check('META-E02', (path, [(x - 1) ** 2 for x in path]), ([3, 2, F(3, 2)], [4, 1, F(1, 4)]))
eps = F(1, 1000)
finite = (outer_loss(theta + eps) - outer_loss(theta - eps)) / (2 * eps)
check('META-E03', (finite, query_gradient, abs(finite - query_gradient)), (F(-5, 4), F(-5, 2), F(5, 4)))
alpha = F(1, 2)
check('META-E04', ([outer_loss(F(t), alpha) for t in (-3, 0, 7)], (1 - 2 * alpha) * (update(theta, alpha) - 4),
                   update(theta, alpha) - 4), ([F(9, 2)] * 3, 0, -3))
displacements = [p - theta for p in [1, 4, 6]]
average_step = sum(displacements) / len(displacements)
check('META-E05', (average_step, theta + F(3, 10) * average_step), (F(5, 3), F(5, 2)))
hessians = [(2, 1), (1, 3)]
jacobians = [tuple(1 - F(1, 4) * v for v in h) for h in hessians]
factors = tuple(a * b for a, b in zip(*jacobians))
g = (2, -4)
check('META-E06', (factors, tuple(p * v for p, v in zip(factors, g)), g),
      ((F(3, 8), F(3, 16)), (F(3, 4), F(-3, 4)), (2, -4)))
points = {'A': [(0, 0), (2, 0)], 'B': [(2, 2), (2, 4)]}
centers = {name: tuple(F(sum(v), len(xs)) for v in zip(*xs)) for name, xs in points.items()}
query = (2, 1)
distances = {name: sum((a - b) ** 2 for a, b in zip(query, center)) for name, center in centers.items()}
check('META-E07', (centers, distances, min(distances, key=distances.get)), ({'A': (1, 0), 'B': (2, 3)}, {'A': 2, 'B': 4}, 'A'))
prototypes = (1, 3)
linear = [(2 * c, -(c ** 2)) for c in prototypes]
boundary = F(linear[0][1] - linear[1][1], linear[1][0] - linear[0][0])
scores = [3 * w + b for w, b in linear]
check('META-E08', (linear, boundary, scores, round(exp(scores[1]) / sum(map(exp, scores)), 4)),
      ([(2, -1), (6, -9)], 2, [5, 9], 0.9820))
origin = dict(a='x', b='x', c='y', d='y', e='z', f='z')
original = [{'a', 'c'}, {'d'}, {'b', 'e', 'f'}]
groups = [{origin[id_] for id_ in split} for split in original]
repaired = [{id_ for id_, source in origin.items() if source == name} for name in 'xyz']
check('META-E09', (groups[0] & groups[1], groups[0] & groups[2], repaired),
      ({'y'}, {'x'}, [{'a', 'b'}, {'c', 'd'}, {'e', 'f'}]))
delta = [F(a) - F(b) for a, b in zip(['.8', '.5', '.7'], ['.6', '.6', '.7'])]
check('META-E10', (delta, sum(delta) / len(delta), sum(d > 0 for d in delta), sum(d < 0 for d in delta), delta.count(0)),
      ([F(1, 5), F(-1, 10), 0], F(1, 30), 1, 1, 1))
curvatures, targets = [1, 3], [0, 4]


def weighted_minimum(weights):
    return F(sum(w * t for w, t in zip(weights, targets))) / sum(weights)


pooled = weighted_minimum(curvatures)
meta = weighted_minimum([(1 - F(1, 4) * a) ** 2 for a in curvatures])


def meta_loss(z):
    return sum((update(z, target=t, curvature=a) - t) ** 2 / 2 for t, a in zip(targets, curvatures)) / len(targets)


check('META-E11', (pooled, meta, meta_loss(meta), meta_loss(pooled)), (3, F(2, 5), F(9, 40), F(41, 32)))
totals, ours, baseline = [20, 10], [16, 6], [14, 7]
check('META-E12', ([F(a - b, n) for a, b, n in zip(ours, baseline, totals)], F(sum(ours) - sum(baseline), sum(totals))),
      ([F(1, 10), F(-1, 10)], F(1, 30)))
