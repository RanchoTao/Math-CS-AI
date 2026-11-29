"""Exact checks for the state-estimation lesson using synthetic data only."""

from bisect import bisect_left
from fractions import Fraction as F
from itertools import accumulate


def check(name, actual, expected):
    assert actual == expected, f"{name}: got {actual!r}, expected {expected!r}"
    print(f"{name}: {actual}")


def predict(mean, variance, transition=1, offset=0, process_variance=0):
    return transition * mean + offset, transition**2 * variance + process_variance


def correct(mean, variance, observed, observation_variance, sensitivity=1, predicted_reading=None):
    if predicted_reading is None:
        predicted_reading = sensitivity * mean
    innovation = observed - predicted_reading
    innovation_variance = F(sensitivity**2 * variance + observation_variance)
    gain = variance * sensitivity / innovation_variance
    correction = mean + gain * innovation
    posterior_variance = variance - gain**2 * innovation_variance
    return correction, posterior_variance, innovation, innovation_variance, gain


def replay(readings, mean, variance, observation_variance, **dynamics):
    history = []
    for reading in readings:
        mean, variance = predict(mean, variance, **dynamics)
        if reading is not None:
            mean, variance, _, _, _ = correct(mean, variance, reading, observation_variance)
        history.append((mean, variance))
    return history


def check_lesson():
    mean, variance = predict(2, F(4, 9), transition=F(3, 2), offset=1, process_variance=1)
    check("lesson predicted mean and variance", (mean, variance), (4, 2))
    posterior = correct(mean, variance, 7, 2)
    check("lesson posterior mean, variance, innovation, innovation variance and gain",
          posterior, (F(11, 2), 1, 3, 4, F(1, 2)))
    prior_precision, measurement_precision = 1 / variance, F(1, 2)
    precision = prior_precision + measurement_precision
    check("lesson precision-sum cross-check",
          (prior_precision, measurement_precision, precision,
           (mean * prior_precision + 7 * measurement_precision) / precision, 1 / precision),
          (F(1, 2), F(1, 2), 1, F(11, 2), 1))
    for gain in (0, F(1, 10), F(1, 2), F(2, 3), 1):
        unfactored = (1 - gain) ** 2 * variance + gain**2 * 2
        completed_square = (variance + 2) * (gain - posterior[-1]) ** 2 + posterior[1]
        assert unfactored == completed_square
    check("lesson Joseph scalar versus subtractive variance",
          (1 - posterior[-1])**2 * variance + posterior[-1]**2 * 2, posterior[1])


def matrix_product(left, right):
    return [[sum(a * b for a, b in zip(row, column)) for column in zip(*right)]
            for row in left]


