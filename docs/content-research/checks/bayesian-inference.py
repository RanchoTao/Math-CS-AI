"""Recompute conjugate, predictive, risk, and numerical examples."""

from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import product
from math import comb, exp, factorial, fsum, isclose


def check(label, actual, expected):
    assert actual == expected, f"{label}: {actual!r} != {expected!r}"
    print(f"{label}: {actual}")


def beta(a, b):
    """Beta integral for positive integer shapes."""
    if a < 1 or b < 1:
        raise ValueError("positive beta shapes are required")
    return Fraction(factorial(a - 1) * factorial(b - 1), factorial(a + b - 1))


def beta_integral_to(a, b, upper):
    """Expand (1-t)^(b-1) and integrate the resulting polynomial term by term."""
    return sum((-1)**k * comb(b - 1, k) * upper**(a + k) / (a + k) for k in range(b))


def beta_binomial(a, b, future):
    if future < 0:
        raise ValueError("future trial count cannot be negative")
    mass = beta(a, b)
    return [comb(future, count) * beta(a + count, b + future - count) / mass
            for count in range(future + 1)]


def normalized(weights):
    total = sum(weights)
    return total, [weight / total for weight in weights]


def posterior_shapes(prior, successes, failures):
    return prior[0] + successes, prior[1] + failures


def squared_risk(values, probabilities, chosen):
    return sum(weight * (value - chosen)**2 for value, weight in zip(values, probabilities))


def check_lesson():
    cases = 0
    for a, b, successes, failures in product(range(1, 7), range(1, 7), range(5), range(5)):
        u, v = posterior_shapes((a, b), successes, failures)
        integral = beta_integral_to(u, v, Fraction(1))
        assert integral == beta(u, v)
        mean = beta_integral_to(u + 1, v, Fraction(1)) / integral
        second = beta_integral_to(u + 2, v, Fraction(1)) / integral
        total = u + v
        assert mean == Fraction(u, total)
        assert second == Fraction(u * (u + 1), total * (total + 1))
        assert second - mean**2 == Fraction(u * v, total**2 * (total + 1))
        cases += 1
    check("lesson moment checks by exact polynomial integration", cases, 900)

    updated = posterior_shapes((2, 3), 3, 1)
    posterior_mass = beta(*updated)
    mean = beta(updated[0] + 1, updated[1]) / posterior_mass
    both = beta_binomial(*updated, 2)[-1]
    check("worked shapes, single, both, plug-in, and difference",
          (updated, mean, both, mean**2, both - mean**2),
          ((5, 4), Fraction(5, 9), Fraction(1, 3), Fraction(25, 81), Fraction(2, 81)))


def check_bayesian_updates():
    points = [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]
    prior = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    likelihood = [point * (1 - point) for point in points]
    products = [probability * value for probability, value in zip(prior, likelihood)]
    evidence, posterior = normalized(products)
    check("BI-E01 likelihood, unnormalized weights, evidence and posterior",
          (likelihood, products, evidence, posterior),
          ([Fraction(3, 16), Fraction(1, 4), Fraction(3, 16)],
           [Fraction(3, 32), Fraction(1, 12), Fraction(1, 32)], Fraction(5, 24),
           [Fraction(9, 20), Fraction(2, 5), Fraction(3, 20)]))
    total, same_posterior = normalized([2 * weight for weight in products])
    assert total == 2 * evidence and same_posterior == posterior

    evidence = 6 * beta_integral_to(4, 2, Fraction(1))
    coefficient = 6 / evidence
    lower = coefficient * beta_integral_to(4, 2, Fraction(1, 2))
    check("BI-E02 evidence, density coefficient, lower and upper probabilities",
          (evidence, coefficient, lower, 1 - lower),
          (Fraction(3, 10), 20, Fraction(3, 16), Fraction(13, 16)))

    first = posterior_shapes((3, 2), 1, 3)
    sequential = posterior_shapes(first, 2, 1)
    pooled = posterior_shapes((3, 2), 3, 4)
    check("BI-E03 first update, sequential and pooled", (first, sequential, pooled), ((4, 5), (6, 6), (6, 6)))

    forecast = beta_binomial(3, 2, 3)
    independently = [comb(3, k) * beta_integral_to(3 + k, 5 - k, Fraction(1)) / beta(3, 2)
                     for k in range(4)]
    assert forecast == independently
    check("BI-E04 forecast, unit mass, and mean",
          (forecast, sum(forecast), sum(k * probability for k, probability in enumerate(forecast))),
          ([Fraction(4, 35), Fraction(9, 35), Fraction(12, 35), Fraction(2, 7)], 1, Fraction(9, 5)))

    p = Fraction(1, 4)
    evidence_a = 3 * p**2 * (1 - p)
    evidence_b = beta_binomial(2, 2, 3)[2]
    _, posterior = normalized([evidence_a / 2, evidence_b / 2])
    _, ordered_posterior = normalized([evidence_a / 6, evidence_b / 6])
    assert posterior == ordered_posterior
    check("BI-E05 evidences and model weights",
          (evidence_a, evidence_b, posterior),
          (Fraction(9, 64), Fraction(3, 10), [Fraction(15, 47), Fraction(32, 47)]))

    mass = beta_integral_to(2, 1, Fraction(1)) - beta_integral_to(2, 1, Fraction(1, 2))
    fixed_interval_mass = mass / beta(2, 1)
    left_tail = Fraction(2, 16)  # Squared endpoint (sqrt(2)/4)^2.
    right_tail = 1 - Fraction(14, 16)
    check("BI-E06 interval mass and both equal tails",
          (fixed_interval_mass, left_tail, right_tail), (Fraction(3, 4), Fraction(1, 8), Fraction(1, 8)))


