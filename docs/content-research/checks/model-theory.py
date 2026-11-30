"""Recompute the examples and finite checks that accompany the proofs."""
from fractions import Fraction as F
from itertools import combinations


def check(label, value, expected):
    assert value == expected, (label, value, expected)
    print(f'{label}  {value}')


def cut_lower(n):
    return 1 - F(1, 2) ** n


ns = [1, 2, 3]
witness = cut_lower(max(ns) + 1)
check('MT-example', (max(map(cut_lower, ns)), witness, all(cut_lower(n) < witness < 1 for n in ns)),
      (F(7, 8), F(15, 16), True))
ambient = list(range(8))
subgroup = ambient[::2]
check('MT-E01', ([x for x in ambient if 2 * x % 8 == 2], [x for x in subgroup if 2 * x % 8 == 2]),
      ([1, 5], []))
failures = [[x for x in range(n) if 2 * x % n != 0] for n in (2, 4)]
check('MT-E02', failures, [[], [1, 3]])
rationals = [F(k, 2) for k in range(-2, 7)]
outside = [r for r in rationals if not 0 < r < 2]
check('MT-E03', (F(1) in rationals, F(1) in outside, [r for r in outside if 0 < r < 2]), (True, False, []))
check('MT-E04', len(list(combinations(range(5), 2))), 10)
requirements = [4, 7]
orders = [list(range(n)) for n in range(1, 9) if all(n >= bound for bound in requirements)]
check('MT-E05', (len(orders[0]), max(orders[0])), (7, 6))
lowers = [0, 4, 9]
witness = max(lowers) + 1
check('MT-E06', (witness, all(x < witness for x in lowers)), (10, True))
orders = [(1, 3, 2), (3, 1, 2)]
check('MT-E07', ([a < b for a, b, _ in orders], 1 < F(3, 2) < 3 and F(3, 2) != 2),
      ([True, False], True))
check('MT-E08', [b < c < a for a, b, c in [(5, 1, 3), (3, 1, 3), (5, 3, 3)]], [True, False, False])
left, right = (0, 0, 1), (5, 5, 7)
partial_map = dict(zip(left, right))
image = set(partial_map.values())
check('MT-E09', (partial_map, 2 not in partial_map, 9 not in image,
                  all((left[i] == left[j]) == (right[i] == right[j]) for i, j in combinations(range(3), 2))),
      ({0: 5, 1: 7}, True, True, True))
parameters, reps = [-2, 0, 3], [-3, -2, -1, 0, 1, 3, 4]
types = {tuple((x > a) - (x < a) for a in parameters) for x in reps}
check('MT-E10', (len(types), len(parameters), len(types) - len(parameters)), (7, 3, 4))
patterns = {tuple(x == a for a in 'abc') for x in 'abcd'}
check('MT-E11', (len(patterns), (False, False, False) in patterns), (4, True))
separator_squared = F(3, 2) ** 2
check('MT-E12', (separator_squared, 2 < separator_squared < 3), (F(9, 4), True))