def check_linear_models():
    mean, variance = predict(F(3, 2), F(1, 2), transition=2, offset=-F(1, 2),
                             process_variance=F(3, 4))
    check("SE-E01 prediction, predicted reading and update",
          ((mean, variance), 2 * mean, correct(mean, variance, 4, 1, sensitivity=2)),
          ((F(5, 2), F(11, 4)), 5, (F(49, 24), F(11, 48), -1, 12, F(11, 24))))

    transition = [[1, 1], [0, 1]]
    last_covariance = [[3, 0], [0, 1]]
    process_covariance = [[F(1, 2), 0], [0, F(1, 4)]]
    propagated = matrix_product(matrix_product(transition, last_covariance), list(zip(*transition)))
    predicted_covariance = [[old + added for old, added in zip(row, noise)]
                            for row, noise in zip(propagated, process_covariance)]
    predicted_mean = [x for (x,) in matrix_product(transition, [[1], [2]])]
    observation = [[1, 0]]
    cross_covariance = [p for (p,) in matrix_product(predicted_covariance, list(zip(*observation)))]
    innovation_variance = matrix_product(observation, [[v] for v in cross_covariance])[0][0] + 2
    gain = [covariance / innovation_variance for covariance in cross_covariance]
    innovation = 1 - matrix_product(observation, [[x] for x in predicted_mean])[0][0]
    posterior_mean = [mean + weight * innovation for mean, weight in zip(predicted_mean, gain)]
    posterior_covariance = [[predicted_covariance[i][j] - a * innovation_variance * b
                             for j, b in enumerate(gain)] for i, a in enumerate(gain)]
    check("SE-E02 predicted mean and covariance",
          (predicted_mean, predicted_covariance), ([3, 2], [[F(9, 2), 1], [1, F(5, 4)]]))
    check("SE-E02 innovation, variance, gain, posterior mean and covariance",
          (innovation, innovation_variance, gain, posterior_mean, posterior_covariance),
          (-2, F(13, 2), [F(9, 13), F(2, 13)], [F(21, 13), F(22, 13)],
           [[F(18, 13), F(4, 13)], [F(4, 13), F(57, 52)]]))

    variants = []
    for process, measurement in ((1, 3), (4, 3), (1, 8)):
        mean, variance = predict(2, 1, process_variance=process)
        updated, uncertainty, innovation, _, gain = correct(mean, variance, 5, measurement)
        variants.append((variance, gain, updated, uncertainty, innovation))
    check("SE-E03 predicted variance, gain, mean, variance and innovation for all variants", variants,
          [(2, F(2, 5), F(16, 5), F(6, 5), 3), (5, F(5, 8), F(31, 8), F(15, 8), 3),
           (2, F(1, 5), F(13, 5), F(8, 5), 3)])

    readings = (None, None, 5)
    history = replay(readings, 0, 1, F(3, 2), offset=1, process_variance=F(1, 2))
    check("SE-E04 estimates with two missing readings and one observed reading",
          history, [(1, F(3, 2)), (2, 2), (F(17, 4), F(15, 16))])
    mean, variance = predict(*history[1], offset=1, process_variance=F(1, 2))
    check("SE-E04 final prediction and innovation quantities",
          ((mean, variance), correct(mean, variance, 5, F(3, 2))[2:]),
          ((3, F(5, 2)), (2, 4, F(5, 8))))
    assert replay((0,), 1, 1, 1) != replay((None,), 1, 1, 1)

    ratios = [F(residual**2, variance) for residual, variance in ((1, 4), (-4, 4), (3, 1))]
    check("SE-E05 normalized innovations and strict-threshold marks",
          (ratios, [ratio > 4 for ratio in ratios]), ([F(1, 4), 4, 9], [False, False, True]))

    m1, p1 = correct(0, 6, 2, 3)[:2]
    m2, p2 = correct(0, 6, 5, 6)[:2]
    left, right = correct(m1, p1, 5, 6)[:2], correct(m2, p2, 2, 3)[:2]
    precision, numerator = F(1, 6) + F(1, 3) + F(1, 6), F(2, 3) + F(5, 6)
    check("SE-E06 intermediate estimates, both finals, batch precision, weighted sum and batch result",
          ((m1, p1), (m2, p2), left, right, precision, numerator, (numerator / precision, 1 / precision)),
          ((F(4, 3), 2), (F(5, 2), 3), (F(9, 4), F(3, 2)), (F(9, 4), F(3, 2)),
           F(2, 3), F(3, 2), (F(9, 4), F(3, 2))))


def normalize(weights):
    total = sum(weights)
    return [weight / total for weight in weights], total


def weighted_moments(values, weights):
    mean = sum(x * w for x, w in zip(values, weights))
    variance = sum((x - mean)**2 * w for x, w in zip(values, weights))
    return mean, variance


def resample(values, weights, positions):
    cumulative = list(accumulate(weights))
    return [values[bisect_left(cumulative, u)] for u in positions]


