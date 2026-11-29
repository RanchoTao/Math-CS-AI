"""Reproduce the lesson, exercises, and fixed-budget project with the standard library."""

from fractions import Fraction
from itertools import product
from math import isclose, sqrt
from random import Random
from statistics import pstdev


def mean(values):
    values = tuple(values)
    return sum(values) / len(values)


def variance(values):
    center = mean(values)
    return mean((value - center) ** 2 for value in values)


def adam_step(weights, first, second, step, gradients, rate, beta1, beta2, epsilon):
    next_step = step + 1
    next_first = tuple(beta1 * m + (1 - beta1) * g for m, g in zip(first, gradients, strict=True))
    next_second = tuple(beta2 * v + (1 - beta2) * g * g for v, g in zip(second, gradients, strict=True))
    corrected_first = tuple(m / (1 - beta1 ** next_step) for m in next_first)
    corrected_second = tuple(v / (1 - beta2 ** next_step) for v in next_second)
    next_weights = tuple(
        w - rate * m / (sqrt(v) + epsilon)
        for w, m, v in zip(weights, corrected_first, corrected_second, strict=True)
    )
    return next_weights, next_first, next_second, next_step, corrected_first, corrected_second


def assert_close(actual, expected):
    assert all(
        isclose(value, target, rel_tol=0, abs_tol=1e-12)
        for value, target in zip(actual, expected, strict=True)
    ), (actual, expected)


def check_lesson():
    gradients = tuple(map(Fraction, (-5, -1, 4, 6)))
    center = mean(gradients)
    deviations = tuple(value - center for value in gradients)
    assert center == 1 and deviations == (-6, -2, 3, 5)
    assert tuple(value ** 2 for value in deviations) == (36, 4, 9, 25)
    batch_means = [mean(pair) for pair in product(gradients, repeat=2)]
    assert len(batch_means) == 16 and mean(batch_means) == 1
    assert variance(gradients) == Fraction(37, 2)
    assert variance(batch_means) == Fraction(37, 4)
    assert mean((gradients[-1], gradients[-1])) == 6 and gradients[-1] - center == 5
    assert Fraction(batch_means.count(Fraction(6)), len(batch_means)) == Fraction(1, 16)
    assert isclose(sqrt(variance(batch_means) / variance(gradients)), 1 / sqrt(2))

    vectors = tuple(tuple(map(Fraction, pair)) for pair in ((1, 2), (-2, 3), (0, -4)))
    vector_center = tuple(mean(axis) for axis in zip(*vectors, strict=True))

    def squared_error(vector):
        return sum((value - target) ** 2 for value, target in zip(vector, vector_center, strict=True))

    two_sample_vectors = [tuple(mean(axis) for axis in zip(*pair, strict=True)) for pair in product(vectors, repeat=2)]
    assert tuple(mean(axis) for axis in zip(*two_sample_vectors, strict=True)) == vector_center
    assert mean(squared_error(vector) for vector in two_sample_vectors) * 2 == mean(map(squared_error, vectors))
    print("lesson: means 1 and 1; variances 37/2 and 37/4; double-six probability 1/16; vector identity verified")


