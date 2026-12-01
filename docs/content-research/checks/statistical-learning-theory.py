"""Recompute the finite-class example and all twelve exercise fixtures."""

from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, exp, isclose, log, sqrt


def radius(candidate_count, sample_count, delta):
    return sqrt(log(2 * candidate_count / float(delta)) / (2 * sample_count))


def empirical_minimizer(labels, candidates, delta):
    if not labels or not candidates:
        raise ValueError("labels and candidates must be nonempty")
    if any(len(prediction) != len(labels) for prediction in candidates.values()):
        raise ValueError("candidate predictions must have the same length as labels")
    losses = {
        name: F(sum(actual != predicted for actual, predicted in zip(labels, prediction)), len(labels))
        for name, prediction in candidates.items()
    }
    winner = min(losses, key=lambda name: (losses[name], name))
    return losses, winner, radius(len(candidates), len(labels), delta)


def weighted_error(actual, predicted, weights):
    return sum((weight for a, b, weight in zip(actual, predicted, weights) if a != b), F(0))


def restrictions(rules, indices):
    return {tuple(rule[i] for i in indices) for rule in rules}


def vc_dimension(rules):
    point_count = len(rules[0])
    return max(
        width
        for width in range(point_count + 1)
        if any(
            len(restrictions(rules, indices)) == 2**width
            for indices in combinations(range(point_count), width)
        )
    )


