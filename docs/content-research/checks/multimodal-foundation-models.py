"""Recompute projected features, losses, budgets, and fixture metrics."""
from fractions import Fraction as F
from math import exp, log


def check(label, result, expected):
    assert result == expected, (label, result, expected)
    print(f'{label}  {result}')


def project(features, w):
    return [tuple(sum(a * b for a, b in zip(x, col)) for col in zip(*w)) for x in features]


features, w = [(1, 2), (0, 3)], [(1, 0, 1), (0, 1, 1)]
answers = [F(1, 2), F(1, 4)]
nll = sum(-log(p) for p in answers) / len(answers)
check('MFM-example', (project(features, w), round(nll, 4)), ([(1, 2, 3), (0, 3, 3)], 1.0397))
side = 224 // 16
check('MFM-E01', (side, side ** 2, side ** 2 + 80, 768 * 3072), (14, 196, 276, 2359296))
check('MFM-E02', project(features + [(2, -1)], w), [(1, 2, 3), (0, 3, 3), (2, -1, 1)])
logits = [[log(3), 0], [0, log(3)]]


def directional(xs):
    probs = [exp(row[i]) / sum(map(exp, row)) for i, row in enumerate(xs)]
    accuracy = sum(row[i] == max(row) for i, row in enumerate(xs)) / len(xs)
    return probs, sum(-log(p) for p in probs) / len(probs), accuracy


p, loss_row, acc_row = directional(logits)
q, loss_col, acc_col = directional(list(zip(*logits)))
probabilities = [[round(prob, 12) for prob in direction] for direction in (p, q)]
check('MFM-E03', (*probabilities, tuple(round(x, 4) for x in (loss_row, loss_col, (loss_row + loss_col) / 2)), acc_row, acc_col),
      ([0.75, 0.75], [0.75, 0.75], (0.2877,) * 3, 1, 1))
recent = [[int(i == j) for j in range(3)] for i in range(3)]
past = [[int(j <= i) for j in range(3)] for i in range(3)]
check('MFM-E04', (recent, past, sum(map(sum, recent)), sum(map(sum, past))),
      ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], [[1, 0, 0], [1, 1, 0], [1, 1, 1]], 3, 6))
lengths = [4 * visual + 120 for visual in (196, 32)]
check('MFM-E05', (lengths, [n * n for n in lengths]), ([904, 248], [817216, 61504]))
counts = [20, 20]
active = [n * t for n, t in zip(counts, [8, 24])]
check('MFM-E06', ([F(x, sum(counts)) for x in counts], active, sum(active), [F(x, sum(active)) for x in active]),
      ([F(1, 2)] * 2, [160, 480], 640, [F(1, 4), F(3, 4)]))
cap, visual, prompt, target = 300, 196, 80, 40
total = visual + prompt + target
check('MFM-E07', (total, total - cap, cap - visual - prompt, cap - visual - target), (316, 16, 24, 64))
actions = [F('0.62'), F('-0.54')]
step = F(2, 4)
bins = [min((a + 1) // step, 3) for a in actions]
decoded = [-1 + (F(i) + F(1, 2)) * step for i in bins]
errors = [abs(a - b) for a, b in zip(actions, decoded)]
check('MFM-E08', (bins, decoded, errors, sum(errors) / len(errors)),
      ([3, 0], [F(3, 4), F(-3, 4)], [F(13, 100), F(21, 100)], F(17, 100)))


def move(state, command, number):
    if number == 2:
        return state
    x, y = state
    return min(3, x + (command == 'R')), min(3, y + (command == 'U'))


state = 0, 0
for number, command in enumerate('RRU', start=1):
    state = move(state, command, number)
open_loop = state
state, goal, history = (0, 0), (2, 1), []
while state != goal and len(history) < 8:
    command = 'R' if state[0] < goal[0] else 'U'
    history.append(command)
    state = move(state, command, len(history))
check('MFM-E09', (open_loop, ''.join(history), state), ((1, 1), 'RRRU', (2, 1)))
full, blank, shuffled = [F(correct, 24) for correct in [18, 12, 9]]
check('MFM-E10', (full, blank, shuffled, full - blank, full - shuffled), (F(3, 4), F(1, 2), F(3, 8), F(1, 4), F(3, 8)))
correct, count = [7, 18], [10, 20]
check('MFM-E11', (F(sum(correct), sum(count)), sum(F(a, b) for a, b in zip(correct, count)) / 2),
      (F(5, 6), F(4, 5)))
origin = dict(a='a', b='b', a_crop='a', b_crop='b', c='c')
train, test = ['a', 'b'], ['a_crop', 'b_crop', 'c']
leaked = {origin[id_] for id_ in train} & {origin[id_] for id_ in test}
repaired = [id_ for id_ in test if origin[id_] not in leaked]
check('MFM-E12', (sorted(leaked), repaired), (['a', 'b'], ['c']))
