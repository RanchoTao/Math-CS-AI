"""Recompute the example and IT-E01–E12 using the standard library."""
import json
from fractions import Fraction as F
from math import isclose, isqrt, log
from statistics import median


def check(label, got, expected):
    assert got == expected, (label, got, expected)
    print(f'{label}  {got}')


def loss(probabilities, mask):
    return sum(-log(p) for p, active in zip(probabilities, mask) if active) / sum(mask)


def share(weights):
    return tuple(F(w) / sum(weights) for w in weights)


first, second = [F(1, 2), F(1, 4)], [F(1, 8)]
token_average = loss(first + second, [1, 1, 1])
example_average = (loss(first, [1, 1]) + loss(second, [1])) / 2
assert isclose(token_average, 2 * log(2))
assert isclose(example_average, F(9, 4) * log(2))
check('IT-example', (round(token_average, 4), round(example_average, 4)), (1.3863, 1.5596))

roles = ['system', 'user', 'user', 'start', 'answer', 'answer', 'EOS', 'pad']
mask = [int(x in {'answer', 'EOS'}) for x in roles]
check('IT-E01', (mask, [i - 1 for i, m in enumerate(mask) if m]), ([0, 0, 0, 0, 1, 1, 1, 0], [3, 4, 5]))
probabilities = [F(1, 2), F(1, 16), F(1, 8), F(1, 4)]
ratios = tuple(loss(probabilities, m) / log(2) for m in ([1, 0, 1, 0], [1] * 4))
check('IT-E02', tuple(round(x, 10) for x in ratios), (2.0, 2.5))
gradient = [p - int(i == 1) for i, p in enumerate(map(F, ['.7', '.2', '.1']))]
check('IT-E03', (gradient, sum(gradient)), ([F(7, 10), F(-4, 5), F(1, 10)], 0))
counts, lengths = [900, 100], [10, 30]
check('IT-E04', (share(counts), share([n * k for n, k in zip(counts, lengths)]), share([1, 1]), share(lengths)),
      ((F(9, 10), F(1, 10)), (F(3, 4), F(1, 4)), (F(1, 2), F(1, 2)), (F(1, 4), F(3, 4))))
check('IT-E05', tuple(200 * p for p in share(list(map(isqrt, counts)))), (150, 50))
prefix, target, budget = [0] * 10, [1] * 5, 12
forms = [(prefix + target)[:budget], prefix[:budget - len(target)] + target]
check('IT-E06', [(len(form), sum(form)) for form in forms], [(12, 2), (12, 5)])
group = dict(a='x', b='x', c='y', d='z', e='z')
train, test = {'a', 'c'}, {'b', 'd', 'e'}
seen = {group[x] for x in train}
leaked = {x for x in test if group[x] in seen}
check('IT-E07', (sorted(leaked), sorted(train | leaked), sorted(test - leaked)),
      (['b'], ['a', 'b', 'c'], ['d', 'e']))
hits, totals = [80, 3], [100, 10]
check('IT-E08', (F(sum(hits), sum(totals)), sum(F(h, n) for h, n in zip(hits, totals)) / len(hits)),
      (F(83, 110), F(11, 20)))
outputs = [json.loads(x) for x in ['{"answer":3}', '{"answer":"3"}', '{"answer":4}']]
formats = [set(o) == {'answer'} and type(o['answer']) is int for o in outputs]
contents = [int(o['answer']) == 3 for o in outputs]
check('IT-E09', (formats, contents, F(sum(f and c for f, c in zip(formats, contents)), len(outputs))),
      ([True, False, True], [True, True, False], F(1, 3)))
scores = sorted(map(F, ['.40', '.65', '.55', '.75', '.35']))
q1, q3 = median(scores[:2]), median(scores[3:])
check('IT-E10', (median(scores), q1, q3, q3 - q1), (F(11, 20), F(3, 8), F(7, 10), F(13, 40)))
before = list(map(F, ['.60', '.55', '.70']))
after = list(map(F, ['.64', '.52', '.72']))
deltas = [a - b for a, b in zip(after, before)]
check('IT-E11', (deltas, sum(deltas) / len(deltas), sum(d > 0 for d in deltas)),
      ([F(4, 100), F(-3, 100), F(2, 100)], F(1, 100), 2))
total, content, structure, both = 40, 30, 28, 24
content_only, structure_only = content - both, structure - both
check('IT-E12', (both, content_only, structure_only, total - both - content_only - structure_only, F(both, total)),
      (24, 6, 4, 6, F(3, 5)))
