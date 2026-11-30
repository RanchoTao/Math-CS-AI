"""Recompute the consensus and organization example and exercises."""
from fractions import Fraction as F
from itertools import permutations, product


def check(label, result, expected):
    assert result == expected, (label, result, expected)
    print(f'{label}  {result}')


def step(x, neighbors, alpha):
    return tuple(x[i] + alpha * sum(x[j] - x[i] for j in adj) for i, adj in enumerate(neighbors))


path = [(1,), (0, 2), (1,)]
first = step((0, 0, 12), path, F(1, 4))
second = step(first, path, F(1, 4))
check('MAS-example', (first, second, sum(second), sum(second) / len(second)),
      ((0, 3, 9), (F(3, 4), F(15, 4), F(15, 2)), 12, 4))
bids = [('A', 8, 8), ('B', 11, 1), ('C', 10, 6)]
eligible = [(name, cost) for name, arrival, cost in bids if arrival <= 10]
check('MAS-E01', (eligible, min(eligible, key=lambda bid: bid[1])[0]), ([('A', 8), ('C', 6)], 'C'))
messages = ['announce'] * 4 + ['bid'] * 3 + ['award', 'report']
check('MAS-E02', (len(messages), len(messages + ['reject'] * 2)), (9, 11))
costs = [(1, 2), (2, 9)]
assignments = {perm: sum(costs[i][w] for i, w in enumerate(perm)) for perm in permutations(range(2))}
first_worker = min(range(2), key=lambda w: costs[0][w])
greedy = (first_worker, 1 - first_worker)
optimal = min(assignments, key=assignments.get)
check('MAS-E03', (greedy, assignments[greedy], optimal, assignments[optimal]), ((0, 1), 10, (1, 0), 4))
payoff = [[(3, 3), (1, 4)], [(4, 1), (2, 2)]]
moves = list(product(range(2), repeat=2))
best_responses_a = [max(range(2), key=lambda a: payoff[a][b][0]) for b in range(2)]
best_responses_b = [max(range(2), key=lambda b: payoff[a][b][1]) for a in range(2)]
pure = [(a, b) for a, b in moves if best_responses_a[b] == a and best_responses_b[a] == b]
totals = [sum(payoff[a][b]) for a, b in moves]
check('MAS-E04', (best_responses_a, best_responses_b, pure, totals, moves[totals.index(max(totals))]),
      ([1, 1], [1, 1], [(1, 1)], [6, 5, 5, 4], (0, 0)))
tasks = [('A', 2, []), ('B', 3, ['A']), ('C', 4, ['A']), ('D', 1, ['B', 'C'])]
ends = {}
for task, duration, predecessors in tasks:
    ends[task] = max((ends[t] for t in predecessors), default=0) + duration
check('MAS-E05', ends, {'A': 2, 'B': 5, 'C': 6, 'D': 7})
active_epoch, accepted, statuses = 2, False, []
for epoch in [1, 2, 2]:
    if epoch != active_epoch:
        statuses.append('stale')
    elif accepted:
        statuses.append('duplicate')
    else:
        accepted = True
        statuses.append('commit')
check('MAS-E06', (statuses, statuses.count('commit')), (['stale', 'commit', 'duplicate'], 1))
edge = [(1,), (0,)]
x = (2, 10)
for _ in range(3):
    x = step(x, edge, F(1, 4))
check('MAS-E07', (x, x[1] - x[0], sum(x) / 2), ((F(11, 2), F(13, 2)), 1, 6))
disconnected = [(1,), (0,), (3,), (2,)]
groups = step((0, 4, 8, 12), disconnected, F(1, 2))
check('MAS-E08', (groups, step(groups, disconnected, F(1, 2)), sum(groups) / 4), ((2, 2, 10, 10), (2, 2, 10, 10), 6))
w = [(F(3, 4), F(1, 4)), (F(1, 2), F(1, 2))]
v = (0, 9)
new = tuple(sum(wij * vj for wij, vj in zip(row, v)) for row in w)
left = (F(2, 3), F(1, 3))
left_next = tuple(sum(wij * ui for wij, ui in zip(col, left)) for col in zip(*w))
check('MAS-E09', (new, sum(new) / 2, left_next, sum(ui * vi for ui, vi in zip(left, v)),
                   (new[1] - new[0]) / (v[1] - v[0])),
      ((F(9, 4), F(9, 2)), F(27, 8), left, 3, F(1, 4)))
initial = (0, 4)
results = []
for alpha in [F(1), F(1, 2)]:
    once = step(initial, edge, alpha)
    results.append((once, step(once, edge, alpha)))
check('MAS-E10', results, [((4, 0), (0, 4)), ((2, 2), (2, 2))])
n = 5
complete = [(a, b) for a, b in product(range(n), repeat=2) if a != b]
ring = [(a, (a + d) % n) for a, d in product(range(n), [-1, 1])]
check('MAS-E11', (len(complete), len(ring)), (20, 10))
rates = [F(done, 20) for done in [18, 12, 16]]
check('MAS-E12', (rates, rates[-1] - rates[1]), ([F(9, 10), F(3, 5), F(4, 5)], F(1, 5)))
