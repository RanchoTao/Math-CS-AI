from fractions import Fraction as F
from itertools import accumulate
from statistics import mean


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label}: {actual}')


def novelty(point, archive, k):
    distances = [sum(abs(x-y) for x, y in zip(point, other)) for other in archive]
    return mean(map(F, sorted(distances)[:k]))


def ranks(scores):
    order = sorted(range(len(scores)), key=lambda i: -scores[i])
    return [order.index(i)+1 for i in range(len(scores))]


def main():
    archive = [(0,), (4,), (9,)]
    show('主例', (novelty((6,), archive, 2), novelty((6,), archive+[(5,)], 2), F(7, 10)-F(3, 10)), (F(5, 2), F(3, 2), F(2, 5)))
    show('OE-E01', novelty((2, 1), [(2, 1)], 1), 0)
    show('OE-E02', novelty((1, 2), [(0, 0), (2, 2), (1, 4)], 2), F(3, 2))
    show('OE-E03', (novelty((0,), [(1,), (4,)], 1), novelty((0,), [(4,)], 1)), (1, 4))
    scores = [novelty((x,), [(0,), (4,), (10,)], 2) for x in [3, 7]]
    show('OE-E04', (scores, [score > 2 for score in scores]), ([2, 3], [False, True]))
    values = [F(0), F(1, 5), F(3, 5), F(1)]
    show('OE-E05', [i for i, v in enumerate(values, 1) if F(1, 5)<=v<=F(3, 5)], [2, 3])
    show('OE-E06', mean(map(F, [0, 1, 0, 1])), F(1, 2))
    gains = [F(score-4, 10) for score in [7, 6]]
    show('OE-E07', (gains, [gain>=F(1, 4) for gain in gains]), ([F(3, 10), F(1, 5)], [True, False]))
    paired = [F(b-a, 5) for a, b in zip([2, 3, 2], [4, 3, 1])]
    show('OE-E08', (paired, mean(paired)), ([F(2, 5), 0, F(-1, 5)], F(1, 15)))
    a, b = ranks([3, 2, 1]), ranks([2, 3, 1])
    show('OE-E09', (a, b, sum(abs(x-y) for x, y in zip(a, b))), ([1, 2, 3], [2, 1, 3], 2))
    held_out = [F(1), F(1, 2), F(0), F(1, 2)]
    show('OE-E10', (F(sum(x>0 for x in held_out), len(held_out)), mean(held_out)), (F(3, 4), F(1, 2)))
    show('OE-E11', {(g, t): 1000 for g in [False, True] for t in [False, True]}, {(False, False): 1000, (False, True): 1000, (True, False): 1000, (True, True): 1000})
    show('OE-E12', list(accumulate([4, 2, 0])), [4, 6, 6])


if __name__ == '__main__':
    main()