def check_losses_and_sensitivity():
    values = (1, 4, 6)
    weights = (Fraction(1, 4), Fraction(1, 2), Fraction(1, 4))
    mean = sum(weight * value for weight, value in zip(weights, values))
    second = sum(weight * value**2 for weight, value in zip(weights, values))
    variance = second - mean**2
    risks = [squared_risk(values, weights, action) for action in values]
    assert all(risk == variance + (action - mean)**2 for action, risk in zip(values, risks))
    assert squared_risk(values, weights, mean) == variance
    check("BI-E07 mean, second moment, variance and restricted losses",
          (mean, second, variance, risks),
          (Fraction(15, 4), Fraction(69, 4), Fraction(51, 16),
           [Fraction(43, 4), Fraction(13, 4), Fraction(33, 4)]))

    bad = Fraction(2, 7)
    risks = 2 * (1 - bad), 7 * bad
    threshold = Fraction(2, 2 + 7)
    assert 2 * (1 - threshold) == 7 * threshold and risks[0] < risks[1]
    check("BI-E08 threshold and risks for review and acceptance",
          (threshold, *risks), (Fraction(2, 9), Fraction(10, 7), Fraction(2)))

    batches = []
    for size, successes in ((4, 1), (40, 10)):
        updated = [posterior_shapes(prior, successes, size - successes) for prior in ((2, 2), (8, 8))]
        means = [Fraction(a, a + b) for a, b in updated]
        batches.append((*means, means[1] - means[0]))
    check("BI-E09 posterior means and differences", batches,
          [(Fraction(3, 8), Fraction(9, 20), Fraction(3, 40)),
           (Fraction(3, 11), Fraction(9, 28), Fraction(15, 308))])

    replicated = beta_binomial(2, 2, 4)
    plug_in = Fraction(1, 2)**4
    assert sum(replicated) == 1
    check("BI-E10 tails and plug-in extreme mass",
          (replicated[0], replicated[-1], replicated[0] + replicated[-1], 2 * plug_in),
          (Fraction(1, 7), Fraction(1, 7), Fraction(2, 7), Fraction(1, 8)))


def stable_log_normalize(log_weights):
    offset = max(log_weights)
    weights = [exp(item - offset) for item in log_weights]
    normalizer = fsum(weights)
    return [weight / normalizer for weight in weights]


def check_log_and_absolute_loss():
    logs = (-1000, -1001, -1003)
    naive = [exp(item) for item in logs]
    stable = stable_log_normalize(logs)
    assert all(value >= 0 for value in stable) and isclose(fsum(stable), 1.0, abs_tol=1e-15)
    assert stable == stable_log_normalize([item + 1200 for item in logs])
    with localcontext() as context:
        context.prec = 60
        raw = [Decimal(item).exp() for item in logs]
        reference = [value / sum(raw) for value in raw]
        assert all(abs(Decimal.from_float(float_value) - exact) < Decimal("1e-15")
                   for float_value, exact in zip(stable, reference))
    check("BI-E11 underflow and six-place stable probabilities",
          (naive, [round(value, 6) for value in stable]), ([0.0, 0.0, 0.0], [0.705385, 0.259496, 0.035119]))

    support = (0, 2, 8)
    weights = (Fraction(2, 5), Fraction(2, 5), Fraction(1, 5))

    def absolute_risk(action):
        return sum(weight * abs(action - value) for value, weight in zip(support, weights))

    segments = ((-2, -1), (0, 1), (3, 4), (9, 10))
    slopes = [(absolute_risk(right) - absolute_risk(left)) / (right - left) for left, right in segments]
    mean = sum(weight * value for value, weight in zip(support, weights))
    assert all(absolute_risk(action) > absolute_risk(2)
               for action in (Fraction(index, 20) for index in range(-40, 201)) if action != 2)
    check("BI-E12 piecewise risk slopes, optimal absolute risk and squared-loss action",
          (slopes, absolute_risk(2), mean),
          ([-1, Fraction(-1, 5), Fraction(3, 5), 1], 2, Fraction(12, 5)))


if __name__ == "__main__":
    check_lesson()
    check_bayesian_updates()
    check_losses_and_sensitivity()
    check_log_and_absolute_loss()