def check_exercises():
    samples = ((1, 2), (2, 0), (-1, 3))
    start = Fraction(1)
    rate = Fraction(3, 14)
    gradients = tuple((start * x - y) * x for x, y in samples)
    assert gradients == (-1, 4, 4) and mean(gradients) == Fraction(7, 3)
    full_update = start - rate * mean(gradients)
    one_update = start - rate * gradients[0]
    assert (full_update, one_update) == (Fraction(1, 2), Fraction(17, 14))
    losses = tuple(mean((w * x - y) ** 2 / 2 for x, y in samples) for w in (start, full_update))
    assert losses == (Fraction(7, 2), Fraction(31, 12))
    print("MO-E01: gradients -1, 4, 4; steps 1/2 and 17/14; losses 7/2 and 31/12")

    gradients = tuple(map(Fraction, (-4, 2, 8)))
    probabilities = (Fraction(1, 2), Fraction(1, 3), Fraction(1, 6))
    direct = sum(g * p for g, p in zip(gradients, probabilities, strict=True))
    corrected = tuple(g / (len(gradients) * p) for g, p in zip(gradients, probabilities, strict=True))
    corrected_mean = sum(g * p for g, p in zip(corrected, probabilities, strict=True))
    assert corrected == (Fraction(-8, 3), 2, 16)
    assert direct == 0 and corrected_mean == mean(gradients) == 2
    print("MO-E02: direct mean 0; reweighted values -8/3, 2, 16; corrected mean 2")

    draws = tuple(map(Fraction, (-3, 5)))
    independent = [mean(pair) for pair in product(draws, repeat=2)]
    copied = [mean((draw, draw)) for draw in draws]
    assert mean(independent) == mean(copied) == 1
    assert independent == [-3, 1, 1, 5]
    assert variance(independent) == 8 and variance(copied) == variance(draws) == 16
    assert mean((draw - 1) * (draw - 1) for draw in draws) == 16
    print("MO-E03: both means 1; variance 8 with independent draws, 16 with copies")

    sgd = weighted = scale_matched = Fraction(2)
    velocity = weighted_velocity = Fraction(0)
    sgd_history, weighted_history, moments = [], [], []
    beta = rate = Fraction(1, 2)
    for g in (4, -2, -2):
        sgd -= rate * g
        sgd_history.append(sgd)
        weighted_velocity = beta * weighted_velocity + (1 - beta) * g
        weighted -= rate * weighted_velocity
        weighted_history.append(weighted)
        moments.append(weighted_velocity)
        velocity = beta * velocity + g
        scale_matched -= rate * (1 - beta) * velocity
        assert scale_matched == weighted
    assert sgd_history == [0, 1, 2] and weighted_history == [1, 1, Fraction(3, 2)]
    assert moments == [2, 0, -1]
    print("MO-E04: SGD 0, 1, 2; momentum 1, 1, 3/2; moments 2, 0, -1")

    weights, first, second, step = (1.0,), (0.0,), (0.0,), 0
    expected = ((Fraction(25, 31), 1.5, 4.5), (Fraction(19, 31), 2.25, 6.75))
    for index, (target, m, v) in enumerate(expected, start=1):
        weights, first, second, step, corrected_m, corrected_v = adam_step(
            weights, first, second, step, (3,), Fraction(1, 5), Fraction(1, 2), Fraction(1, 2), Fraction(1, 10)
        )
        assert step == index
        assert_close((weights[0], first[0], second[0], corrected_m[0], corrected_v[0]), (target, m, v, 3, 9))
        exact_update = Fraction(1, 5) * 3 / (3 + Fraction(1, 10))
        assert exact_update == Fraction(6, 31) and 1 - index * exact_update == target
    print("MO-E05: raw moments (3/2, 9/2), (9/4, 27/4); corrected (3, 9); weights 25/31, 19/31")

    weights = first = second = (0.0, 0.0)
    step = 0
    expected = ((-Fraction(2, 25), Fraction(1, 15)), (-Fraction(4, 75), Fraction(2, 15)))
    for index, gradient in enumerate(((2, -1), (-2, -1)), start=1):
        weights, first, second, step, corrected_m, corrected_v = adam_step(
            weights, first, second, step, gradient, 0.1, 0.5, 0.5, 0.5
        )
        assert step == index
        assert_close(weights, expected[index - 1])
        assert_close(corrected_m, ((2, -1), (-Fraction(2, 3), -1))[index - 1])
        assert_close(corrected_v, (4, 1))
    exact_correction = Fraction(1, 10) * Fraction(2, 3) / Fraction(5, 2)
    assert exact_correction == Fraction(2, 75) and expected[0][0] + exact_correction == expected[1][0]
    print("MO-E06: weights (-2/25, 1/15), (-4/75, 2/15); Adam moment corrections passed")

    def sampled_loss(w, sign):
        return (w + sign * 2) ** 2 / 2

    start = Fraction(0)
    next_w = tuple(start - Fraction(1, 4) * (start + sign * 2) for sign in (1, -1))
    assert next_w == (-Fraction(1, 2), Fraction(1, 2)) and mean(next_w) == 0
    assert (sampled_loss(start, 1), sampled_loss(next_w[0], 1)) == (2, Fraction(9, 8))
    all_losses = [mean(sampled_loss(w, sign) for sign in (1, -1)) for w in (start, next_w[0])]
    assert all_losses == [2, Fraction(17, 8)]
    print("MO-E07: sampled loss 2 -> 9/8; full loss 2 -> 17/8; mean updated parameter 0")

    def surface(x, y):
        return (x * x - 1) ** 2 + 2 * y * y

    def gradient(x, y):
        return 4 * x * (x * x - 1), 4 * y

    assert surface(0, 0) == 1 and gradient(0, 0) == (0, 0)
    delta = Fraction(1, 2)
    assert surface(delta, 0) == Fraction(9, 16) and surface(0, delta) == Fraction(3, 2)
    assert (12 * 0 * 0 - 4, 4) == (-4, 4)
    for exponent in range(1, 10):
        delta = Fraction(1, 2 ** exponent)
        assert surface(delta, 0) < 1 < surface(0, delta)
    print("MO-E08: gradient (0, 0), diagonal Hessian -4, 4; axis losses 9/16 and 3/2")

    expected = (
        ((Fraction(15, 16), 0), (Fraction(225, 256), 0)),
        ((Fraction(7, 8), -1), (Fraction(49, 64), 1)),
        ((Fraction(3, 4), -3), (Fraction(9, 16), 9)),
    )
    for rate, targets in zip((Fraction(1, 16), Fraction(1, 8), Fraction(1, 4)), expected, strict=True):
        x = y = Fraction(1)
        for target in targets:
            x, y = x - rate * x, y - rate * 16 * y
            assert (x, y) == target
    print("MO-E09: two-step trajectories matched for all three step sizes")

    for batch_size, count, decay, boundaries in ((3, 8, 12, (0, 4, 8)), (6, 4, 24, (0, 2, 4))):
        seen_per_update = tuple(range(batch_size, 25, batch_size))
        assert len(seen_per_update) == count and seen_per_update[3] == decay
        assert tuple(sum(seen <= checkpoint for seen in seen_per_update) for checkpoint in (0, 12, 24)) == boundaries
    print("MO-E10: 8 and 4 updates; decay events after 12 and 24 examples")

    parameter_steps = [Fraction(0)]
    for _ in range(2):
        current = parameter_steps[-1]
        parameter_steps.append(current - Fraction(1, 4) * 2 * (current - 2))
    assert parameter_steps == [0, 1, Fraction(3, 2)]
    training = [(w - 2) ** 2 for w in parameter_steps]
    validation = [(w + 1) ** 2 for w in parameter_steps]
    assert training == [4, 1, Fraction(1, 4)] and validation == [1, 4, Fraction(25, 4)]
    assert min(zip(validation, parameter_steps, strict=True)) == (1, 0)
    print("MO-E11: train 4, 1, 1/4; validation 1, 4, 25/4; choose initial checkpoint")

    gradients = tuple(map(Fraction, (2, -4, 1, 9, -3)))
    microbatches = (gradients[:2], gradients[2:])
    micro_means = tuple(map(mean, microbatches))
    assert micro_means == (-1, Fraction(7, 3))
    weighted = sum(sum(batch) for batch in microbatches) / sum(map(len, microbatches))
    unweighted = mean(micro_means)
    assert weighted == mean(gradients) == 1 and unweighted == Fraction(2, 3)
    assert (-weighted / 5, -unweighted / 5) == (-Fraction(1, 5), -Fraction(2, 15))
    print("MO-E12: weighted 1 vs unweighted 2/3; updated weights -1/5 and -2/15")


