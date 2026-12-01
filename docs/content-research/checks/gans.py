"""Recompute the lesson and GA-E01–GA-E12 on finite synthetic distributions."""

from collections import Counter
from fractions import Fraction as F
from math import exp, isclose, log


def check(label, value, expected):
    assert value == expected, (label, value, expected)
    print(f"{label}: {value}")


def check_close(label, value, expected, tolerance=1e-12):
    assert isclose(value, expected, rel_tol=0, abs_tol=tolerance), (label, value, expected)
    print(f"{label}: {value:.12f}")


def optimum(data, generated):
    return [p / (p + q) if p + q else None for p, q in zip(data, generated)]


def weighted_log(weight, probability):
    if not weight:
        return 0.0
    return weight * log(probability) if probability else -float("inf")


def value(data, generated, discriminator):
    return sum(weighted_log(p, d) + weighted_log(q, 1 - d)
               for p, q, d in zip(data, generated, discriminator))


def kl(distribution, mixture):
    return sum(p * log(p / m) for p, m in zip(distribution, mixture) if p)


def jensen_shannon(data, generated):
    mixture = [(p + q) / 2 for p, q in zip(data, generated)]
    return (kl(data, mixture) + kl(generated, mixture)) / 2


def sigmoid(t):
    return 1 / (1 + exp(-t))


def softmax(logits):
    largest = max(logits)
    weights = [exp(item - largest) for item in logits]
    norm = sum(weights)
    return [item / norm for item in weights]


def generator_gradient(probabilities, costs):
    loss = sum(q * cost for q, cost in zip(probabilities, costs))
    return loss, [q * (cost - loss) for q, cost in zip(probabilities, costs)]


def total_variation(data, generated):
    return sum(abs(p - q) for p, q in zip(data, generated)) / 2


def coverage(probabilities):
    return F(sum(p > 0 for p in probabilities), len(probabilities))


def categorical_run(reference, logits, step_size, update_count):
    rows = []
    for step in range(update_count + 1):
        generated = softmax(logits)
        assert isclose(sum(generated), 1.0, abs_tol=1e-12)
        discriminator = optimum(reference, generated)
        fixed_costs = [-log(d) for d in discriminator]
        loss, gradient = generator_gradient(generated, fixed_costs)
        rows.append((generated, discriminator, loss, total_variation(reference, generated)))
        if step < update_count:
            logits = [a - step_size * gradient_part for a, gradient_part in zip(logits, gradient)]
    return rows