def check_discrete_and_nonlinear():
    initial = [F(3, 4), F(1, 4)]
    transition = [[F(3, 4), F(1, 4)], [F(1, 4), F(3, 4)]]
    predicted = matrix_product([initial], transition)[0]
    scores = [p * likelihood for p, likelihood in zip(predicted, [F(1, 5), F(4, 5)])]
    posterior, evidence = normalize(scores)
    check("SE-E07 prediction, unnormalized likelihood shares, evidence and posterior",
          (predicted, scores, evidence, posterior),
          ([F(5, 8), F(3, 8)], [F(1, 8), F(3, 10)], F(17, 40), [F(5, 17), F(12, 17)]))

    values = [-1, 0, 2, 3]
    scores = [F(1, 4) * likelihood for likelihood in (F(1, 8), F(1, 8), F(1, 4), F(1, 2))]
    weights, total = normalize(scores)
    mean, _ = weighted_moments(values, weights)
    effective_size = 1 / sum(w * w for w in weights)
    cumulative = list(accumulate(weights))
    check("SE-E08 raw weights, normalization, weights, cumulative weights, mean and ESS",
          (scores, total, weights, cumulative, mean, effective_size, effective_size < 3),
          ([F(1, 32), F(1, 32), F(1, 16), F(1, 8)], F(1, 4),
           [F(1, 8), F(1, 8), F(1, 4), F(1, 2)], [F(1, 8), F(1, 4), F(1, 2), 1],
           F(15, 8), F(32, 11), True))
    uniform = [F(1, 4)] * len(values)
    for offset, expected_draw, expected_mean in ((F(1, 16), [-1, 2, 3, 3], F(7, 4)),
                                                 (F(3, 16), [0, 2, 3, 3], 2)):
        positions = [offset + F(j, len(values)) for j in range(len(values))]
        draw = resample(values, weights, positions)
        check(f"SE-E08 positions, resampling, equal-weight mean at offset {offset}",
              (draw, weighted_moments(draw, uniform)[0]), (expected_draw, expected_mean))
        print(f"  positions: {positions}")

    mean, variance = 2, 3
    sensitivity, predicted_reading = 2 * mean, mean**2
    updated = correct(mean, variance, 5, 4, sensitivity, predicted_reading)
    check("SE-E09 linearization point, h(point), derivative, and correction quantities",
          (mean, predicted_reading, sensitivity, updated),
          (2, 4, 4, (F(29, 13), F(3, 13), 1, 52, F(3, 13))))

    states = [-2, -1, 1, 2]
    prior = [F(1, 4)] * len(states)
    likelihood = [F(3, 4) if x**2 == 4 else F(1, 4) for x in states]
    scores = [p * l for p, l in zip(prior, likelihood)]
    posterior, evidence = normalize(scores)
    mean0, variance0 = weighted_moments(states, prior)
    mean1, variance1 = weighted_moments(states, posterior)
    extremes = sum(w for x, w in zip(states, posterior) if abs(x) == 2)
    ekf = correct(mean0, variance0, 4, 1, sensitivity=2 * mean0, predicted_reading=mean0**2)
    check("SE-E10 weights, evidence, posterior, prior/posterior moments, extremes, and EKF",
          (scores, evidence, posterior, (mean0, variance0), (mean1, variance1),
           extremes, ekf[0], ekf[1], ekf[-1]),
          ([F(3, 16), F(1, 16), F(1, 16), F(3, 16)], F(1, 2),
           [F(3, 8), F(1, 8), F(1, 8), F(3, 8)], (0, F(5, 2)), (0, F(13, 4)),
           F(3, 4), 0, F(5, 2), 0))


def check_diagnostics():
    readings = [2, -2, 2, -2]
    outputs = [[mean for mean, _ in replay(readings, 0, 1, measurement)] for measurement in (1, 4)]
    errors = [sum(m**2 for m in means) / len(means) for means in outputs]
    check("SE-E11 matched-reading posterior sequences and MSE", (outputs, errors),
          ([[1, 0, F(1, 2), 0], [F(2, 5), 0, F(2, 7), 0]],
           [F(5, 16), F(74, 1225)]))

    uncalibrated = replay([1, 1, 1], 0, 1, 1)
    calibrated = replay([reading - 1 for reading in (1, 1, 1)], 0, 1, 1)
    errors = uncalibrated[-1][0]**2, calibrated[-1][0]**2
    check("SE-E12 uncalibrated and calibrated sequences, last true squared errors",
          (uncalibrated, calibrated, errors),
          ([(F(1, 2), F(1, 2)), (F(2, 3), F(1, 3)), (F(3, 4), F(1, 4))],
           [(0, F(1, 2)), (0, F(1, 3)), (0, F(1, 4))], (F(9, 16), 0)))


def main():
    check_lesson()
    check_linear_models()
    check_discrete_and_nonlinear()
    check_diagnostics()


if __name__ == "__main__":
    main()
