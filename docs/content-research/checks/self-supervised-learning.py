"""Independently check the worked self-supervised learning examples."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import exp, isclose, log, prod, sqrt
from statistics import mean


def cosine(u, v):
    dot = sum(x * y for x, y in zip(u, v, strict=True))
    return dot / sqrt(sum(x * x for x in u) * sum(y * y for y in v))


def probabilities(weights):
    return tuple(Fraction(weight, sum(weights)) for weight in weights)


def contrastive_row(scores, correct):
    largest = max(scores)
    shifted = [score - largest for score in scores]
    return log(sum(exp(score) for score in shifted)) - shifted[correct]


def contrastive_batch(vectors, partners, tau):
    losses = []
    for i, anchor in enumerate(vectors):
        candidates = [j for j in range(len(vectors)) if j != i]
        scaled_scores = [cosine(anchor, vectors[j]) / tau for j in candidates]
        losses.append(contrastive_row(scaled_scores, candidates.index(partners[i])))
    return mean(losses)


def central_difference(function, values, position, epsilon):
    plus, minus = list(values), list(values)
    plus[position] += epsilon
    minus[position] -= epsilon
    return (function(plus) - function(minus)) / (2 * epsilon)


def shifted_batch(sequences, start=0, pad=-1):
    width = max(map(len, sequences), default=0)
    inputs, targets, active = [], [], []
    for sequence in sequences:
        length = len(sequence)
        suffix = [pad] * (width - length)
        shifted = [start, *sequence[:-1]] if sequence else []
        inputs.append(shifted + suffix)
        targets.append(sequence + suffix)
        active.append([1] * length + [0] * len(suffix))
    return inputs, targets, active


def mean_masked_square(predicted, expected, selected):
    differences = [predicted[i] - expected[i] for i in selected]
    return sum(difference**2 for difference in differences) / len(selected)


tau = 1 / log(2)
anchor = (1, 0)
scores = [cosine(anchor, candidate) / tau for candidate in [(2, 0), (0, -1), (-3, 0)]]
lesson_probs = probabilities((2, 1, Fraction(1, 2)))
lesson_grad = tuple(value - int(i == 0) for i, value in enumerate(lesson_probs))
lesson_loss = contrastive_row(scores, 0)
assert lesson_probs == (Fraction(4, 7), Fraction(2, 7), Fraction(1, 7))
assert lesson_grad == (Fraction(-3, 7), Fraction(2, 7), Fraction(1, 7))
assert isclose(lesson_loss, log(Fraction(7, 4)), abs_tol=1e-14)
assert sum(lesson_probs) == 1 and sum(lesson_grad) == 0
assert probabilities((1, 1, 1)) == (Fraction(1, 3),) * 3
assert all(
    isclose(central_difference(lambda row: contrastive_row(row, 0), scores, i, 1e-5), expected, abs_tol=1e-10)
    for i, expected in enumerate(lesson_grad)
)
print(f"Lesson: p={lesson_probs}, loss={lesson_loss:.12f}, analytic and finite-difference gradients agree: {lesson_grad}")


x, y = ('start', 'steady', 'rise', 'stop'), ('start', 'fall', 'stop', 'steady')
mask = (1, 3)
masked = tuple('MASK' if i in mask else value for i, value in enumerate(x))
labels = tuple(x[i] for i in mask)
prefix, next_item = x[:2], x[2]
registered_views = [('x', x[:3]), ('x', x[1:]), ('y', y[1:])]
positives = [view for item, view in registered_views[1:] if item == registered_views[0][0]]
assert (masked, labels, prefix, next_item, positives) == (
    ('start', 'MASK', 'rise', 'MASK'), ('steady', 'stop'), ('start', 'steady'), 'rise', [('steady', 'rise', 'stop')]
)
print(f"SSL-E01: masked input {masked}, answers {labels}, prefix {prefix}, next item {next_item}, positive view {positives[0]}")


token_probs = [Fraction(1, n) for n in [4, 2, 8, 16]]
selected = (0, 3)
kept_product = prod(token_probs[i] for i in selected)
token_probs[2] = Fraction(1, 64)
assert prod(token_probs[i] for i in selected) == kept_product == Fraction(1, 64)
assert isclose(-log(kept_product) / len(selected), log(8), abs_tol=1e-14)
print(f"SSL-E02: masked loss ln(8) = {log(8):.12f}, unchanged by the unscored probability")


next_probs = [Fraction(1, 2), Fraction(3, 4), Fraction(2, 5)]
likelihood = prod(next_probs)
avg_nll = mean(-log(p) for p in next_probs)
perplexity = exp(avg_nll)
assert likelihood == Fraction(3, 20)
assert isclose(avg_nll, log(Fraction(20, 3)) / 3, abs_tol=1e-14)
assert isclose(perplexity**3, Fraction(20, 3), abs_tol=1e-12)
print(f"SSL-E03: likelihood {likelihood}, average NLL {avg_nll:.12f}, perplexity {perplexity:.12f}")


batch = shifted_batch([[8, 4], [], [7]])
assert batch == ([[0, 8], [-1, -1], [0, -1]], [[8, 4], [-1, -1], [7, -1]], [[1, 1], [0, 0], [1, 0]])
assert shifted_batch([[], []]) == ([[], []], [[], []], [[], []])
assert shifted_batch([]) == ([], [], [])
print(f"SSL-E04: X, Y, and target mask = {batch}; both empty cases pass")


truth = [2, 5, 9, 12]
predictions = list(map(Fraction, [0, 500, 10, 9]))
scored = (0, 2, 3)
loss_function = lambda values: mean_masked_square(values, truth, scored)
reconstruction_loss = loss_function(predictions)
reconstruction_grad = tuple(central_difference(loss_function, predictions, i, Fraction(1, 32)) for i in range(4))
assert reconstruction_loss == loss_function([Fraction(0), 800, 10, 9]) == Fraction(14, 3)
assert reconstruction_grad == (Fraction(-4, 3), 0, Fraction(2, 3), -2)
print(f"SSL-E05: masked MSE {reconstruction_loss}, exact symmetric-difference gradient {reconstruction_grad}")


vectors = [(1, 0), (1, 0), (0, 1), (0, 1)]
partners = [1, 0, 3, 2]
batch_loss = contrastive_batch(vectors, partners, tau)
assert isclose(batch_loss, log(2), abs_tol=1e-14)
row = [log(2), 0, 0]
shift_error = abs(contrastive_row(row, 0) - contrastive_row([value + 1000 for value in row], 0))
assert shift_error < 1e-12
print(f"SSL-E06: batch loss {batch_loss:.12f}, shift-invariance absolute error {shift_error:.3g}")


p2 = probabilities((1, 2, Fraction(1, 2)))
p4 = probabilities((1, 4, Fraction(1, 4)))
assert p2[0] == Fraction(2, 7) and p4[0] == Fraction(4, 21)
assert p4[1] > p2[1] and p4[0] < p2[0]
assert isclose(contrastive_row([0, log(2), -log(2)], 0), log(Fraction(7, 2)), abs_tol=1e-14)
assert isclose(contrastive_row([0, log(4), -log(4)], 0), log(Fraction(21, 4)), abs_tol=1e-14)
print(f"SSL-E07: positive p changes {p2[0]} to {p4[0]}, loss ln(7/2) to ln(21/4)")


examples = list(product([-1, 1], repeat=2))
accuracy_h = Fraction(sum((1 if color > 0 else -1) == color for color, shape in examples), len(examples))
attainable_correct = max(
    sum(predicted_by_shape[shape] == color for color, shape in examples)
    for predicted_by_shape in (dict(zip((-1, 1), values)) for values in product((-1, 1), repeat=2))
)
counts = {shape: Counter(color for color, s in examples if s == shape) for shape in (-1, 1)}
assert all(counter[-1] == counter[1] == 1 for counter in counts.values())
assert accuracy_h == 1 and Fraction(attainable_correct, len(examples)) == Fraction(1, 2)
print(f"SSL-E08: best from h {accuracy_h}, best from z {Fraction(attainable_correct, len(examples))}")


old_p, reduced_p = probabilities((4, 2, 1)), probabilities((4, 1))
false_negative_gradient = tuple(value - int(i == 0) for i, value in enumerate(old_p))
assert old_p == lesson_probs and false_negative_gradient == lesson_grad
assert reduced_p[0] == Fraction(4, 5)
assert isclose(contrastive_row([log(4), log(2), 0], 0), log(Fraction(7, 4)), abs_tol=1e-14)
assert isclose(contrastive_row([log(4), 0], 0), log(Fraction(5, 4)), abs_tol=1e-14)
print(f"SSL-E09: gradients {false_negative_gradient}, loss ln(7/4) to ln(5/4)")


pairs = [1, 0, 3, 2, 5, 4]
common = [(1, 0, 0)] * 6
separated = [(1, 0, 0)] * 2 + [(0, 1, 0)] * 2 + [(0, 0, 1)] * 2
common_loss, separated_loss = (contrastive_batch(batch_vectors, pairs, tau) for batch_vectors in (common, separated))
assert probabilities((2, 2, 2, 2, 2))[0] == Fraction(1, 5)
assert probabilities((2, 1, 1, 1, 1))[0] == Fraction(1, 3)
assert isclose(common_loss, log(5), abs_tol=1e-14) and isclose(separated_loss, log(3), abs_tol=1e-14)
print(f"SSL-E10: common loss ln(5) = {common_loss:.12f}, separated loss ln(3) = {separated_loss:.12f}")


probe_a, probe_b = [68, 70, 72], [67, 72, 74]
differences = [b - a for a, b in zip(probe_a, probe_b, strict=True)]
assert differences == [-1, 2, 2] and mean(differences) == 1
print(f"SSL-E11: paired differences {differences}, mean {mean(differences)} percentage point")


sequences = ([2, 5, 3, 8], [2, 5, 7, 8])
causal = [sum(sequence[:2]) for sequence in sequences]
leaky = [sum(sequence) for sequence in sequences]
assert causal == [7, 7] and leaky == [18, 22]
print(f"SSL-E12: allowed prefix outputs {causal}, illicit full-sequence outputs {leaky}")