def train(optimizer, batch_size, rate, sampled_centers, centers):
    weight, momentum, first, second, step = 3.0, 0.0, (0.0,), (0.0,), 0
    curve = [(0, 0, mean((weight - value) ** 2 / 2 for value in centers))]
    for offset in range(0, len(sampled_centers), batch_size):
        end = offset + batch_size
        gradient = mean(weight - value for value in sampled_centers[offset:end])
        if optimizer == "SGD":
            weight -= rate * gradient
        elif optimizer == "Momentum":
            momentum = 0.5 * momentum + 0.5 * gradient
            weight -= rate * momentum
        else:
            assert optimizer == "Adam"
            weights, first, second, step, _, _ = adam_step(
                (weight,), first, second, step, (gradient,), rate, 0.5, 0.75, 0.1
            )
            weight = weights[0]
        if end % 12 == 0:
            curve.append((end, end // batch_size, mean((weight - value) ** 2 / 2 for value in centers)))
    return curve


def check_project():
    centers = tuple(map(Fraction, (-7, -4, 1, 6)))
    optimum = mean(centers)
    floor = mean((optimum - value) ** 2 / 2 for value in centers)
    assert optimum == -1 and floor == Fraction(49, 4)
    sampled = {}
    for seed in range(5):
        generator = Random(seed)
        sampled[seed] = tuple(centers[generator.randrange(len(centers))] for _ in range(48))
    for optimizer, batch_size in product(("SGD", "Momentum", "Adam"), (1, 4)):
        rates = (0.05, 0.1, 0.2)
        best_rate = min(rates, key=lambda rate: (
            mean(train(optimizer, batch_size, rate, sampled[seed], centers)[-1][2] for seed in (0, 1)),
            rate,
        ))
        endpoints = []
        for seed in (2, 3, 4):
            curve = train(optimizer, batch_size, best_rate, sampled[seed], centers)
            assert curve == train(optimizer, batch_size, best_rate, sampled[seed], centers)
            assert [(seen, updates) for seen, updates, _ in curve] == [(seen, seen // batch_size) for seen in range(0, 49, 12)]
            assert all(loss >= float(floor) - 1e-12 for _, _, loss in curve)
            endpoints.append(curve[-1][2])
        print(f"project: {optimizer} b={batch_size} eta={best_rate:g}; endpoint losses "
              f"{[round(loss, 6) for loss in endpoints]}; population std={pstdev(endpoints):.6f}")


if __name__ == "__main__":
    check_lesson()
    check_exercises()
    check_project()
    print("PASS: optimization-for-ml")
