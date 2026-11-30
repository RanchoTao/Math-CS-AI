from fractions import Fraction as F
from statistics import mean


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label}: {actual}')


def main():
    exploratory = {'A': F(3, 10), 'B': F(1, 10)}
    show('主例', (1 - F(9, 10) ** 3, max(exploratory, key=exploratory.get), mean([F(1, 10), F(-1, 10), F(0)])), (F(271, 1000), 'A', F(0)))
    print('AS-E01: 独立复查基线、干预、划分与检验终点')
    differences = [baseline - method for baseline, method in [(4, 3), (2, 2), (5, 3)]]
    show('AS-E02', (differences, mean(differences)), ([1, 0, 2], 1))
    show('AS-E03', 1 - F(4, 5) ** 4, F(369, 625))
    failure = {0}
    show('AS-E04', (F(len(set.union(*(failure for _ in range(4)))), 5), sum([F(1, 5)] * 4)), (F(1, 5), F(4, 5)))
    scores = dict(zip('ABCD', [1, 3, 2, 4]))
    upgraded = [name for name, score in scores.items() if score >= 3]
    show('AS-E05', (upgraded, len(scores) + 4 * len(upgraded)), (['B', 'D'], 12))
    remaining = 11 - sum([3, 2, 3])
    show('AS-E06', (remaining, 4 <= remaining), (3, False))
    keys = [('p', 'c', 'd', 1), ('p', 'c', 'd', 1), ('p', 'c', 'd', 2), ('p', 'c2', 'd', 1)]
    show('AS-E07', (len(set(keys)), keys[0] == keys[1]), (3, True))
    inputs = {'A': (F(9, 10), 3), 'B': (F(4, 5), 1)}
    metrics = {name: accuracy - F(cost, 10) for name, (accuracy, cost) in inputs.items()}
    feasible = [name for name, (_, cost) in inputs.items() if cost <= 2]
    show('AS-E08', (metrics, max(feasible, key=metrics.get)), ({'A': F(3, 5), 'B': F(7, 10)}, 'B'))
    print('AS-E09: 对照冻结时刻、原计划和新增探索记录')
    confirmation = mean([F(-1), F(0), F(1), F(2)])
    show('AS-E10', (confirmation, confirmation >= 1), (F(1, 2), False))
    print('AS-E11: 人工比对执行状态、工件和主张')
    difference = F(8, 10) - F(7, 10)
    show('AS-E12', (difference, difference == 0), (F(1, 10), False))


if __name__ == '__main__':
    main()
