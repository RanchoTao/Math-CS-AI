"""Finite checks for the original set-theory exercises and main example."""
from itertools import combinations


def powerset(s):
    return frozenset(frozenset(t) for n in range(len(s) + 1) for t in combinations(s, n))


def ordinal(n):
    value = frozenset()
    for _ in range(n):
        value |= frozenset({value})
    return value


def rank(x):
    return max((rank(y) + 1 for y in x), default=0)


def diagonal(g):
    d = frozenset(key for key, image in g.items() if key not in image)
    assert d not in g.values()
    assert all((key in d) != (key in image) for key, image in g.items())
    return ''.join(sorted(d)), len(set(g.values())), len(powerset(g))


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label} {actual}')


def main():
    g = {'u': frozenset('v'), 'v': frozenset('uv'), 'w': frozenset('uvw')}
    check('主例 对角、像、幂集', diagonal(g), ('u', 3, 8))
    a, b = set('uvw'), set('uvx')
    check('ST-E01 有界分离 唯一子集', [s for s in powerset(a) if all((z in s) == (z not in b) for z in a)],
          [frozenset('w')])
    first = [ordinal(1), ordinal(3)]
    union = frozenset().union(*(x | frozenset({x}) for x in first))
    check('ST-E02 替换、并后的成员', sorted(map(len, union)), [0, 1, 2, 3])
    singleton = frozenset({ordinal(1)})
    three = ordinal(3)
    check('ST-E03 成员、是子集、是元素', (sorted(map(len, three)), singleton <= three, singleton in three),
          ([0, 1, 2], True, False))
    chain = [set()]
    for n in range(10):
        chain.append(chain[-1] | {2*n + 1})
    check('ST-E04 X4 和有限并', (sorted(chain[4]), len(set.union(*chain))), ([1, 3, 5, 7], 10))
    g = dict(zip('uvwz', map(frozenset, ('', 'uz', 'wz', 'uv'))))
    check('ST-E05 对角、像、幂集', diagonal(g), ('uvz', 4, 16))
    a = set(range(4))
    relation = {(i, j) for i in a for j in a if (i + j) % 3 == 0}
    d = {i for i in a if (i, i) not in relation}
    check('ST-E06 有界自关系筛选示例', sorted(d), [1, 2])
    initial = [*range(20), 'ω']
    image = {0 if n == 'ω' else n + 1 for n in initial}
    check('ST-E07 双射规则的有限限制', (min(image), max(image), len(image)), (0, 20, 21))
    levels = [frozenset()]
    for _ in range(4):
        levels.append(powerset(levels[-1]))
    target = frozenset({ordinal(0), ordinal(2)})
    check('ST-E08 层级基数、秩、首属层',
          ([len(x) for x in levels], rank(target), next(i for i, v in enumerate(levels) if target in v)),
          ([0, 1, 2, 4, 16], 3, 4))
    least = all(any(not (x & s) for x in s) for s in powerset(levels[3]) if s)
    check('ST-E09 V3 的所有非空子集均有成员极小项', least, True)
    p = {1: 'x', 2: 'y', 3: 'x'}
    fibers = {y: [x for x in p if p[x] == y] for y in set(p.values())}
    right = {y: min(xs) for y, xs in fibers.items()}
    check('ST-E10 右逆合成', {y: p[x] for y, x in right.items()}, {'x': 'x', 'y': 'y'})
    poset = frozenset(s for s in powerset('abcd') if len(s) <= 2)
    maximal = {s for s in poset if not any(s < t for t in poset)}
    maximum = {s for s in poset if all(t <= s for t in poset)}
    has_bounds = all(any(all(t <= s for t in c) for s in poset)
                     for c in powerset(poset) if all(s <= t or t <= s for s, t in combinations(c, 2)))
    check('ST-E11 链上界、极大元和最大元数', (has_bounds, len(maximal), len(maximum)), (True, 6, 0))
    models_of_sentence = [{True}, {False}]
    check('ST-E12 语义示意 两种模型赋值', set.union(*models_of_sentence), {True, False})
    print('ST-E12 的 CH 独立性来自相对一致性定理，上一行仅复核两个真值的语义示意。')


if __name__ == '__main__':
    main()
