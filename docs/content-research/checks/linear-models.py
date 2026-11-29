"""Recompute the examples, exercises, and held-out fixtures in linear-models.json."""

from fractions import Fraction as F
from math import exp, isclose, lgamma, log, log1p, prod
from pathlib import Path
import json


def mean(values):
    values = list(values)
    return sum(values, F(0)) / len(values)


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def ridge_line(xs, ys, penalty):
    x_mean, y_mean = mean(xs), mean(ys)
    xc = [x - x_mean for x in xs]
    yc = [y - y_mean for y in ys]
    slope = dot(xc, yc) / (dot(xc, xc) + penalty)
    return y_mean - slope * x_mean, slope


def predict_line(xs, fit):
    intercept, slope = fit
    return [intercept + slope * x for x in xs]


def mse(predictions, targets):
    return mean((p - y) ** 2 for p, y in zip(predictions, targets))


def sigmoid(score):
    if score >= 0:
        return 1 / (1 + exp(-score))
    weight = exp(score)
    return weight / (1 + weight)


def bernoulli_loss(score, label):
    return max(score, 0) - label * score + log1p(exp(-abs(score)))


def logistic_step(rows, labels, weights, step):
    scores = [dot(row, weights) for row in rows]
    errors = [sigmoid(z) - y for z, y in zip(scores, labels)]
    gradients = [mean(error * value for error, value in zip(errors, col))
                 for col in zip(*rows)]
    changed = [w - step * g for w, g in zip(weights, gradients)]
    return changed, gradients


def logistic_loss(rows, labels, weights):
    return mean(bernoulli_loss(dot(row, weights), y) for row, y in zip(rows, labels))


def poisson_loss(rate, counts):
    return sum(rate - y * log(rate) + lgamma(y + 1) for y in counts)


