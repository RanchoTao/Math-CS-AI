"""Recompute robustness claims on synthetic examples using exact fractions where possible."""
from fractions import Fraction as F
from itertools import product
from math import isclose, sqrt
from statistics import NormalDist


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def score(weights, x, offset):
    return dot(weights, x)+offset


def signs_box(radius, dims):
    return product((-radius, radius), repeat=dims)


def label(num, *items):
    print(f'RB-E{num:02d}', *items)


def main():
    w, x, b = (2, -1), (2, 1), -1
    radius = F(1, 2)
    clean = score(w, x, b)
    minimum = min(score(w, tuple(v+d for v, d in zip(x, dx)), b) for dx in signs_box(radius, 2))
    infinity_limit = F(clean, sum(map(abs,w)))
    euclidean_limit = clean/sqrt(dot(w, w))
    assert (clean, minimum, infinity_limit) == (2, F(1, 2), F(2, 3))
    assert isclose(euclidean_limit, 2/sqrt(5))
    print('Example', clean, minimum, infinity_limit, euclidean_limit)

    risk = (F('0.1'), F('0.4'))
    r_train = dot(risk, (F('0.8'), F('0.2')))
    r_deploy = dot(risk, (F('0.4'), F('0.6')))
    assert (r_train, r_deploy, r_deploy-r_train, max(risk)) == (F('0.16'), F('0.28'), F('0.12'), F('0.4'))
    label(1, r_train, r_deploy, r_deploy-r_train, max(risk))

    training = F(3, 4), F(1, 4)
    deployment = training[::-1]
    pos = F(1, 5), F(3, 5)
    conditional_error = pos[0], 1-pos[1]
    ratio = tuple(d/t for d, t in zip(deployment, training))
    errs = dot(training, conditional_error), dot(deployment, conditional_error)
    estimate = sum(t*r*e for t, r, e in zip(training, ratio, conditional_error))
    prevalences = dot(training, pos), dot(deployment, pos)
    assert ratio == (F(1, 3), 3) and errs == (F(1, 4), F(7, 20)) and estimate == errs[-1]
    assert prevalences == (F(3, 10), F(1, 2))
    label(2, conditional_error, ratio, errs, estimate, prevalences)

    def normalized(x):
        return x[0]/F(2), 2*x[1]

    scale = (F(1, 2), 2)
    center, weights, b = (2, F(1, 4)), (3, -2), -F(4, 5)
    clean = score(weights, normalized(center), b)
    minima = min(score(weights, normalized(tuple(x+d for x, d in zip(center, dx))), b)
                 for dx in signs_box(F(1, 5), 2))
    dual = sum(abs(w*s) for w, s in zip(weights, scale))
    limit = clean/dual
    assert (clean, minima, dual, limit) == (F(6, 5), F(1, 10), F(11, 2), F(12, 55))
    label(3, normalized(center), clean, minima, limit)

    def f(x):
        return max(0, 2*x[0]-x[1])-F(1, 2)*max(0, x[0]+x[1])

    lipschitz = sum(map(abs, (2, -1))) + F(1, 2)*sum(map(abs, (1, 1)))
    center_score = f((1, 0))
    assert (lipschitz, center_score, center_score/lipschitz) == (4, F(3, 2), F(3, 8))
    bound = center_score-lipschitz*F('0.3')
    for dx, dy in product((F(k, 20) for k in range(-6, 7)), repeat=2):
        assert f((1+dx, dy)) >= bound == F('0.3')
    label(4, lipschitz, center_score, bound, center_score/lipschitz)

    margins = tuple(map(F, ('0.1', '0.4', '0.6', '0.8', '-0.2')))
    observed = (True, False, True, True, False)
    clean_rate = F(sum(m > 0 for m in margins), len(margins))
    certified = F(sum(m-F(1, 2) > 0 for m in margins), len(margins))
    tested = F(sum(observed), len(observed))
    assert (clean_rate, certified, tested) == (F(4, 5), F(2, 5), F(3, 5))
    label(5, clean_rate, certified, tested)

    a, b = (F(1, 10), F(9, 20)), (F(7, 20), F(3, 20))
    train_weights = F(9, 10), F(1, 10)
    linear_diff = tuple(x-y for x, y in zip(a, b))
    point = (b[1]-b[0])/(linear_diff[0]-linear_diff[1])

    def mix(lam):
        return tuple(lam*x+(1-lam)*y for x, y in zip(a, b))

    risks = [dot(train_weights, item) for item in (a,b)]
    assert point == F(4, 11) and mix(point) == (F(57, 220), F(57, 220))
    assert risks == [F(27, 200), F(33, 100)]
    assert all(max(mix(F(k, 44))) >= max(mix(point)) for k in range(45))
    label(6, point, max(mix(point)), risks)

    margin, epsilon, dual = F(4, 5), F(1, 5), 3
    hinge = lambda m: max(0, 1-m)
    interval = margin-epsilon*dual, margin+epsilon*dual
    assert interval[0] == F(1, 5) and hinge(margin) == F(1, 5) and hinge(interval[0]) == F(4, 5)
    label(7, interval[0], hinge(margin), hinge(interval[0]))

    gaussian, sigma = NormalDist(), 0.4
    exact_p = gaussian.cdf(1)
    exact = sigma*gaussian.inv_cdf(exact_p)
    estimated_lower = sigma*gaussian.inv_cdf(0.8)
    assert isclose(exact, 0.4) and round(estimated_lower, 6) == 0.336648
    label(8, exact_p, exact, estimated_lower)

    def constant(labels):
        return F(sum(labels), len(labels)+2)

    y1, y2 = (0, 0, 1, 1), (1, 0, 1, 1)
    constants = constant(y1), constant(y2)
    losses = tuple(abs(1-p) for p in constants)
    max_diff = abs(losses[0]-losses[1])
    assert constants == (F(1, 3), F(1, 2)) and losses == (F(2, 3), F(1, 2)) and max_diff == F(1, 6)
    for ys in product((0, 1), repeat=4):
        for k in range(len(ys)):
            altered = tuple(1-y if k==i else y for i,y in enumerate(ys))
            for test_label in (0, F(1, 2), 1):
                assert abs(abs(test_label-constant(ys))-abs(test_label-constant(altered))) <= max_diff
    label(9, constants, losses, max_diff)

    clean, corruptions = F(92, 100), [F(c, 100) for c in (88, 68, 85, 55)]
    mean, worst = sum(corruptions)/len(corruptions), min(corruptions)
    assert (mean, worst, clean-mean, clean-worst) == tuple(map(F, ('0.74','0.55','0.18','0.37')))
    label(10, clean, mean, worst, clean-mean, clean-worst)

    upper = [1-0.05**(1/n) for n in (20, 100)]
    assert [round(u, 6) for u in upper] == [0.139108, 0.029513]
    assert all(isclose((1-u)**n, 0.05) for u, n in zip(upper, (20, 100)))
    label(11, upper)

    lo, hi, offset = 0, 1, F(1, 5)
    limits = lo-hi+offset, hi-lo+offset
    values = [max(0, x)-max(0, x)+offset for x in [F(k, 10) for k in range(-10, 11)]]
    assert limits == (F(-4, 5), F(6, 5)) and set(values) == {F(1, 5)}
    label(12, limits, min(values), max(values))


if __name__ == '__main__':
    main()
