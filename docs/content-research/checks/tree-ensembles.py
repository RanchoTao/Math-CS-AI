"""Recompute the worked examples and exercises using exact rational arithmetic."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random
from statistics import mean


def check(label, got, expected):
    if got != expected:
        raise AssertionError(f"{label}: expected {expected!r}; got {got!r}")
    print(f"{label}: {got}")


def split(xs, threshold, target):
    return tuple([y for x, y in zip(xs, target) if (x <= threshold) == left]
                 for left in (True, False))


def gini(labels):
    return 1 - sum(Q(count, len(labels)) ** 2 for count in Counter(labels).values())


def weighted_gini(leaves):
    return sum(len(leaf) * gini(leaf) for leaf in leaves) / Q(sum(map(len, leaves)))


def sse(labels, center):
    return sum((value - center) ** 2 for value in labels)


def majority(votes):
    if not votes:
        return None
    return min(Counter(votes).items(), key=lambda item: (-item[1], item[0]))[0]


def errors(actual, predicted):
    return Q(sum(a != b for a, b in zip(actual, predicted)), len(actual))


def boost_update(target, current, groups, learning_rate):
    residuals = [actual - fitted for actual, fitted in zip(target, current)]
    means = {group: mean([r for g, r in zip(groups, residuals) if g == group])
             for group in set(groups)}
    result = [old + learning_rate * means[g] for old, g in zip(current, groups)]
    return result, means


def loss(target, predicted):
    return sum((actual - fitted) ** 2 for actual, fitted in zip(target, predicted)) / Q(2)


def fit_regression_stump(xs, target):
    distinct = sorted(set(xs))
    if len(distinct) == 1:
        center = mean(target)
        return distinct[0], center, center
    thresholds = [(a + b) / Q(2) for a, b in zip(distinct, distinct[1:])]
    choices = []
    for threshold in thresholds:
        left, right = split(xs, threshold, target)
        m_left, m_right = mean(left), mean(right)
        choices.append((sse(left, m_left) + sse(right, m_right), threshold, m_left, m_right))
    _, threshold, m_left, m_right = min(choices)
    return threshold, m_left, m_right


def predict(stump, xs):
    threshold, left, right = stump
    return [left if x <= threshold else right for x in xs]


def main():
    target = [Q(1), Q(3), Q(7), Q(9)]
    initial = [mean(target)] * len(target)
    estimated, leaf_values = boost_update(target, initial, [0, 0, 1, 1], Q(1, 2))
    check("主例：叶值、预测、半平方和", (leaf_values, estimated, loss(target, initial), loss(target, estimated)),
          ({0: -3, 1: 3}, [Q(7, 2), Q(7, 2), Q(13, 2), Q(13, 2)], 20, Q(13, 2)))

    verified = 0
    partition = [0, 0, 1, 1]
    for targets in product(range(-2, 3), repeat=4):
        for rate in (Q(1, 4), Q(1, 2), Q(1)):
            shifted, values = boost_update(targets, [Q(0)] * 4, partition, rate)
            expect = rate * (2 - rate) * sum(values[g] ** 2 for g in partition) / 2
            assert loss(targets, [0] * 4) - loss(targets, shifted) == expect
            verified += 1
    check("推导：两叶损失下降复核组合", verified, 1875)

    xs = list(range(6))
    labels = [0, 0, 1, 0, 1, 1]
    scores = [(weighted_gini(split(xs, threshold, labels)), threshold)
              for threshold in (Q(3, 2), Q(5, 2))]
    best_score, best = min(scores)
    check("TE-E01：分裂分数、阈值、不纯度降幅",
          ([score for score, _ in scores], best, gini(labels) - best_score),
          ([Q(1, 4), Q(4, 9)], Q(3, 2), Q(1, 4)))
    leaf = [1, 1, 0, 1, 0]
    check("TE-E02：概率估计、多数、可分裂", (Q(sum(leaf), len(leaf)), majority(leaf), min(2, 3) >= 3),
          (Q(3, 5), 1, False))
    targets = list(map(Q, [1, 3, 7]))
    center = mean(targets)
    check("TE-E03：均值、最小平方和、中位数平方和", (center, sse(targets, center), sse(targets, 3)),
          (Q(11, 3), Q(56, 3), 20))
    category_stump = (best, *map(majority, split(xs, best, labels)))
    predicted = predict(category_stump, xs)
    check("TE-E04：训练预测、错误率、边界预测",
          (predicted, errors(labels, predicted), predict(category_stump, [-2, Q(3, 2), 6])),
          ([0, 0, 1, 1, 1, 1], Q(1, 6), [0, 0, 1]))

    draws = list(product(range(4), repeat=4))
    misses = sum(0 not in draw for draw in draws)
    check("TE-E05：袋外方案和概率", (len(draws), misses, Q(misses, len(draws))), (256, 81, Q(81, 256)))
    covariances = [[4 if i == j else Q(1, 4) * 4 for j in range(5)] for i in range(5)]
    check("TE-E06：等权平均方差、剩余协方差", (sum(map(sum, covariances)) / Q(25), covariances[0][1]),
          (Q(8, 5), 1))
    oob = [majority([vote for vote, unseen in zip(votes, mask) if unseen])
           for votes, mask in [([1, 0, 0, 1], [True, False, True, True]),
                               ([1, 1, 0, 1], [False] * 4)]]
    check("TE-E07：袋外预测与覆盖", (oob, Q(sum(value is not None for value in oob), len(oob))),
          ([1, None], Q(1, 2)))
    probabilities = [Q(value, 100) for value in [49, 49, 99]]
    votes = [int(p >= Q(1, 2)) for p in probabilities]
    pooled = mean(probabilities)
    check("TE-E08：硬投票、平均概率、软类", (votes, majority(votes), pooled, int(pooled >= Q(1, 2))),
          ([0, 0, 1], 0, Q(197, 300), 1))

    residuals = [-3, 1, 5]
    zeroes = [Q(0)] * 3
    old = loss(residuals, zeroes)
    damages = [loss(residuals, boost_update(residuals, zeroes, [0] * 3, eta)[0])
               for eta in (Q(1), Q(1, 2))]
    check("TE-E09：初损失、各轮损失以及降幅", (old, damages, [old - new for new in damages]),
          (Q(35, 2), [Q(16), Q(131, 8)], [Q(3, 2), Q(9, 8)]))
    residuals = [2, 4]
    zeroes = [Q(0)] * 2
    shifted, corrections = boost_update(residuals, zeroes, [0, 0], Q(3))
    after = [old_r - correction for old_r, correction in zip(residuals, shifted)]
    check("TE-E10：叶均值、残差、旧新损失和增量",
          (corrections[0], after, loss(residuals, zeroes), loss(residuals, shifted),
           loss(residuals, shifted) - loss(residuals, zeroes)),
          (3, [-7, -5], 10, 37, 27))
    targets = [Q(2), Q(8)]
    current = [mean(targets)] * 2
    first, _ = boost_update(targets, current, [0, 1], Q(1, 2))
    second, _ = boost_update(targets, first, [0, 1], Q(1, 2))
    mse = sum((y - fitted) ** 2 for y, fitted in zip(targets, second)) / len(targets)
    check("TE-E11：两轮预测及最终均方误差", (first, second, mse),
          ([Q(7, 2), Q(13, 2)], [Q(11, 4), Q(29, 4)], Q(9, 16)))
    error_rates = [Q(count, 20) for count in (3, 0, 4, 7)]
    selected_depth = min(zip(error_rates[2:], (1, 5)))[1]
    check("TE-E12：四个错误率、所选深度", (error_rates, selected_depth),
          ([Q(3, 20), Q(0), Q(1, 5), Q(7, 20)], 1))

    xs = [0, 1, 2, 3]
    labels = list(map(Q, [1, 3, 7, 9]))
    base = [mean(labels)] * len(labels)
    residuals = [actual - estimate for actual, estimate in zip(labels, base)]
    fitted = fit_regression_stump(xs, residuals)
    check("项目：搜索而非预设阈值，预测残差及阈值边界",
          (fitted, predict(fitted, xs), predict(fitted, [Q(3, 2)])),
          ((Q(3, 2), -3, 3), [-3, -3, 3, 3], [-3]))
    for seed in (5, 17):
        random = Random(seed)
        indices = [random.randrange(len(xs)) for _ in xs]
        assert len(indices) == len(xs) and all(0 <= i < len(xs) for i in indices)
        print(f"项目：种子 {seed} 的独立自助样本编号 {indices}")


if __name__ == "__main__":
    main()
