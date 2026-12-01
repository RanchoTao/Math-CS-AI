"""Exact world enumeration and finite checks for the neuro-symbolic tasks."""
from fractions import Fraction as F
from itertools import product
from math import exp, isclose, log, prod


def check(label, result, expected):
    assert result == expected, (label, result, expected)
    print(f'{label}  {result}')


def worlds(probs):
    return {
        bits: prod(p if bit else 1 - p for bit, p in zip(bits, probs))
        for bits in product([False, True], repeat=len(probs))
    }


a, b, c = F(3, 5), F(1, 2), F(1, 4)
probability = worlds([a, b, c])
rule_ab = sum(weight for (x, y, _), weight in probability.items() if x and y)
rule_ac = sum(weight for (x, _, z), weight in probability.items() if x and z)
query = sum(weight for (x, y, z), weight in probability.items() if x and (y or z))
derivative = b + c - b * c
check('NS-example', (rule_ab, rule_ac, probability[True, True, True], query, derivative),
      (F(3, 10), F(3, 20), F(3, 40), F(3, 8), F(5, 8)))
edges = {('a', 'b'), ('b', 'c'), ('d', 'c')}
closure = set(edges)
while True:
    new = {(x, z) for x, y in closure for w, z in edges if y == w}
    if new <= closure:
        break
    closure |= new
check('NS-E01', (sorted(closure - edges), len(closure), ('c', 'a') in closure), ([('a', 'c')], 4, False))
pairing = [p * q for p, q in zip([F(3, 4), F(1, 4)], [F(1, 3), F(2, 3)])]
check('NS-E02', (pairing, sum(pairing)), ([F(1, 4), F(1, 6)], F(5, 12)))
mass = worlds([F(2, 5), F(1, 2)])
check('NS-E03', (list(mass.values()), sum(p for bits, p in mass.items() if any(bits))),
      ([F(3, 10), F(3, 10), F(1, 5), F(1, 5)], F(7, 10)))
dl_da = -derivative / query
dl_dz = dl_da * a * (1 - a)


def loss_at(logit):
    prob_a = 1 / (1 + exp(-logit))
    return -log(prob_a * derivative)


z, eps = log(F(3, 2)), 1e-5
finite = (loss_at(z + eps) - loss_at(z - eps)) / (2 * eps)
assert isclose(finite, float(dl_dz), rel_tol=1e-8)
check('NS-E04', (dl_da, dl_dz, round(finite, 8)), (F(-5, 3), F(-2, 5), -0.4))


def implication(p, q):
    return 1 - p + p * q


p, q = F(8, 10), F(1, 4)
score = implication(p, q)
check('NS-E05', (p * q, score, 1 - score, 1 - q, -p), (F(1, 5), F(2, 5), F(3, 5), F(3, 4), F(-4, 5)))
pair = [F(1, 5), F(3, 5)]
scores = [[implication(p, q) for p, q in zip(inputs, pair)] for inputs in [(0, 1), (0, 0)]]
check('NS-E06', (scores, [sum(xs) / len(xs) for xs in scores]), ([[1, F(3, 5)], [1, 1]], [F(4, 5), 1]))
scene = [('red', 'square'), ('red', 'round'), ('blue', 'round'), ('red', 'round')]
red = [(i, shape) for i, (color, shape) in enumerate(scene, 1) if color == 'red']
round_objects = [i for i, shape in red if shape == 'round']
arities = dict(count=('set', 'nat'), filterRed=('set', 'set'))
check('NS-E07', ([i for i, _ in red], round_objects, len(round_objects), arities['count'][1] == arities['filterRed'][0]),
      ([1, 2, 4], [2, 4], 2, False))
candidates = {'x+1': lambda x: x + 1, '2x': lambda x: x * 2, 'x²': lambda x: x ** 2}
one = [name for name, func in candidates.items() if func(1) == 2]
two = [name for name in one if candidates[name](3) == 4]
check('NS-E08', ([f(1) for f in candidates.values()], one, [candidates[name](3) for name in one], two),
      ([2, 2, 1], ['x+1', '2x'], [4, 6], ['x+1']))
sizes = [len(list(product(range(3), repeat=length))) for length in range(1, 5)]
check('NS-E09', (sizes, sum(sizes)), ([3, 9, 27, 81], 120))
combinations = set(product(['red', 'blue', 'green'], ['round', 'square']))
train = combinations - {('red', 'square'), ('green', 'round')}
check('NS-E10', (len(combinations), len(train), len({a for a, _ in train}), len({b for _, b in train})), (6, 4, 3, 2))
rates = [F(n, 50) for n in [30, 42, 38, 49]]
check('NS-E11', (rates, rates[1] - rates[0], rates[2] - rates[0], 50 - 49),
      ([F(3, 5), F(21, 25), F(19, 25), F(49, 50)], F(6, 25), F(4, 25), 1))
total, parsed, verified = 10, 8, 5
check('NS-E12', (F(parsed, total), F(verified, total), F(verified, parsed)), (F(4, 5), F(1, 2), F(5, 8)))
