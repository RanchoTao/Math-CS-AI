"""Recompute the experiment-design overview and original exercises."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import sqrt
from statistics import variance


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError(f"{label}: {actual!r} != {expected!r}")
    print(f"{label}: {actual!r}")


def mean(values):
    return F(sum(values), len(values))


def correctness(predictions, labels):
    return tuple(int(prediction == label) for prediction, label in zip(
        predictions, labels, strict=True,
    ))


def threshold_predict(xs, threshold):
    return tuple(int(x >= threshold) for x in xs)


def majority(values):
    count = Counter(values)
    return min(count, key=lambda label: (-count[label], label))


def score_selection(num_candidates):
    """Enumerate independent Bernoulli observations for selection and new data."""
    scores = list(product((0, 1), repeat=num_candidates))
    reused = []
    held_out = []
    for selection, independent in product(scores, repeat=2):
        chosen = max(range(num_candidates), key=lambda index: selection[index])
        reused.append(selection[chosen])
        held_out.append(independent[chosen])
    return mean(reused), mean(held_out)


def check_lesson():
    reuse, held_out = score_selection(2)
    check("lesson derivation reused, held out and gap", (reuse, held_out, reuse - held_out),
          (F(3, 4), F(1, 2), F(1, 4)))

    baseline = majority((0, 0, 1, 1))
    check("lesson example fitted majority", baseline, 0)
    validation_x = (1, 4, 5, 7)
    validation_y = (0, 1, 1, 1)
    validation_predictions = tuple(threshold_predict(validation_x, threshold)
                                   for threshold in (3, 5))
    check("lesson example validation predictions", validation_predictions,
          ((0, 1, 1, 1), (0, 0, 1, 1)))
    validation_scores = tuple(mean(correctness(predicted, validation_y))
                              for predicted in validation_predictions)
    check("lesson example validation scores", validation_scores, (1, F(3, 4)))
    selected = max(zip((3, 5), validation_scores), key=lambda pair: pair[1])[0]
    check("lesson example selected threshold, frozen before test", selected, 3)

    test_x = (2, 3, 6, 8)
    test_y = (0, 0, 1, 0)
    selected_prediction = threshold_predict(test_x, selected)
    baseline_prediction = (baseline,) * len(test_x)
    check("lesson example two sealed-test predictions",
          (selected_prediction, baseline_prediction), ((0, 1, 1, 1), (0, 0, 0, 0)))
    selected_hits = correctness(selected_prediction, test_y)
    baseline_hits = correctness(baseline_prediction, test_y)
    check("lesson example test row correctness",
          (selected_hits, baseline_hits), ((1, 0, 1, 0), (1, 1, 0, 1)))
    test_scores = mean(selected_hits), mean(baseline_hits)
    check("lesson example test scores and difference",
          (*test_scores, test_scores[0] - test_scores[1]),
          (F(1, 2), F(3, 4), -F(1, 4)))


def check_split_protocol():
    training = (0, 0, 0, 1, 1)
    test = (1, 0, 0, 1, 1)
    labels = majority(training), majority(test)
    scores = tuple(mean(correctness((label,) * len(test), test)) for label in labels)
    check("XD-E01 training and leaked test majority, test scores",
          (labels, scores), ((0, 1), (F(2, 5), F(3, 5))))

    mixed = [("A1", "B1", "C1"), ("A2", "D1"), ("B2", "C2", "D2")]
    grouped = [("A1", "A2", "B1", "B2"), ("C1", "C2"), ("D1", "D2")]

    def group_overlap(splits):
        ids = [{row[0] for row in group} for group in splits]
        return tuple(tuple(sorted(a & b)) for a, b in combinations(ids, 2))

    check("XD-E02 row split shared groups", group_overlap(mixed),
          (("A",), ("B", "C"), ("D",)))
    check("XD-E02 grouped split shared groups and row counts",
          (group_overlap(grouped), tuple(map(len, grouped))), (((), (), ()), (4, 2, 2)))
    check("XD-E02 grouped split keeps all rows",
          sorted(row for group in grouped for row in group),
          sorted(row for group in mixed for row in group))

    def labels_before(days, freeze_day):
        return tuple(day for day in days if day + 2 < freeze_day)

    check("XD-E03 admissible training and validation anchor days",
          (labels_before(range(1, 7), 7), labels_before(range(7, 11), 11)),
          ((1, 2, 3, 4), (7, 8)))
    check("XD-E03 test label visibility days", tuple(day + 2 for day in (11, 12)), (13, 14))


def center(values, center_value):
    return tuple(x - center_value for x in values)


def fit_and_center(fit_rows, splits):
    fitted = mean(fit_rows)
    return fitted, tuple(center(rows, fitted) for rows in splits)


def check_preprocessing():
    train, valid, test = ((2, 8), (10,), (20,))
    check("XD-E04 training fit and three transformations",
          fit_and_center(train, (train, valid, test)),
          (5, ((-3, 3), (5,), (15,))))
    check("XD-E04 leaked fit and three transformations",
          fit_and_center(train + valid + test, (train, valid, test)),
          (10, ((-8, -2), (0,), (10,))))
    changed_test = (36,)
    check("XD-E04 held-out perturbation control",
          fit_and_center(train, (train, valid, changed_test)),
          (5, ((-3, 3), (5,), (31,))))
    check("XD-E04 perturbed leaked center", mean(train + valid + changed_test), 14)

    folds = ((1, 3), (9, 11), (20, 22))
    fold_results = []
    for held_out, validation in enumerate(folds):
        training = tuple(x for i, fold in enumerate(folds) if i != held_out for x in fold)
        fitted = mean(training)
        fold_results.append((fitted, mean(center(validation, fitted))))
    check("XD-E05 fold-specific fit and transformed val mean", fold_results,
          [(F(31, 2), -F(27, 2)), (F(23, 2), -F(3, 2)), (6, 15)])
    check("XD-E05 invalid pooled mean", mean(tuple(x for fold in folds for x in fold)), 11)


def check_comparisons():
    reuse, held_out = score_selection(3)
    check("XD-E06 reused, held out and gap", (reuse, held_out, reuse - held_out),
          (F(7, 8), F(1, 2), F(3, 8)))
    correlated = [(0, 0), (1, 1)]
    check("XD-E07 perfectly correlated candidate means and mean maximum",
          (*(mean(x) for x in zip(*correlated)), mean([max(x) for x in correlated])),
          (F(1, 2), F(1, 2), F(1, 2)))

    ablation_errors = {(0, 0): 18, (1, 0): 14, (0, 1): 16, (1, 1): 10}
    a_off_b = ablation_errors[0, 0] - ablation_errors[1, 0]
    a_on_b = ablation_errors[0, 1] - ablation_errors[1, 1]
    b_off_a = ablation_errors[0, 0] - ablation_errors[0, 1]
    joint = ablation_errors[0, 0] - ablation_errors[1, 1]
    check("XD-E08 A off/on B, B off A, total, additive and residual",
          (a_off_b, a_on_b, b_off_a, joint, a_off_b + b_off_a, joint - a_off_b - b_off_a),
          (4, 6, 2, 8, 6, 2))

    base = (12, 19, 11, 18)
    full = (15, 22, 13, 18)
    differences = tuple(f - b for b, f in zip(base, full))
    check("XD-E09 paired differences, sample mean and variance",
          (differences, mean(differences), variance(differences)), ((3, 3, 2, 0), 2, 2))
    check("XD-E09 standard deviation to six decimals", round(sqrt(variance(differences)), 6),
          1.414214)


def check_reporting():
    planned = set(product(("base", "full"), (11, 22, 33)))
    observed = [("base", 11), ("base", 22), ("base", 33),
                ("full", 11), ("full", 11), ("full", 33)]
    counts = Counter(observed)
    missing = sorted(planned - counts.keys())
    duplicate = sorted((key, count) for key, count in counts.items() if count > 1)
    check("XD-E10 missing and repeated keys", (missing, duplicate),
          ([("full", 22)], [(("full", 11), 2)]))

    batches = [(2, 2), (1, 3)]
    per_batch = mean([F(hits, count) for hits, count in batches])
    hits, total = map(sum, zip(*batches))
    check("XD-E11 batch and sample weighting", (per_batch, F(hits, total)),
          (F(2, 3), F(3, 5)))

    rows = [(-3, 1, 0), (-1, 1, 1), (2, 0, 1), (4, 1, 1), (3, 0, 0)]
    baseline = tuple(int(x >= 0) for x, _, _ in rows)
    full = tuple(1 if flag else int(x >= 0) for x, flag, _ in rows)
    labels = tuple(label for _, _, label in rows)
    check("XD-E12 base and full predictions", (baseline, full),
          ((0, 0, 1, 1, 1), (1, 1, 1, 1, 1)))
    b_hits, f_hits = correctness(baseline, labels), correctness(full, labels)
    check("XD-E12 validation scores and paired differences",
          (mean(b_hits), mean(f_hits), tuple(f - b for b, f in zip(b_hits, f_hits))),
          (F(3, 5), F(3, 5), (-1, 1, 0, 0, 0)))


if __name__ == "__main__":
    check_lesson()
    check_split_protocol()
    check_preprocessing()
    check_comparisons()
    check_reporting()
