"""Recompute the probability lesson, exercises, and fixed-seed model comparison."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, exp, fsum, inf, isclose, log, log1p, prod
from random import Random


def p_bit(bit, rate):
    return rate if bit else 1 - rate


def iid_sequence_probability(outcomes, rate):
    return prod(p_bit(outcome, rate) for outcome in outcomes)


def shared_probability(outcomes, components):
    return sum(weight * iid_sequence_probability(outcomes, rate) for weight, rate in components)


def condition_on_first_positive(components):
    evidence = shared_probability((1,), components)
    return tuple((weight * rate / evidence, rate) for weight, rate in components)


def pair_moments(components):
    joint = {xs: shared_probability(xs, components) for xs in product((0, 1), repeat=2)}
    first_mean = sum(xs[0] * p for xs, p in joint.items())
    second_mean = sum(xs[1] * p for xs, p in joint.items())
    cov = sum((xs[0] - first_mean) * (xs[1] - second_mean) * p for xs, p in joint.items())
    return first_mean, joint[1, 1], cov


lesson_components = ((Q(3, 4), Q(1, 4)), (Q(1, 4), Q(3, 4)))
lesson_mean, lesson_joint, lesson_covariance = pair_moments(lesson_components)
updated_components = condition_on_first_positive(lesson_components)
prediction = shared_probability((1,), updated_components)
assert (lesson_mean, lesson_joint, lesson_covariance) == (Q(3, 8), Q(3, 16), Q(3, 64))
assert updated_components[1][0] == prediction == lesson_joint / lesson_mean == Q(1, 2)
assert lesson_mean**2 == Q(9, 64)
grid_for_proof = [Q(i, 4) for i in range(5)]
for pi, q0, q1 in product(grid_for_proof, repeat=3):
    components = ((1 - pi, q0), (pi, q1))
    _, _, covariance = pair_moments(components)
    assert covariance == pi * (1 - pi) * (q1 - q0)**2
print(f"Lesson: single {lesson_mean}, pair {lesson_joint}, covariance {lesson_covariance}, update and prediction {prediction}; 125 grid triples agree")


candidates = (Q(1, 2), Q(3, 4))
ordered = [iid_sequence_probability((1, 0, 1, 1), rate) for rate in candidates]
assert ordered == [Q(1, 16), Q(27, 256)] and ordered[1] / ordered[0] == Q(27, 16)
print(f"PM-E01: ordered likelihoods {ordered}; ratio {ordered[1] / ordered[0]}")


length_four = list(product((0, 1), repeat=4))
count_three = [xs for xs in length_four if sum(xs) == 3]
aggregated = [sum(iid_sequence_probability(xs, rate) for xs in count_three) for rate in candidates]
assert len(count_three) == 4 and aggregated == [Q(1, 4), Q(27, 64)]
assert aggregated[1] / aggregated[0] == ordered[1] / ordered[0]
print(f"PM-E02: four sequences; likelihoods {aggregated}; unchanged ratio {aggregated[1] / aggregated[0]}")


feature_model = ((Q(2, 3), Q(1, 4), Q(1, 4)), (Q(1, 3), Q(3, 4), Q(1, 2)))
positive_contributions = [weight * p_a * p_b for weight, p_a, p_b in feature_model]
joint_features = sum(positive_contributions)
marginal_a = sum(weight * p_a for weight, p_a, _ in feature_model)
marginal_b = sum(weight * p_b for weight, _, p_b in feature_model)
state1_given_positive = positive_contributions[1] / joint_features
assert positive_contributions == [Q(1, 24), Q(1, 8)] and joint_features == Q(1, 6)
assert state1_given_positive == Q(3, 4)
assert (marginal_a, marginal_b, marginal_a * marginal_b) == (Q(5, 12), Q(1, 3), Q(5, 36))
print(f"PM-E03: pair {joint_features}, state posterior {state1_given_positive}, marginals {marginal_a}, {marginal_b}")


group_components = ((Q(2, 3), Q(0)), (Q(1, 3), Q(3, 4)))
one_positive = shared_probability((1,), group_components)
shared_both = shared_probability((1, 1), group_components)
shared_any = 1 - shared_probability((0, 0), group_components)
private_both = one_positive**2
private_any = 1 - (1 - one_positive)**2
assert (one_positive, shared_both, shared_any, private_both, private_any) == (Q(1, 4), Q(3, 16), Q(5, 16), Q(1, 16), Q(7, 16))
print(f"PM-E04: shared (both, any) {(shared_both, shared_any)}; independent {(private_both, private_any)}")


missing_components = ((Q(1, 2), Q(1, 5)), (Q(1, 2), Q(4, 5)))
completions = [shared_probability((1, bit), missing_components) for bit in (0, 1)]
assert completions == [Q(4, 25), Q(17, 50)]
assert sum(completions) == shared_probability((1,), missing_components) == Q(1, 2)
print(f"PM-E05: completions {completions}, observed likelihood {sum(completions)}")


def mixture_count_pmf(n, components):
    return tuple(
        sum(weight * comb(n, k) * rate**k * (1 - rate)**(n - k) for weight, rate in components)
        for k in range(n + 1)
    )


count_components = ((Q(1, 4), Q(0)), (Q(3, 4), Q(2, 3)))
single_component = ((Q(1), Q(1, 2)),)
alternatives = [mixture_count_pmf(2, components) for components in (count_components, single_component)]
assert alternatives == [(Q(1, 3),) * 3, (Q(1, 4), Q(1, 2), Q(1, 4))]
for pmf, components in zip(alternatives, (count_components, single_component), strict=True):
    by_ordered_cases = [Q(0)] * 3
    for outcomes in product((0, 1), repeat=2):
        by_ordered_cases[sum(outcomes)] += shared_probability(outcomes, components)
    assert tuple(by_ordered_cases) == pmf
    assert sum(pmf) == 1 and sum(i * p for i, p in enumerate(pmf)) == 1
print(f"PM-E06: normalized PMFs {alternatives}, both means 1")


def logsumexp(values):
    peak = max(values, default=-inf)
    if peak in (-inf, inf):
        return peak
    return peak + log(fsum(exp(value - peak) for value in values))


a, b = -1000, -1002
stable = logsumexp((a, b))
assert exp(a) == exp(b) == 0
assert isclose(stable, a + log1p(exp(-2)), rel_tol=0, abs_tol=1e-13)
assert stable == logsumexp((b, a))
assert isclose(stable + 100, logsumexp((a + 100, b + 100)), rel_tol=0, abs_tol=1e-13)
assert logsumexp((-inf, -inf)) == -inf
print(f"PM-E07: underflow in direct calculation, stable value {stable:.12f}")


model_a = ((Q(1), Q(1, 2)),)
model_b = ((Q(1, 2), Q(1, 4)), (Q(1, 2), Q(3, 4)))
assert shared_probability((1,), model_a) == shared_probability((1,), model_b) == Q(1, 2)
for outcome in (0, 1):
    assert shared_probability((outcome,), model_a) == shared_probability((outcome,), model_b)
for outcomes in product((0, 1), repeat=2):
    assert shared_probability(outcomes, model_b) == shared_probability(outcomes, tuple(reversed(model_b)))
pair_a, pair_b = (shared_probability((1, 1), components) for components in (model_a, model_b))
assert (pair_a, pair_b) == (Q(1, 4), Q(5, 16))
print(f"PM-E08: same one-record distribution; pair (1,1) probabilities A {pair_a}, B {pair_b}")


variance_components = ((Q(1, 2), Q(1, 10)), (Q(1, 2), Q(7, 10)))
mean = shared_probability((1,), variance_components)
within = sum(w * r * (1 - r) for w, r in variance_components)
between = sum(w * (r - mean)**2 for w, r in variance_components)
direct_variance = sum((bit - mean)**2 * shared_probability((bit,), variance_components) for bit in (0, 1))
assert (mean, within, between, direct_variance) == (Q(2, 5), Q(3, 20), Q(9, 100), Q(6, 25))
assert within + between == direct_variance
print(f"PM-E09: mean {mean}, total variance {direct_variance}, within {within}, between {between}")


def probability_scores(labels, forecasts):
    paired = list(zip(labels, forecasts, strict=True))
    brier = sum((p - y)**2 for y, p in paired) / len(paired)
    observed_probs = [p_bit(y, p) for y, p in paired]
    log_loss = fsum(-log(p) if p > 0 else inf for p in observed_probs) / len(paired)
    return brier, log_loss, prod(observed_probs)


truth = (1, 0, 1, 0)
predictions_a = (Q(4, 5), Q(1, 4), Q(7, 10), Q(2, 5))
predictions_b = (Q(1, 2),) * 4
scores_a, scores_b = (probability_scores(truth, forecasts) for forecasts in (predictions_a, predictions_b))
assert scores_a[0] == Q(141, 1600) and scores_a[2] == Q(63, 250)
assert scores_b[0] == Q(1, 4) and scores_b[2] == Q(1, 16)
assert isclose(scores_a[1], log(Q(250, 63)) / 4) and isclose(scores_b[1], log(2))
assert scores_a[0] < scores_b[0] and scores_a[1] < scores_b[1]
print(f"PM-E10: A Brier {scores_a[0]}, log loss {scores_a[1]:.12f}; B Brier {scores_b[0]}, log loss {scores_b[1]:.12f}")


def frequencies_nll(counts, group_probabilities):
    return -fsum(count * log(group_probabilities[values]) for values, count in counts.items()) / sum(counts.values())


pairs = tuple(product((0, 1), repeat=2))
heldout = dict(zip(pairs, (13, 7, 7, 13), strict=True))
expected_model_a = dict.fromkeys(pairs, Q(1, 4))
expected_model_b = {pair: shared_probability(pair, model_b) for pair in pairs}
assert tuple(expected_model_b.values()) == (Q(5, 16), Q(3, 16), Q(3, 16), Q(5, 16))
loss_a = frequencies_nll(heldout, expected_model_a)
loss_b = frequencies_nll(heldout, expected_model_b)
assert isclose(loss_a, log(4))
assert isclose(loss_a - loss_b, (26 * log(Q(5, 4)) + 14 * log(Q(3, 4))) / 40)
assert 5**26 * 3**14 > 4**40 and loss_b < loss_a
print(f"PM-E11: held-out group loss A {loss_a:.12f}, B {loss_b:.12f}; reduction {loss_a - loss_b:.12f}")


bins = [(10, Q(1, 5), 4), (10, Q(4, 5), 6)]
total = sum(count for count, _, _ in bins)
overall_prediction = sum(count * prediction for count, prediction, _ in bins) / total
overall_observed = Q(sum(positives for _, _, positives in bins), total)
bin_differences = [prediction - Q(positives, count) for count, prediction, positives in bins]
assert total == 20 and overall_prediction == overall_observed == Q(1, 2)
assert bin_differences == [Q(-1, 5), Q(1, 5)]
print(f"PM-E12: equal overall rates {overall_prediction}, predicted minus observed per bin {bin_differences}")


def sample_groups(seed, use_shared_state):
    rng = Random(seed)
    records = []
    for _ in range(200):
        if use_shared_state:
            rate = 0.8 if rng.random() < 0.5 else 0.2
            records.append(tuple(int(rng.random() < rate) for _ in range(2)))
        else:
            rates = (0.8 if rng.random() < 0.5 else 0.2 for _ in range(2))
            records.append(tuple(int(rng.random() < rate) for rate in rates))
    return records


def nll_for_components(counts, components, outcomes=pairs):
    probabilities = {outcome: shared_probability(outcome, components) for outcome in outcomes}
    assert sum(probabilities.values()) == 1
    return frequencies_nll(counts, probabilities)


grid = [Q(i, 10) for i in range(1, 10)]
model_search_a = [((Q(1), rate),) for rate in grid]
model_search_b = [((1 - pi, q0), (pi, q1)) for q0, q1 in combinations(grid, 2) for pi in grid]
for seed, use_shared_state in ((29, True), (37, False)):
    groups = sample_groups(seed, use_shared_state)
    train_ids, test_ids = range(150), range(150, 200)
    assert set(train_ids).isdisjoint(test_ids) and len(groups) == len(train_ids) + len(test_ids) == 200
    train = Counter(groups[i] for i in train_ids)
    test = Counter(groups[i] for i in test_ids)
    fitted = [min(models, key=lambda model: nll_for_components(train, model)) for models in (model_search_a, model_search_b)]
    test_nll = [nll_for_components(test, model) for model in fitted]
    first_only = Counter(groups[i][:1] for i in test_ids)
    first_nll = [nll_for_components(first_only, model, ((0,), (1,))) for model in fitted]
    print(f"Project seed {seed}, shared={use_shared_state}: test frequencies {[test[pair] for pair in pairs]}, pair NLL {test_nll}, first-only NLL {first_nll}")