def check_article_shape():
    root = Path(__file__).resolve().parents[3]
    article = json.loads((root / "content/pages/linear-models.json").read_text(encoding="utf-8"))
    assert len(article["exercises"]) == 12
    for i, item in enumerate(article["exercises"], 1):
        question, answer, check = item["description"].splitlines()
        assert question.startswith(f"LM-E{i:02d}｜题目：")
        assert answer.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_article_shape()

    xs, ys = [1, 2, 4], [2, 1, 7]
    x_mean, y_mean = mean(xs), mean(ys)
    xc = [x - x_mean for x in xs]
    yc = [y - y_mean for y in ys]
    assert (x_mean, y_mean, dot(xc, xc), dot(xc, yc)) == (F(7, 3), F(10, 3), F(14, 3), F(26, 3))
    fit = ridge_line(xs, ys, 2)
    assert fit == (F(3, 10), F(13, 10))
    predictions = predict_line(xs, fit)
    residual = [y - p for y, p in zip(ys, predictions)]
    assert predictions == [F(8, 5), F(29, 10), F(11, 2)]
    assert residual == [F(2, 5), F(-19, 10), F(3, 2)]
    assert sum(residual) == 0 and dot(xc, residual) == 2 * fit[1]
    sse, penalty = dot(residual, residual), 2 * fit[1] ** 2
    assert (sse, penalty, sse + penalty) == (F(301, 50), F(169, 50), F(47, 5))
    assert predict_line([3], fit) == [F(21, 5)]
    assert ridge_line(xs, ys, 0) == (F(-1), F(13, 7))
    print("lesson: b=3/10, w=13/10, prediction at 3=21/5, objective=47/5")

    rows = [(1, x, x * x) for x in (-1, 2)]
    assert rows == [(1, -1, 1), (1, 2, 4)]
    assert [dot(row, [2, -1, 3]) for row in rows] == [6, 12]
    print("LM-E01: design matrix 2×3; scores 6 and 12")

    xs, ys = [-2, 0, 2], [4, 1, 7]
    fit = ridge_line(xs, ys, 0)
    assert fit == (F(4), F(3, 4))
    pred = predict_line(xs, fit)
    assert pred == [F(5, 2), F(4), F(11, 2)]
    residual = [y - p for y, p in zip(ys, pred)]
    assert residual == [F(3, 2), F(-3), F(3, 2)]
    assert sum(residual) == dot(xs, residual) == 0
    assert dot(residual, residual) == F(27, 2)
    print("LM-E02: exact b=4, w=3/4, SSE=27/2, orthogonality confirmed")

    rows, labels = [(-1, -1), (0, 0), (1, 1)], [-2, 0, 2]
    assert [dot(row, [2, 0]) for row in rows] == labels
    assert [dot(row, [1, 1]) for row in rows] == labels
    cols = list(zip(*rows))
    normal = [[dot(left, right) + (2 if i == j else 0)
               for j, right in enumerate(cols)] for i, left in enumerate(cols)]
    rhs = [dot(col, labels) for col in cols]
    slope = [F(2, 3), F(2, 3)]
    assert normal == [[4, 2], [2, 4]] and rhs == [4, 4]
    assert [dot(row, slope) for row in normal] == rhs
    pred = [dot(row, slope) for row in rows]
    assert pred == [F(-4, 3), F(0), F(4, 3)]
    sse = sum((y - p) ** 2 for y, p in zip(labels, pred))
    assert (sse, 2 * dot(slope, slope), sse + 2 * dot(slope, slope)) == (F(8, 9), F(16, 9), F(8, 3))
    print("LM-E03: OLS sum w=2; ridge slopes 2/3 each, objective 8/3")

    xs = list(range(-1, 4))
    odds = [F(2) ** (x - 1) for x in xs]
    probabilities = [v / (1 + v) for v in odds]
    assert odds == [F(1, 4), F(1, 2), 1, 2, 4]
    assert probabilities == [F(1, 5), F(1, 3), F(1, 2), F(2, 3), F(4, 5)]
    assert [x for x, p in zip(xs, probabilities) if p >= F(1, 2)] == [1, 2, 3]
    assert [x for x, p in zip(xs, probabilities) if p >= F(3, 4)] == [3]
    print("LM-E04: probabilities 1/5,1/3,1/2,2/3,4/5; positives 1,2,3 versus 3")

    score, delta = log(3), 1e-6
    assert isclose(sigmoid(score), 0.75)
    for label, loss, derivative in ((1, log(4 / 3), -0.25), (0, log(4), 0.75)):
        assert isclose(bernoulli_loss(score, label), loss)
        step_diff = (bernoulli_loss(score + delta, label)
                     - bernoulli_loss(score - delta, label)) / (2 * delta)
        assert isclose(step_diff, derivative, rel_tol=1e-8)
    assert [bernoulli_loss(z, y) for z, y in
            ((1000, 1), (-1000, 0), (1000, 0), (-1000, 1))] == [0, 0, 1000, 1000]
    print("LM-E05: p=3/4; losses log(4/3), log(4); derivatives -1/4,3/4")

    rows, labels = [(1, -1), (1, 0), (1, 2)], [0, 1, 1]
    changed, gradient = logistic_step(rows, labels, [0, 0], 0.5)
    assert all(isclose(a, b) for a, b in zip(gradient, [F(-1, 6), F(-1, 2)]))
    assert all(isclose(a, b) for a, b in zip(changed, [F(1, 12), F(1, 4)]))
    new_scores = [dot(row, changed) for row in rows]
    assert all(isclose(a, b) for a, b in zip(new_scores, [F(-1, 6), F(1, 12), F(7, 12)]))
    before = logistic_loss(rows, labels, [0, 0])
    after = logistic_loss(rows, labels, changed)
    assert isclose(before, log(2)) and after < before
    assert round(after, 6) == 0.569685
    print(f"LM-E06: gradient (-1/6,-1/2), updated (1/12,1/4), losses {before:.6f}->{after:.6f}")

    eta = [log(2) + x * log(3) for x in (0, 1, 2)]
    assert all(isclose(exp(a), b) for a, b in zip(eta, [2, 6, 18]))
    assert isclose(sigmoid(eta[1]), 6 / 7) and -1 < 0 < exp(-1)
    print("LM-E07: log-link means 2,6,18; logistic at x=1 is 6/7")

    counts = [0, 2, 5, 1]
    rate = mean(counts)
    assert sum(counts) == 8 and rate == 2 and 4 * exp(log(rate)) - sum(counts) == 0
    difference = poisson_loss(1, counts) - poisson_loss(rate, counts)
    assert isclose(difference, 8 * log(2) - 4) and difference > 0
    assert round(difference, 4) == 1.5452
    print(f"LM-E08: mean 2, intercept log(2); objective improvement {difference:.6f}")

    rows, labels = [(x,) for x in (-2, -1, 1, 2)], [0, 0, 1, 1]
    losses = [logistic_loss(rows, labels, [log(w)]) for w in (2, 4)]
    assert isclose(losses[0], log(F(15, 8)) / 2)
    assert isclose(losses[1], log(F(85, 64)) / 2) and losses[1] < losses[0]
    assert losses[1] > logistic_loss(rows, labels, [100.0]) > 0
    conflicting_rows, conflicting_labels = rows + [(1,)], labels + [0]
    for weight in (1, 5, 20, 100):
        assert logistic_loss(conflicting_rows, conflicting_labels, [weight]) >= weight / 5
    print("LM-E09: losses log(15/8)/2 and log(85/64)/2; added conflict gives lower bound w/5")

    original = (F(1), F(3))
    scaled = (original[0], original[1] / 10)
    assert predict_line([-1, 2], original) == predict_line([-10, 20], scaled) == [-2, 7]
    assert (2 * original[1] ** 2, 2 * scaled[1] ** 2) == (18, F(9, 50))
    print("LM-E10: predictions -2,7 unchanged; slope penalty 18->9/50")

    xs, ys = [-1, 0, 1], [-2, 0, 2]
    validation_x, validation_y = [-2, 2], [-2, 2]
    fits = [ridge_line(xs, ys, penalty) for penalty in [0, 2, 6]]
    assert fits == [(0, 2), (0, 1), (0, F(1, 2))]
    training_scores = [mse(predict_line(xs, f), ys) for f in fits]
    validation_scores = [mse(predict_line(validation_x, f), validation_y) for f in fits]
    assert training_scores == [0, F(2, 3), F(3, 2)]
    assert validation_scores == [4, 0, 1]
    chosen = fits[min(range(len(fits)), key=validation_scores.__getitem__)]
    assert mse(predict_line([3], chosen), [3]) == 0
    print("LM-E11: train 0,2/3,3/2; validation 4,0,1; test 0 with penalty 2")

    ys = [1, 0, 1, 0]
    a = list(map(F, ("0.9", "0.2", "0.7", "0.4")))
    b = list(map(F, ("0.55", "0.45", "0.55", "0.45")))
    likelihood = []
    for ps in (a, b):
        assert [int(p >= F(1, 2)) for p in ps] == ys
        likelihood.append(prod(p if y else 1 - p for p, y in zip(ps, ys)))
    assert likelihood == [F(189, 625), F(14641, 160000)]
    assert -log(likelihood[0]) / 4 < -log(likelihood[1]) / 4
    print("LM-E12: both 4/4 correct, likelihoods 189/625 and 14641/160000; A lower log loss")

    new_test_x, new_test_y = [-3, 4], [-3, 4]
    predictions = predict_line(new_test_x, chosen)
    assert predictions == new_test_y and mse(predictions, new_test_y) == 0
    print("project: locked penalty 2, final two predictions -3 and 4, MSE 0")


if __name__ == "__main__":
    main()
