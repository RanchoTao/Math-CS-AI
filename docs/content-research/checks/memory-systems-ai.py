"""Recompute the memory example and all twelve MS exercises."""
from fractions import Fraction as F
from itertools import combinations


def check(label, value, expected):
    assert value == expected, (label, value, expected)
    print(f'{label}  {value}')


weights = (F(1, 2), F(3, 10), F(1, 5))
features = {'A': (1, 1, F(1, 2)), 'B': (F(4, 5), F(3, 5), F(3, 5)), 'C': (F(4, 5), F(2, 5), F(9, 10))}
cost = {'A': 5, 'B': 3, 'C': 3}
score = {name: sum(w * x for w, x in zip(weights, xs)) for name, xs in features.items()}


def select(budget):
    remaining = budget
    greedy = []
    for name in sorted(score, key=lambda name: (-score[name], name)):
        if cost[name] <= remaining:
            greedy.append(name)
            remaining -= cost[name]
    subsets = (s for r in range(len(score) + 1) for s in combinations(score, r))
    feasible = (s for s in subsets if sum(cost[n] for n in s) <= budget)
    best = max(feasible, key=lambda ns: sum(score[n] for n in ns))
    return tuple(greedy), best


check('MS-example', (list(score.values()), select(6), sum(score[n] for n in select(6)[1])),
      ([F(9, 10), F(7, 10), F(7, 10)], (('A',), ('B', 'C')), F(7, 5)))
remaining = 40 - sum([9, 6, 8])
check('MS-E01', (remaining, remaining - 5), (17, 12))
archive = list('abcd')
window = archive[-2:]
before = ''.join(archive)
archive.remove('b')
check('MS-E02', (''.join(window), before, ''.join(archive)), ('cd', 'abcd', 'acd'))
events = [(2, 5, 'A'), (4, 4, 'B')]


def value_at(event_limit, recorded_limit):
    candidates = [event for event in events if event[0] <= event_limit and event[1] <= recorded_limit]
    return max(candidates)[2] if candidates else None


check('MS-E03', (value_at(3, 6), value_at(6, 6), value_at(3, 3)), ('A', 'B', None))
original_costs, summary_cost = [4, 4], 3
check('MS-E04', (sum(original_costs), sum(original_costs) + summary_cost, original_costs[1]), (8, 11, 4))
recencies = [F(1, 2) ** d for d in [1, 3]]
check('MS-E05', weights[1] * (recencies[0] - recencies[1]), F(9, 80))
check('MS-E06', (select(5), select(6)), ((('A',), ('A',)), (('A',), ('B', 'C'))))
edges = [('a', 's'), ('b', 's'), ('s', 'z'), ('b', 't')]
all_records = {node for edge in edges for node in edge}
pending, invalid = ['a'], set()
while pending:
    node = pending.pop()
    if node not in invalid:
        invalid.add(node)
        pending.extend(y for x, y in edges if x == node)
check('MS-E07', (sorted(invalid), sorted(all_records - invalid)), (['a', 's', 'z'], ['b', 't']))
append_log = [('A', 1, 10), ('A', 2, 11), ('B', 1, 20)]
versions = {}
for owner, version, value in append_log + [append_log[1]]:
    versions.setdefault(owner, {})[version] = value
check('MS-E08', (versions['A'][max(versions['A'])], versions['A'][1], versions['B'][max(versions['B'])]),
      (11, 10, 20))
gold, top = set('acef'), set('abe')
matches = len(gold & top)
check('MS-E09', (F(matches, len(top)), F(matches, len(gold))), (F(2, 3), F(1, 2)))
total, complete, with_evidence, without_evidence = 30, 18, 15, 3
check('MS-E10', (F(with_evidence, complete), F(without_evidence, total - complete), F(with_evidence + without_evidence, total)),
      (F(5, 6), F(1, 4), F(3, 5)))
total, absent, correct_abstentions, incorrect_abstentions = 16, 4, 3, 2
check('MS-E11', (F(correct_abstentions, absent), F(incorrect_abstentions, total - absent)), (F(3, 4), F(1, 6)))
total, baseline, candidate, replaced, stale_answers = 12, 8, 10, 4, 1
check('MS-E12', (F(baseline, total), F(candidate, total), F(candidate - baseline, total), F(stale_answers, replaced)),
      (F(2, 3), F(5, 6), F(1, 6), F(1, 4)))
