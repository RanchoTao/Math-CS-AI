from fractions import Fraction as F
from itertools import combinations
from math import exp, inf, isclose, log, log1p, prod


def logistic(z):
    e = exp(-abs(z))
    return 1 / (1 + e) if z >= 0 else e / (1 + e)


def loss(z):
    return max(0, -z) + log1p(exp(-abs(z)))


def kl(policy, reference):
    return sum(p * log(p / q) if q else inf for p, q in zip(policy, reference) if p)


def tilt(reference, reward, beta):
    weights = [p * exp(r / beta) for p, r in zip(reference, reward)]
    total = sum(weights)
    return [w / total for w in weights], total


def report(label, actual, expected):
    if isinstance(actual, float):
        assert actual == expected or isclose(actual, expected, abs_tol=1e-9)
    else:
        assert actual == expected
    print(label, actual)


def main():
    ref = [0.5, 0.5]
    q, total = tilt(ref, [log(3), 0], 1)
    z = log(q[0] / ref[0]) - log(q[1] / ref[1])
    assert all(isclose(p, t) for p, t in zip(q, [0.75, 0.25]))
    assert isclose(total, 2)
    report('PO example loss', loss(z), log(F(4, 3)))
    report('PO-E01', list(combinations('CADB', 2)), [('C','A'),('C','D'),('C','B'),('A','D'),('A','B'),('D','B')])
    for shift in [0, 7]:
        left, right = [exp(r + shift) for r in [log(5), log(2)]]
        assert isclose(left / (left + right), F(5, 7))
    report('PO-E02', logistic(log(5) - log(2)), F(5, 7))
    ref = [0.75, 0.25]
    q, total = tilt(ref, [log(2), 0], 1)
    assert isclose(q[0], F(6, 7)) and isclose(q[1], F(1, 7))
    for policy in ([0.6, 0.4], q, [1, 0]):
        assert isclose(policy[0] * log(2) - kl(policy, ref), log(total) - kl(policy, q))
    report('PO-E03 objective', q[0] * log(2) - kl(q, ref), log(F(7, 4)))
    report('PO-E04', -kl([0.25, 0.25, 0.5], [0.5, 0.5, 0]), -inf)
    assert isclose(logistic(-z), 0.25)
    report('PO-E05 loss', loss(-z), log(4))
    h = log(3) / 2
    epsilon = 1e-6
    derivative = (loss(2 * (h + epsilon)) - loss(2 * (h - epsilon))) / (2 * epsilon)
    assert isclose(loss(2 * h), log(F(4, 3)))
    assert loss(-1000) == 1000 and loss(1000) == 0
    report('PO-E06 gradient', derivative, -0.5)
    policy = [(F(1, 2), F(1, 2)), (F(1, 4),)]
    reference = [(F(1, 2), F(1, 4)), (F(1, 2),)]
    ratios = [prod(p) / prod(q) for p, q in zip(policy, reference)]
    assert ratios == [2, F(1, 2)]
    report('PO-E07 loss', loss(log(ratios[0] / ratios[1])), log(F(5, 4)))
    report('PO-E08 new responses and comparisons', (len([(i, j) for i in range(3) for j in range(40)]), 3 * 80), (120, 240))
    votes = [1] * 7 + [0] * 3
    proportion = F(sum(votes), len(votes))
    z = log(proportion / (1 - proportion))
    assert isclose(logistic(z) - proportion, 0, abs_tol=1e-12)
    assert loss(10) > loss(20) > 0
    report('PO-E09 stationary logit', z, log(F(7, 3)))
    preferences = [(F(1, 2), F(4, 5)), (F(1, 5), F(1, 2))]
    scores = [sum(row) / len(row) for row in preferences]
    report('PO-E10 scores and h', (*scores, (scores[0] - scores[1]) / F(1, 2)), (F(13, 20), F(7, 20), F(3, 5)))
    wins, totals = [9, 1], [10, 5]
    assert {'甲'} & {'甲', '乙'} == {'甲'}
    report('PO-E11 micro and macro', (F(sum(wins), sum(totals)), sum(F(w, t) for w, t in zip(wins, totals)) / 2), (F(2, 3), F(11, 20)))
    strata = [F(w, 20) for w in (12, 18)]
    report('PO-E12 overall and strata difference', (sum(strata) / 2, strata[1] - strata[0]), (F(3, 4), F(3, 10)))


if __name__ == '__main__':
    main()
