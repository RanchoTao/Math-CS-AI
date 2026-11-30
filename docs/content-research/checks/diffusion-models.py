"""Independently recompute the DDPM example and diffusion-model exercises."""
from fractions import Fraction as F
from math import isclose, isqrt, sqrt


def record(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def rational_sqrt(value):
    value = F(value)
    root = F(isqrt(value.numerator), isqrt(value.denominator))
    assert root**2 == value, value
    return root


def q_marginal(x0, epsilon, cumulative):
    return rational_sqrt(cumulative) * x0 + rational_sqrt(1 - cumulative) * epsilon


def clean_prediction(xt, predicted_noise, cumulative):
    return (xt - rational_sqrt(1 - cumulative) * predicted_noise) / rational_sqrt(cumulative)


def posterior(x0, xt, previous_cumulative, beta):
    alpha = 1 - beta
    m = rational_sqrt(previous_cumulative) * x0
    v = 1 - previous_cumulative
    if v == 0:
        return m, F(0)
    a = rational_sqrt(alpha)
    precision = 1 / v + alpha / beta
    linear = m / v + a * xt / beta
    return linear / precision, 1 / precision


def reverse_mean(xt, noise, alpha, cumulative):
    return (xt - (1 - alpha) / rational_sqrt(1 - cumulative) * noise) / rational_sqrt(alpha)


def metrics(samples):
    mode_set = {1, 3}
    return F(sum(x > 0 for x in samples), len(samples)), F(len(set(samples) & mode_set), len(mode_set))


beta1, beta2 = F(9, 25), F(7, 16)
c1, c2 = 1 - beta1, (1 - beta1) * (1 - beta2)
x0, epsilon = F(2), F(-1, 2)
xt = q_marginal(x0, epsilon, c2)
mean, variance = posterior(x0, xt, c1, beta2)
record("example cumulative, x2, posterior mean and variance", (c1, c2, xt, mean, variance), (F(16, 25), F(9, 25), F(4, 5), F(229, 160), F(63, 256)))
record("example posterior mean from noise direction", reverse_mean(xt, epsilon, 1 - beta2, c2), mean)
record("example Gaussian factors m, v, a", (rational_sqrt(c1) * x0, 1 - c1, rational_sqrt(1 - beta2)), (F(8, 5), F(9, 25), F(3, 4)))

b1, b2 = F(1, 5), F(1, 2)
coefficients_squared = ((1 - b1) * (1 - b2), b1 * (1 - b2), b2)
assert coefficients_squared == (F(2, 5), F(1, 10), F(1, 2))
mean_one = 3 * sqrt(coefficients_squared[0])
record("DF-E01 squared mean, summed noise variance", (9 * coefficients_squared[0], sum(coefficients_squared[1:])), (F(18, 5), F(3, 5)))
print("DF-E01 mean and original Gaussian coefficients:", mean_one, *(sqrt(c) for c in coefficients_squared))
schedules = [F(81, 100), F(1, 4)]
record("DF-E02 signal-to-noise ratios and variances", [(c / (1 - c), 1 - c) for c in schedules], [(F(81, 19), F(19, 100)), (F(1, 3), F(3, 4))])
guess = F(1, 4)
record("DF-E03 noise, squared loss, reconstructed x0", ((xt - rational_sqrt(c2) * x0) / rational_sqrt(1 - c2), (epsilon - guess)**2, clean_prediction(xt, guess, c2)), (F(-1, 2), F(9, 16), 1))
first = posterior(x0, F(1), F(1), beta1)
record("DF-E04 t=1 conditional point and t=2 precision", (first, 1 / variance), ((2, 0), F(256, 63)))
sample = float(mean) - 2 * sqrt(variance)
assert isclose(sample, 0.43909325835, abs_tol=1e-10)
print("DF-E05 fixed-z sample, conditional expectation, conditional variance:", sample, mean, variance)

weighted_targets = [(F(1, 4), -1), (F(3, 4), 1)]
optimum = sum(weight * value for weight, value in weighted_targets)
risk = sum(weight * (value - optimum)**2 for weight, value in weighted_targets)
record("DF-E06 noise-predictor optimum and minimum risk", (optimum, risk), (F(1, 2), F(3, 4)))

signal_loading, noise_loading = F(3, 5), F(4, 5)
var_xt = 4 * signal_loading**2 + noise_loading**2
coefficient = noise_loading / var_xt
record("DF-E07 variance, covariance, coefficient, conditional target", (var_xt, noise_loading, coefficient, coefficient * F(13, 5)), (F(52, 25), F(4, 5), F(5, 13), 1))
guess_x0 = clean_prediction(xt, guess, c2)
xs = q_marginal(guess_x0, guess, c1)
record("DF-E08 clean prediction, DDIM destination and clean recheck", (guess_x0, xs, clean_prediction(xs, guess, c1)), (1, F(19, 20), 1))

conditional, unconditional = F(1, 5), F(-1, 10)
guided = [unconditional + scale * (conditional - unconditional) for scale in (0, 1, 3)]
record("DF-E09 guided noise values", guided, [F(-1, 10), F(1, 5), F(4, 5)])

examples = [(2, F(-1, 2), F(9, 25)), (-1, F(1, 4), F(16, 25))]
predicted = [F(1, 4), F(0)]
values = [q_marginal(*item) for item in examples]
losses = [(item[1] - pred)**2 for item, pred in zip(examples, predicted)]
record("DF-E10 batch values, individual losses, mean loss", (values, losses, sum(losses) / len(losses)), ([F(4, 5), F(-13, 20)], [F(9, 16), F(1, 16)], F(5, 16)))

source = [-2, 2]
mean_x0 = F(sum(source), len(source))
var_x0 = sum((v - mean_x0)**2 for v in source) / len(source)
terminal_moments = [(mean_x0, c * var_x0 + 1 - c) for c in (F(1, 25), F(1, 4))]
record("DF-E11 terminal first and second moments", terminal_moments, [(0, F(28, 25)), (0, F(7, 4))])
record("DF-E12 fidelity and coverage", [metrics(batch) for batch in ([-3, 1, 1, 3], [1, 1, 1, 1])], [(F(3, 4), 1), (1, F(1, 2))])
