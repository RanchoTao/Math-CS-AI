"""Verify the original numerical examples, exercises, and assessment project."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError(f"{label}: {actual!r} != {expected!r}")
    print(f"{label}: {actual!r}")


def ratio(numerator, denominator):
    return F(numerator, denominator) if denominator else None


def mean(values):
    return F(sum(values), len(values))


def confusion(labels, predictions):
    pairs = Counter(zip(labels, predictions, strict=True))
    return tuple(pairs[pair] for pair in ((1, 1), (0, 1), (1, 0), (0, 0)))


def metrics(counts):
    tp, fp, fn, tn = counts
    return (
        ratio(tp + tn, sum(counts)),
        ratio(tp, tp + fp),
        ratio(tp, tp + fn),
        ratio(fp, fp + tn),
        ratio(2 * tp, 2 * tp + fp + fn),
    )


def weighted(weights, values):
    return sum(w * v for w, v in zip(weights, values, strict=True))


def group_rates(errors, counts):
    return tuple(F(e, n) for e, n in zip(errors, counts, strict=True))


def check_decomposition():
    errors_i, counts_i = (9, 4), (90, 10)
    errors_o, counts_o = (10, 20), (50, 50)
    rates_i = group_rates(errors_i, counts_i)
    rates_o = group_rates(errors_o, counts_o)
    weights_i = tuple(F(n, sum(counts_i)) for n in counts_i)
    weights_o = tuple(F(n, sum(counts_o)) for n in counts_o)
    overall_i = weighted(weights_i, rates_i)
    overall_o = weighted(weights_o, rates_o)
    check("lesson rates within groups (ID, OOD)", (rates_i, rates_o),
          ((F(1, 10), F(2, 5)), (F(1, 5), F(2, 5))))
    check("lesson overall and worst-group errors",
          (overall_i, overall_o, max(rates_i), max(rates_o)),
          (F(13, 100), F(3, 10), F(2, 5), F(2, 5)))
    check("lesson total counts agree with weighted errors",
          (F(sum(errors_i), sum(counts_i)), F(sum(errors_o), sum(counts_o))),
          (overall_i, overall_o))
    cross = weighted(weights_o, rates_i)
    check("lesson mixed rate, composition, within-group and total effects",
          (cross, cross - overall_i, overall_o - cross, overall_o - overall_i),
          (F(1, 4), F(3, 25), F(1, 20), F(17, 100)))
    alternate = weighted(weights_i, rates_o)
    check("EV-E06 alternative mixed rate, within-group and composition",
          (alternate, alternate - overall_i, overall_o - alternate),
          (F(11, 50), F(9, 100), F(2, 25)))
    check("EV-E06 both decompositions give the same total difference",
          (cross - overall_i) + (overall_o - cross),
          (alternate - overall_i) + (overall_o - alternate))


def check_classification():
    check("EV-E01 accuracy, precision, recall, FPR and F1", metrics((6, 4, 2, 38)),
          (F(22, 25), F(3, 5), F(3, 4), F(2, 21), F(2, 3)))
    scores = tuple(F(x) for x in ("0.9", "0.8", "0.7", "0.55", "0.4", "0.2"))
    labels = (1, 0, 1, 0, 1, 0)
    rows = []
    for threshold in (F(3, 4), F(1, 2)):
        counts = confusion(labels, [int(score >= threshold) for score in scores])
        _, fp, fn, _ = counts
        _, precision, recall, _, _ = metrics(counts)
        rows.append((counts, fp + 3 * fn, precision, recall))
    check("EV-E02 per-threshold confusion, cost, precision, recall", rows,
          [((1, 1, 2, 2), 7, F(1, 2), F(1, 3)),
           ((2, 2, 1, 1), 5, F(1, 2), F(2, 3))])
    check("EV-E02 best cost threshold index", min(range(2), key=lambda i: rows[i][1]), 1)

    for labels, expected_counts, expected_metrics in (
        ((0, 0, 1, 1), (0, 0, 2, 2), (None, 0, 0)),
        ((0, 0), (0, 0, 0, 2), (None, None, None)),
    ):
        counts = confusion(labels, [0] * len(labels))
        _, precision, recall, _, f1 = metrics(counts)
        check(f"EV-E03 all-zero predictions, {labels=}",
              (counts, (precision, recall, f1)), (expected_counts, expected_metrics))


def check_rank_and_calibration():
    positive = (F(9, 10), F(3, 5))
    negative = (F(3, 5), F(1, 5), F(2, 5))
    pairs = tuple(product(positive, negative))
    wins = sum(p > n for p, n in pairs)
    ties = sum(p == n for p, n in pairs)
    pair_auc = (wins + F(ties, 2)) / len(pairs)
    check("EV-E04 pair count, wins, ties and AUC", (len(pairs), wins, ties, pair_auc),
          (6, 5, 1, F(11, 12)))

    coordinates = [(0, 0)]
    for cutoff in sorted(set(positive + negative), reverse=True):
        coordinates.append((
            F(sum(x >= cutoff for x in negative), len(negative)),
            F(sum(x >= cutoff for x in positive), len(positive)),
        ))
    check("EV-E04 tied-threshold ROC coordinates", coordinates,
          [(0, 0), (0, F(1, 2)), (F(1, 3), 1), (F(2, 3), 1), (1, 1)])
    area = sum((x2 - x1) * (y1 + y2) / 2 for (x1, y1), (x2, y2) in
               zip(coordinates, coordinates[1:]))
    check("EV-E04 ROC trapezoid area", area, F(11, 12))

    actual = (1, 1, 0, 0)
    for high, low, expected_brier in ((F(3, 4), F(1, 4), F(1, 16)),
                                     (F(3, 5), F(2, 5), F(4, 25))):
        probabilities = (high, high, low, low)
        bins = sorted(set(probabilities), reverse=True)
        frequencies = [mean([y for p, y in zip(probabilities, actual) if p == b])
                       for b in bins]
        brier = mean([(p - y) ** 2 for p, y in zip(probabilities, actual)])
        check(f"EV-E05 high probability {high}, rank and Brier",
              (bins, frequencies, min(probabilities[:2]) > max(probabilities[2:]), brier),
              ([high, low], [1, 0], True, expected_brier))


def check_error_slices():
    group_sizes = (100, 20)
    m_hits, x_hits = (92, 8), (88, 15)
    correct_m = group_rates(m_hits, group_sizes)
    correct_x = group_rates(x_hits, group_sizes)
    m_errors = tuple(n - h for n, h in zip(group_sizes, m_hits))
    check("EV-E07 M/X overall/worst and M error contribution",
          (F(sum(m_hits), 120), min(correct_m), F(sum(x_hits), 120),
           min(correct_x), F(m_errors[1], sum(m_errors))),
          (F(5, 6), F(2, 5), F(103, 120), F(3, 4), F(3, 5)))
    check("EV-E07 A group accuracy and M error counts", (correct_m[0], correct_x[0], m_errors),
          (F(23, 25), F(22, 25), (8, 12)))

    tags = (("omission",), ("omission", "unit"), ("unit",), ("pending",),
            ("omission",), ("unit",))
    frequencies = Counter(tag for case in tags for tag in case)
    proportions = {tag: F(count, len(tags)) for tag, count in frequencies.items()}
    check("EV-E08 overall, tag counts, proportions, labels and classified rows",
          (F(len(tags), 20), frequencies, proportions, sum(frequencies.values()),
           sum(any(tag != "pending" for tag in case) for case in tags)),
          (F(3, 10), {"omission": 3, "unit": 3, "pending": 1},
           {"omission": F(1, 2), "unit": F(1, 2), "pending": F(1, 6)}, 7, 5))

    actual, original, changed = tuple("ABAB"), tuple("ABBA"), tuple("AABB")
    same = [i for i, (before, after) in enumerate(zip(original, changed), start=1)
            if before == after]
    different = [i for i in range(1, len(actual) + 1) if i not in same]
    always_wrong = [i for i, (a, b, truth) in enumerate(zip(original, changed, actual), start=1)
                    if a != truth and b != truth]
    check("EV-E09 accuracy before, after, invariance, changed pairs and persistent errors",
          (mean([a == b for a, b in zip(original, actual)]),
           mean([a == b for a, b in zip(changed, actual)]),
           F(len(same), len(actual)), different, always_wrong),
          (F(1, 2), F(1, 2), F(1, 2), [2, 4], [3]))

    source, target = F(30 + 12, 40 + 20), F(14, 25)
    check("EV-E10 same-domain, new-domain and accuracy difference",
          (source, target, target - source), (F(7, 10), F(14, 25), -F(7, 50)))


def check_raters_and_resampling():
    left, right = (1, 1, 0, 0, 1, 0), (1, 0, 0, 0, 1, 0)
    agree = mean([a == b for a, b in zip(left, right)])
    margin_one = mean(left), mean(right)
    chance = margin_one[0] * margin_one[1] + (1 - margin_one[0]) * (1 - margin_one[1])
    disagreements = [i for i, (a, b) in enumerate(zip(left, right), 1) if a != b]
    check("EV-E11 margins, observed/chance agreement, kappa and disagreements",
          (margin_one, agree, chance, (agree - chance) / (1 - chance), disagreements),
          ((F(1, 2), F(1, 3)), F(5, 6), F(1, 2), F(2, 3), [2]))

    baseline, candidate = (2, 4, 1), (3, 3, 4)
    differences = [F(new - old, 5) for old, new in zip(baseline, candidate)]
    resamples = [mean(sample) for sample in product(differences, repeat=3)]
    positive = sum(d > 0 for d in resamples)
    check("EV-E12 paired device differences and observed mean",
          (differences, mean(differences)), ([F(1, 5), -F(1, 5), F(3, 5)], F(1, 5)))
    check("EV-E12 positive, negative, zero, and positive proportion",
          (positive, sum(d < 0 for d in resamples), resamples.count(0),
           F(positive, len(resamples))), (23, 4, 0, F(23, 27)))


if __name__ == "__main__":
    check_decomposition()
    check_classification()
    check_rank_and_calibration()
    check_error_slices()
    check_raters_and_resampling()