def main():
    labels = (0, 1, 0)
    candidates = [(0, 0, 0), (0, 1, 1), (1, 1, 0), (0, 0, 1)]
    distribution = (F(1, 2), F(1, 3), F(1, 6))
    counts = (54, 39, 7)
    weights = tuple(F(count, sum(counts)) for count in counts)
    population = [weighted_error(labels, h, distribution) for h in candidates]
    empirical = [weighted_error(labels, h, weights) for h in candidates]
    winner = min(range(len(candidates)), key=empirical.__getitem__)
    gap = max(abs(a - b) for a, b in zip(population, empirical))
    epsilon = radius(len(candidates), sum(counts), F(1, 20))
    assert population == [F(1, 3), F(1, 6), F(1, 2), F(1, 2)]
    assert empirical == [F(39, 100), F(7, 100), F(54, 100), F(46, 100)]
    assert winner == 1 and population[winner] - min(population) == 0
    assert gap == F(29, 300) < epsilon
    assert isclose(2 * len(candidates) * exp(-2 * sum(counts) * epsilon**2), 0.05)
    assert (round(float(gap), 4), round(epsilon, 4)) == (0.0967, 0.1593)
    assert (round(empirical[winner] + epsilon, 4), round(2 * epsilon, 4)) == (0.2293, 0.3186)
    print("Example: ERM=h2, gap=29/300, radius=0.1593, risk bound=0.2293, excess bound=0.3186")

    x_probabilities = (F(1, 6), F(1, 3), F(1, 2))
    conditional_label_probabilities = (F(1, 4), F(3, 4), F(1, 2))
    joint = [
        (x, y, p_x * (p_y if y else 1 - p_y))
        for x, (p_x, p_y) in enumerate(zip(x_probabilities, conditional_label_probabilities))
        for y in (0, 1)
    ]
    assert sum(mass for _, _, mass in joint) == 1
    true_risk = sum(mass for x, y, mass in joint if labels[x] != y)
    assert true_risk == F(1, 24) + F(1, 12) + F(1, 4) == F(3, 8)
    sample = ((0, 1), (1, 1), (2, 0), (2, 1), (1, 0))
    wrong = [i for i, (x, y) in enumerate(sample, 1) if labels[x] != y]
    empirical_risk = F(len(wrong), len(sample))
    assert wrong == [1, 4, 5]
    assert empirical_risk == F(3, 5) and empirical_risk - true_risk == F(9, 40)
    print("SLT-E01: population=3/8, empirical=3/5, signed difference=9/40")

    fair_samples = list(product((0, 1), repeat=6))
    deviations = [abs(F(sum(bits), 6) - F(1, 2)) for bits in fair_samples]
    strict = F(sum(deviation > F(1, 3) for deviation in deviations), len(fair_samples))
    weak = F(sum(deviation >= F(1, 3) for deviation in deviations), len(fair_samples))
    bound = 2 * exp(-2 * 6 * float(F(1, 3)) ** 2)
    assert strict == F(1, 32) and weak == F(7, 32)
    assert bound > weak and round(bound, 4) == 0.5272
    print("SLT-E02: exact strict tail=1/32, weak tail=7/32, Hoeffding=0.5272")

    for gamma, expected, approximation in [(0.1, 309, 308.6893), (0.05, 1235, 1234.7572)]:
        threshold = log(2 * 12 / 0.05) / (2 * gamma**2)
        assert ceil(threshold) == expected and round(threshold, 4) == approximation
        assert radius(12, expected, 0.05) <= gamma < radius(12, expected - 1, 0.05)
    print("SLT-E03: sufficient n=309 for gap 0.1, n=1235 for ERM excess 0.1")

    gamma, eta, best = F(7, 100), F(3, 100), F(20, 100)
    excess = 2 * gamma + eta
    assert excess == F(17, 100) and best + excess == F(37, 100)
    print("SLT-E04: approximate ERM excess <=0.17, population risk <=0.37")

    epsilon = 0.15
    threshold = log(9 / 0.1) / epsilon
    assert round(threshold, 4) == 29.9987 and ceil(threshold) == 30
    assert 9 * exp(-30 * epsilon) <= 0.1 < 9 * exp(-29 * epsilon)
    print("SLT-E05: realizable-case n=30 under the stated sufficient bound")

    overall = F(1, 5)
    small_best, small_picked = F(31, 100), F(33, 100)
    large_best, large_picked = F(25, 100), F(39, 100)
    small_terms = (small_best - overall, small_picked - small_best)
    large_terms = (large_best - overall, large_picked - large_best)
    assert small_terms == (F(11, 100), F(2, 100)) and sum(small_terms) == F(13, 100)
    assert large_terms == (F(5, 100), F(14, 100)) and sum(large_terms) == F(19, 100)
    assert large_terms[0] - small_terms[0] == F(-6, 100)
    assert large_terms[1] - small_terms[1] == F(12, 100)
    assert large_picked - small_picked == F(6, 100)
    print("SLT-E06: small approximation/estimation 0.11/0.02; large 0.05/0.14")

    points = (-5, 2, 8)
    threshold_rules = [tuple(int(x >= t) for x in points) for t in (*points, points[-1] + 1)]
    both_directions = set(threshold_rules + [tuple(1 - bit for bit in h) for h in threshold_rules])
    assert vc_dimension(tuple(both_directions)) == 2
    assert len(both_directions) == 6
    assert set(product((0, 1), repeat=3)) - both_directions == {(0, 1, 0), (1, 0, 1)}
    print("SLT-E07: VC=2, six three-point patterns; 010 and 101 are absent")

    points = (1, 2, 3, 4, 5)
    class_a = [tuple(int(x >= t) for x in points) for t in range(1, 7)]
    class_b = [tuple(map(int, pre + "00")) for pre in ("000", "100", "010", "110", "001", "101")]
    assert len(set(class_a)) == len(set(class_b)) == 6
    assert vc_dimension(class_a) == 1 and vc_dimension(class_b) == 2
    print("SLT-E08: classes of size 6 have VC dimensions 1 and 2")

    labels = (0, 1, 1, 0, 1)
    candidates = {
        "A": (0, 1, 0, 0, 0),
        "B": (1, 1, 1, 0, 1),
        "C": (0, 1, 1, 1, 1),
    }
    results, winner, epsilon = empirical_minimizer(labels, candidates, F(1, 5))
    assert results == {"A": F(2, 5), "B": F(1, 5), "C": F(1, 5)}
    assert winner == "B" and isclose(epsilon, 0.5832, rel_tol=1e-4)
    for malformed in [((), candidates), (labels, {}), (labels, {"A": (0,)})]:
        try:
            empirical_minimizer(*malformed, F(1, 5))
        except ValueError:
            continue
        raise AssertionError("malformed input accepted")
    print("SLT-E09: errors=(2/5, 1/5, 1/5), winner B, radius 0.5832, malformed inputs rejected")

    matrices = list(product((0, 1), repeat=9))
    preselected_count, training_winner_count, fresh_winner_count = 0, 0, 0
    zero_counts_by_column = [
        sum(not any(fresh[j::3]) for fresh in matrices) for j in range(3)
    ]
    assert zero_counts_by_column == [64, 64, 64]
    for bits in matrices:
        columns = [bits[j::3] for j in range(3)]
        losses = list(map(sum, columns))
        winner = min(range(3), key=losses.__getitem__)
        preselected_count += losses[0] == 0
        training_winner_count += losses[winner] == 0
        fresh_winner_count += zero_counts_by_column[winner]
    assert preselected_count == 64 and training_winner_count == 169
    assert F(preselected_count, len(matrices)) == F(1, 8)
    assert F(training_winner_count, len(matrices)) == F(169, 512) == 1 - F(7, 8) ** 3
    assert F(fresh_winner_count, len(matrices) ** 2) == F(1, 8)
    assert all(F(sum(bits[j] for bits in matrices), len(matrices)) == F(1, 2) for j in range(3))
    print("SLT-E10: fixed 1/8, same-data winner 169/512, independent test of winner 1/8")

    repeated_risks = tuple(F(sum([bit] * 100), 100) for bit in (0, 1))
    assert repeated_risks == (0, 1)
    assert all(abs(observed - F(1, 2)) == F(1, 2) > F(1, 4) for observed in repeated_risks)
    false_bound = 2 * exp(-2 * 100 * 0.25**2)
    assert isclose(false_bound, 7.4533e-6, rel_tol=1e-5)
    print("SLT-E11: copied observations have probability 1; wrong i.i.d. bound 7.4533e-6")

    sample_count, errors = 1000, 180
    p_hat = F(errors, sample_count)
    single = radius(1, sample_count, F(1, 20))
    multiple = radius(10, sample_count, F(1, 20))
    assert p_hat == F(18, 100)
    assert round(single, 5) == 0.04295 and round(multiple, 5) == 0.05473
    assert (round(p_hat - single, 5), round(p_hat + single, 5)) == (0.13705, 0.22295)
    print("SLT-E12: fixed-test interval [0.13705, 0.22295]; ten-candidate radius 0.05473")


if __name__ == "__main__":
    main()