def main():
    data = (F(1, 4), F(1, 2), F(1, 4))
    generated = (F(1, 2), F(1, 2), F(0))
    best = optimum(data, generated)
    check("lesson D scores", best, [F(1, 3), F(1, 2), 1])
    best_value = value(data, generated, best)
    constant_value = value(data, generated, (F(1, 2),) * 3)
    check_close("lesson V", best_value, -1.170532806781055)
    check_close("lesson constant V", constant_value, -log(4))
    check_close("lesson improvement", best_value - constant_value, 0.215761554338836)
    check_close("lesson JS cross-check", -log(4) + 2 * jensen_shannon(data, generated),
                best_value)
    assert all(value(data, generated, candidate) <= best_value + 1e-12
               for candidate in ((F(1, 4), F(1, 2), 1), (F(1, 3), F(1, 2), F(99, 100))))

    outputs = "AABACBCA"
    occurrences = Counter(outputs)
    frequencies = [F(occurrences[label], len(outputs)) for label in "ABC"]
    check("GA-E01 counts, probabilities, sum",
          ([occurrences[label] for label in "ABC"], frequencies, sum(frequencies)),
          ([4, 2, 2], [F(1, 2), F(1, 4), F(1, 4)], 1))

    correct_probabilities = (F(8, 10), F(6, 10), 1 - F(3, 10), 1 - F(4, 10))
    aggregate = sum(log(item) for item in correct_probabilities)
    check_close("GA-E02 BCE", -aggregate / 4, 0.4003674356962309)
    check_close("GA-E02 grouped V", aggregate / 2, -0.8007348713924618)

    best = optimum((F(2, 5), F(2, 5), F(1, 5), 0), (F(1, 5), 0, F(4, 5), 0))
    check("GA-E03 optimal scores, missing case", best, [F(2, 3), 1, F(1, 5), None])

    disjoint_p, disjoint_q = (1, 0), (0, 1)
    matched = (F(1, 4), F(3, 4))
    check("GA-E04 disjoint and matched discriminator",
          (optimum(disjoint_p, disjoint_q), optimum(matched, matched)), ([1, 0], [F(1, 2)] * 2))
    check_close("GA-E04 disjoint value", value(disjoint_p, disjoint_q, (1, 0)), 0.0)
    check_close("GA-E04 disjoint JS", jensen_shannon(disjoint_p, disjoint_q), log(2))
    check_close("GA-E04 matched value", value(matched, matched, (F(1, 2),) * 2), -log(4))
    check_close("GA-E04 matched JS", jensen_shannon(matched, matched), 0.0)

    score = F(1, 5)
    gradients = (-score, score - 1)
    check("GA-E05 gradients and magnitude ratio",
          (gradients, abs(gradients[1] / gradients[0])), ((F(-1, 5), F(-4, 5)), 4))
    logit = log(score / (1 - score))
    epsilon = 1e-5
    losses = (lambda t: log(1 - sigmoid(t)), lambda t: -log(sigmoid(t)))
    for loss, gradient in zip(losses, gradients):
        difference = (loss(logit + epsilon) - loss(logit - epsilon)) / (2 * epsilon)
        assert isclose(difference, float(gradient), rel_tol=0, abs_tol=1e-8)

    weight, generated_value = 0, -1
    original_generator = generated_value
    grad_d = ((sigmoid(weight) - 1) + sigmoid(weight * generated_value) * generated_value) / 2
    weight -= 0.2 * grad_d
    check("GA-E06 D-step derivative, G unchanged", (grad_d, generated_value), (-0.5, original_generator))
    check_close("GA-E06 D-step weight", weight, 0.1)
    frozen_weight = weight
    grad_g = weight * (sigmoid(weight * generated_value) - 1)
    generated_value -= 0.4 * grad_g
    assert weight == frozen_weight
    check_close("GA-E06 G-step output", generated_value, -0.9790008325008424)

    step = F(1, 2)
    moves = [(F(1), F(2))]
    for _ in range(2):
        u, v = moves[-1]
        moves.append((u - step * v, v + step * u))
    squared = [u * u + v * v for u, v in moves]
    check("GA-E07 moves, squared distances, ratio",
          (moves, squared, squared[-1] / squared[-2]),
          ([(1, 2), (0, F(5, 2)), (F(-5, 4), F(5, 2))], [5, F(25, 4), F(125, 16)],
           F(5, 4)))

    reference = (F(1, 3),) * 3
    distributions = ((1, 0, 0), (F(1, 2), F(1, 4), F(1, 4)))
    check("GA-E08 valid, coverage, TV",
          [(sum(run), coverage(run), total_variation(reference, run)) for run in distributions],
          [(1, F(1, 3), F(2, 3)), (1, 1, F(1, 6))])

    not_seen = F(9, 10)
    minimum_n = next(n for n in range(50) if not_seen**n <= F(1, 20))
    check_close("GA-E09 zero at n=12", not_seen**12, 0.282429536481)
    check_close("GA-E09 zero at n=28", not_seen**28, 0.0523347633027361)
    check_close("GA-E09 zero at n=29", not_seen**29, 0.0471012869724625)
    check("GA-E09 minimum n", minimum_n, 29)

    logits = [0.0, log(2), 0.0]
    probabilities = softmax(logits)
    costs = [-log(item) for item in (F(1, 2), F(1, 4), F(1, 8))]
    loss, gradient = generator_gradient(probabilities, costs)
    check("GA-E10 probabilities", probabilities, [0.25, 0.5, 0.25])
    check_close("GA-E10 fixed-D loss", loss, 2 * log(2))
    print(f"GA-E10 gradients: {gradient}")
    numeric = []
    for index in range(len(logits)):
        plus, minus = logits.copy(), logits.copy()
        plus[index] += epsilon
        minus[index] -= epsilon
        high, _ = generator_gradient(softmax(plus), costs)
        low, _ = generator_gradient(softmax(minus), costs)
        numeric.append((high - low) / (2 * epsilon))
    for analytic, expected in zip(gradient, (-log(2) / 4, 0, log(2) / 4)):
        assert isclose(analytic, expected, rel_tol=0, abs_tol=1e-12)
    maximum_error = max(abs(observed - expected) for observed, expected in zip(numeric, gradient))
    assert maximum_error < 1e-8
    assert abs(sum(gradient)) < 1e-12
    print(f"GA-E10 maximum central-difference error: {maximum_error:.3e}")

    experiments = (((8, 4, 0), (1, 6, 5)), ((5, 5, 2), (4, 4, 4)))
    comparisons = []
    for sample_rows in experiments:
        converted = [[F(count, sum(row)) for count in row] for row in sample_rows]
        tvs = [total_variation(reference, row) for row in converted]
        comparisons.append((tvs, [coverage(row) for row in converted], sum(tvs) / len(tvs)))
    check("GA-E11 rows (TVs, coverages, mean TV)",
          comparisons,
          [([F(1, 3), F(1, 4)], [F(2, 3), 1], F(7, 24)),
           ([F(1, 6), 0], [1, 1], F(1, 12))])

    histories = categorical_run(reference, [log(2), 0.0, 0.0], 1, 2)
    target_probabilities = ((0.5, 0.25, 0.25), (0.466611, 0.266694, 0.266694),
                            (0.440013, 0.279994, 0.279994))
    target_tv = (0.166667, 0.133278, 0.106680)
    for index, (probabilities, discriminator, loss, tv) in enumerate(histories):
        assert all(isclose(observed, expected, rel_tol=0, abs_tol=5.1e-7)
                   for observed, expected in zip(probabilities, target_probabilities[index]))
        assert isclose(tv, target_tv[index], rel_tol=0, abs_tol=5.1e-7)
        print(f"GA-E12 t={index}: q={probabilities}, D={discriminator}, L={loss:0.9f}, TV={tv:0.9f}")
    assert all(isclose(observed, expected, abs_tol=1e-12)
               for observed, expected in zip(histories[0][1], (F(2, 5), F(4, 7), F(4, 7))))
    frozen = categorical_run(reference, [log(2), 0.0, 0.0], 0, 2)
    matched_history = categorical_run(reference, [0.0, 0.0, 0.0], 1, 2)
    assert all(row == frozen[0] for row in frozen)
    assert all(row[3] < 1e-12 for row in matched_history)
    check_close("GA-E12 extension zero-step TV", frozen[2][3], 1 / 6)
    check_close("GA-E12 extension matched TV", matched_history[2][3], 0)


if __name__ == "__main__":
    main()
