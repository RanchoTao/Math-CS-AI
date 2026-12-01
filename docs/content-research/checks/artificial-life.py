"""Independently check the original bounded digital examples."""
from fractions import Fraction as Q
from itertools import accumulate, product
from operator import or_, xor


def step(state, op=xor):
    return tuple(op(state[i - 1], state[(i + 1) % len(state)]) for i in range(len(state)))


def bits(text):
    return tuple(map(int, text))


def compact(state):
    return ''.join(map(str, state))


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label} {actual}')


def repeat(initial):
    history = []
    first = {}
    state = initial
    while state not in first:
        first[state] = len(history)
        history.append(state)
        state = step(state)
    return tuple(map(compact, [*history, state])), first[state], len(history) - first[state]


def main():
    state = bits('100000000')
    states = []
    for _ in range(5):
        states.append(tuple(i for i, bit in enumerate(state) if bit))
        state = step(state)
    check('主例 活跃位置（模 9）', states, [(0,), (1, 8), (2, 7), (1, 3, 6, 8), (4, 5)])
    check('主例 活跃数', list(map(len, states)), [1, 2, 2, 4, 2])
    check('AF-E01 XOR/OR', tuple(compact(step(bits('10100'), op)) for op in (xor, or_)), ('00011', '01011'))
    state = list(bits('10000'))
    for i in range(len(state)):
        state[i] = state[i - 1] ^ state[(i + 1) % len(state)]
    check('AF-E02 同步/覆盖', (compact(step(bits('10000'))), compact(state)), ('01001', '00000'))
    pool = tuple(product((0, 1), repeat=5))
    for state in pool:
        assert sum(step(state)) % 2 == 0
        assert step(step(state)) == tuple(state[i - 2] ^ state[(i + 2) % len(state)] for i in range(len(state)))
    check('AF-E03 五格穷举及单格初始奇偶', (len(pool), sum(bits('10000')) % 2), (32, 1))
    check('AF-E04 轨迹、前周期、周期', repeat(bits('1000')), (('1000', '0101', '0000', '0000'), 2, 1))
    positions, speeds = [0, 1, 3], [0, 2, 5]
    neighbor_groups = [
        [speed for j, speed in enumerate(speeds) if i != j and abs(x - positions[j]) <= 1]
        for i, x in enumerate(positions)
    ]
    local = tuple(Q(sum(group), len(group)) if group else Q(v) for group, v in zip(neighbor_groups, speeds))
    whole = tuple(Q(sum(speeds) - v, len(speeds) - 1) for v in speeds)
    check('AF-E05 局部、全局速度', (local, whole), ((2, 0, 5), (Q(7, 2), Q(5, 2), 1)))
    prior, weights = [Q(1, 3), Q(2, 3)], [2, 1]
    effective = [p*w for p, w in zip(prior, weights)]
    check('AF-E06 更新比例', [x / sum(effective) for x in effective], [Q(1, 2), Q(1, 2)])
    p, rate = Q(4, 5), Q(1, 10)
    updated = p*(1-rate) + (1-p)*rate
    fixed = rate / (1 - (1-2*rate))
    check('AF-E07 更新与不动点', (updated, fixed), (Q(37, 50), Q(1, 2)))
    scores = tuple(c*w for c, w in zip((4, 2, 2), (1, 3, 0)))
    check('AF-E08 配额', tuple(Q(5*s, sum(scores)) for s in scores), (2, 3, 0))
    observed = ('1000', '0100', '0010', '1100', '0011')
    microscopic = tuple(len(set(observed[:i])) for i in range(1, len(observed) + 1))
    phenotype = tuple(len({v.count('1') for v in observed[:i]}) for i in range(1, len(observed) + 1))
    check('AF-E09 两种累计', (microscopic, phenotype), ((1, 2, 3, 4, 5), (1, 1, 1, 2, 2)))
    windows = [set('AB'), set('AC'), set('CD')]
    cumulative = [0, *map(len, accumulate(windows, or_))]
    new = [b-a for a, b in zip(cumulative, cumulative[1:])]
    check('AF-E10 首次、窗内去重', (new, list(map(len, windows))), ([2, 1, 1], [2, 2, 2]))
    diffs = [x-y for x, y in zip((7, 5, 9), (5, 5, 6))]
    check('AF-E11 配对差、均值、变好占比',
          (diffs, Q(sum(diffs), len(diffs)), Q(sum(d > 0 for d in diffs), len(diffs))),
          ([2, 0, 3], Q(5, 3), Q(2, 3)))
    count = len(tuple(product((0, 1), repeat=3)))
    check('AF-E12 状态数和鸽巢上界', (count, count+1), (8, 9))


if __name__ == '__main__':
    main()
