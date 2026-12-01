"""Recompute the table and probability answers for MAR."""
from fractions import Fraction as F
from itertools import product
from math import prod


def check(label, result, expected):
    assert result == expected, (label, result, expected)
    print(f'{label}  {result}')


def average(values, probs):
    return sum(p * v for p, v in zip(probs, values))


def counterfactual(q, other_action, own_probs):
    values = [row[other_action] for row in q]
    base = average(values, own_probs)
    advantage = [v - base for v in values]
    return values, base, advantage, average(advantage, own_probs)


q, probs = [[0, 2], [3, 6]], [F(3, 4), F(1, 4)]
values, base, advantage, centered = counterfactual(q, 1, probs)
check('MAR-example', (values, base, advantage, centered), ([2, 6], 3, [-1, 3], 0))
sizes = [2, 3, 4]
check('MAR-E01', (prod(sizes), sum(sizes)), (24, 9))
complete = [average([1, 0], [p, 1 - p]) for p in (F(1, 4), F(3, 4))]
check('MAR-E02', (complete, complete[1] - complete[0]), ([F(1, 4), F(3, 4)], F(1, 2)))
next_value = average([1, 3], [F(1, 4), F(3, 4)])
check('MAR-E03', (next_value, 2 + F(9, 10) * next_value), (F(5, 2), F(17, 4)))


def maximize(table):
    i, j = max(product(range(len(table)), range(len(table[0]))), key=lambda ij: table[ij[0]][ij[1]])
    return (i, j), table[i][j]


vdn = [[a + b for b in (1, 3)] for a in (0, 2)]
check('MAR-E04', (vdn, maximize(vdn)), ([[1, 3], [3, 5]], ((1, 1), 5)))
mixed = [[(1 + a) * (2 + b) for b in (0, 1)] for a in (1, 2)]
check('MAR-E05', (mixed, maximize(mixed)), ([[4, 6], [6, 9]], ((1, 1), 9)))
flip = [[int(a != b) for b in range(2)] for a in range(2)]
check('MAR-E06', [flip[1][b] - flip[0][b] for b in range(2)], [1, -1])
check('MAR-E07', counterfactual(q, 0, probs), ([0, 3], F(3, 4), [F(-3, 4), F(9, 4)], 0))
scores = [a - probs[1] for a in range(2)]
q_gradient = average([s * v for s, v in zip(scores, values)], probs)
a_gradient = average([s * v for s, v in zip(scores, advantage)], probs)
check('MAR-E08', (scores, q_gradient, a_gradient, average(scores, probs)), ([F(-1, 4), F(3, 4)], F(3, 4), F(3, 4), 0))
payoff = [[(3, 2), (0, 0)], [(0, 0), (2, 3)]]


def gains(i, j):
    u, v = payoff[i][j]
    return max(payoff[a][j][0] for a in range(2)) - u, max(payoff[i][b][1] for b in range(2)) - v


pure_nash = [ij for ij in product(range(2), repeat=2) if sum(gains(*ij)) == 0]
check('MAR-E09', (pure_nash, gains(0, 1), sum(gains(0, 1))), ([(0, 0), (1, 1)], (2, 2), 4))


def matching_coins(p, q_):
    a, b = [p, 1 - p], [q_, 1 - q_]
    scores_ = [[1, -1], [-1, 1]]
    row_rewards = [average(row, b) for row in scores_]
    col_rewards = [average(col, a) for col in zip(*scores_)]
    value = average(row_rewards, a)
    return value, max(row_rewards) - value, value - min(col_rewards)


biased = matching_coins(F(3, 4), F(1, 2))
uniform = matching_coins(F(1, 2), F(1, 2))
check('MAR-E10', (biased, sum(biased[1:]), sum(uniform[1:])), ((0, 0, F(1, 2)), F(1, 2), 0))
pairing = [[F('0.90'), F('0.40')], [F('0.30'), F('0.80')]]
same, cross = ((pairing[0][j] + pairing[1][1 - j]) / 2 for j in range(2))
check('MAR-E11', (same, cross, same - cross), (F(17, 20), F(7, 20), F(1, 2)))
candidate, baseline = [F(n, 25) for n in (19, 14)]
check('MAR-E12', (candidate, baseline, candidate - baseline), (F(19, 25), F(14, 25), F(1, 5)))
