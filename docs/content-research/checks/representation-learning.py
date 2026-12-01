"""Check the representation lesson, exercises, and frozen-probe project."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import fsum, isclose, log2


def label_groups(rows):
    counts = defaultdict(lambda: [0, 0])
    for representation, label in rows:
        counts[representation][label] += 1
    return counts


def majority_errors(joint):
    return sum(sum(row) - max(row) for row in joint)


def empirical_bounds(rows):
    groups = label_groups(rows)
    error = Fraction(majority_errors(groups.values()), len(rows))
    collision_mass = Fraction(sum(sum(group) for group in groups.values() if all(group)), len(rows))
    return error, collision_mass


def entropy(masses):
    return -fsum(p * log2(p) for p in masses if p)


def label_information(joint):
    label_entropy = entropy(sum(column) for column in zip(*joint, strict=True))
    conditional = fsum(mass * entropy(p / mass for p in row) for row in joint if (mass := sum(row)))
    return label_entropy, conditional, label_entropy - conditional


def squared_distance(left, right):
    return sum((a - b) ** 2 for a, b in zip(left, right, strict=True))


def fit_centroid_head(examples):
    centers = []
    for target in (0, 1):
        group = [features for features, label in examples if label == target]
        center = tuple(Fraction(sum(axis), len(group)) for axis in zip(*group, strict=True))
        centers.append(center)
    zero, one = centers
    weight = tuple(b - a for a, b in zip(zero, one, strict=True))
    intercept = (sum(value ** 2 for value in zero) - sum(value ** 2 for value in one)) / 2
    return zero, one, weight, intercept


def predict(head, features):
    _, _, weight, intercept = head
    return int(sum(w * z for w, z in zip(weight, features, strict=True)) + intercept > 0)


def accuracy(predictions, labels):
    matches = [prediction == label for prediction, label in zip(predictions, labels, strict=True)]
    return Fraction(sum(matches), len(matches))


def check_lesson():
    table = ((1, 2), (3, 1), (0, 1))
    total = sum(map(sum, table))
    mistakes = {
        labels: sum(sum(group) - group[label] for group, label in zip(table, labels, strict=True))
        for labels in product((0, 1), repeat=3)
    }
    best_head = min(mistakes, key=mistakes.get)
    assert total == 8 and len(mistakes) == 8 and best_head == (1, 0, 1)
    assert tuple(group[label] for group, label in zip(table, best_head, strict=True)) == (2, 3, 1)
    assert Fraction(mistakes[best_head], total) == Fraction(1, 4)
    assert mistakes[best_head] == majority_errors(table) == 2
    assert tuple(sum(column) for column in zip(*table, strict=True)) == (4, 4)
    for constant_label in (0, 1):
        assert Fraction(mistakes[(constant_label,) * 3], total) == Fraction(1, 2)
    print("lesson: best A->1, B->0, C->1; error 1/4; constant error 1/2 across eight heads")


def check_exercises():
    def mix(x):
        a, b = x
        return a + b, a - b

    inputs = ((2, 1), (2, -1), (-1, 2), (-1, -2))
    embeddings = tuple(map(mix, inputs))
    assert embeddings == ((3, 1), (1, 3), (1, -3), (-3, 1))
    assert tuple(map(sum, embeddings)) == (4, 4, -2, -2)
    for (a, b), z in zip(inputs, embeddings, strict=True):
        assert mix((a, -b)) == z[::-1] and sum(mix((a, -b))) == sum(z) == 2 * a
    print("RL-E01: embeddings (3,1),(1,3),(1,-3),(-3,1); sums invariant 4,4,-2,-2")

    def average_swap(x):
        return tuple(Fraction(a + b, 2) for a, b in zip(x, x[::-1], strict=True))

    x = (7, 1)
    z = average_swap(x)
    residual = tuple(a - b for a, b in zip(x, z, strict=True))
    assert z == (4, 4) == average_swap(z) == average_swap(x[::-1])
    assert residual == (3, -3) and sum(a * b for a, b in zip(z, residual, strict=True)) == 0
    print("RL-E02: average (4,4), residual (3,-3), inner product 0")

    inputs = ((3, 1), (1, 3), (5, 1), (1, 5))
    embeddings = [Fraction(a + b, 2) for a, b in inputs]
    orientation = [(z, int(a > b)) for z, (a, b) in zip(embeddings, inputs, strict=True)]
    magnitude = [(z, int(a + b >= 6)) for z, (a, b) in zip(embeddings, inputs, strict=True)]
    assert embeddings == [2, 2, 3, 3]
    assert empirical_bounds(orientation) == (Fraction(1, 2), 1) and empirical_bounds(magnitude) == (0, 0)
    print("RL-E03: same representation has minimum errors 1/2 and 0 on the two tasks")

    # Label counts are stored as (negative, positive).
    original = ((1, 3), (2, 1), (1, 0))
    merged = (tuple(a + b for a, b in zip(original[0], original[1], strict=True)), original[2])
    assert merged == ((3, 4), (1, 0))
    assert sum(map(sum, original)) == 8
    assert majority_errors(original) == 2 and majority_errors(merged) == 3
    for coarse_a, coarse_c in product((0, 1), repeat=2):
        lifted = (coarse_a, coarse_a, coarse_c)
        original_error = sum(sum(row) - row[label] for row, label in zip(original, lifted, strict=True))
        merged_error = sum(sum(row) - row[label] for row, label in zip(merged, (coarse_a, coarse_c), strict=True))
        assert original_error == merged_error
    print("RL-E04: collision lower bound 2/8 before merge, 3/8 after merge")

    x = list(product((-1, 1), repeat=2))
    labels = [int(a * b == 1) for a, b in x]
    z = [(a, a * b) for a, b in x]
    assert [(a, a * ab) for a, ab in z] == x
    assert [int(ab > 0) for _, ab in z] == labels
    assert empirical_bounds(list(zip(x, labels, strict=True))) == empirical_bounds(list(zip(z, labels, strict=True))) == (0, 0)
    assert entropy((Fraction(1, 2), Fraction(1, 2))) == 1
    for a, b, intercept in product(range(-3, 4), repeat=3):
        scores = [a * u + b * v + intercept for u, v in x]
        assert sum(score for score, y in zip(scores, labels, strict=True) if y) == 2 * intercept
        assert sum(score for score, y in zip(scores, labels, strict=True) if not y) == 2 * intercept
        assert accuracy([int(score > 0) for score in scores], labels) < 1
    print("RL-E05: invertible coordinate map gives perfect affine readout; I=1 bit in both cases")

    x = list(product((-1, 1), (-3, 3)))
    labels = [int(s > 0) for s, _ in x]
    noise = [(n, label) for (_, n), label in zip(x, labels, strict=True)]
    signal = [(s, label) for (s, _), label in zip(x, labels, strict=True)]
    noise_mse = Fraction(sum(squared_distance(item, (0, item[1])) for item in x), len(x))
    signal_mse = Fraction(sum(squared_distance(item, (item[0], 0)) for item in x), len(x))
    assert (noise_mse, signal_mse) == (1, 9)
    assert empirical_bounds(noise)[0] == Fraction(1, 2) and empirical_bounds(signal)[0] == 0
    print("RL-E06: retaining n yields MSE=1 and error=1/2; retaining s yields MSE=9 and error=0")

    training = [((-4,), 0), ((-2,), 0), ((1,), 1), ((3,), 1)]
    test = [((-3,), 0), ((0,), 1), ((2,), 1), ((-1,), 1)]
    head = fit_centroid_head(training)
    zero, one, weight, intercept = head
    assert zero == (-3,) and one == (2,) and -intercept / weight[0] == Fraction(-1, 2)
    predictions = [predict(head, features) for features, _ in test]
    assert predictions == [0, 1, 1, 0] and predict(head, (Fraction(-1, 2),)) == 0
    assert accuracy(predictions, [y for _, y in test]) == Fraction(3, 4)
    for features, _ in test:
        distance_rule = int(squared_distance(features, one) < squared_distance(features, zero))
        assert predict(head, features) == distance_rule
    print("RL-E07: centers -3 and 2, threshold -1/2; predictions 0,1,1,0, accuracy 3/4")

    training = ((0, 0), (0, 0), (1, 1), (1, 0))
    test = ((0, 1), (0, 1), (1, 0), (1, 1))
    for group, nuisance_accuracy in ((training, Fraction(3, 4)), (test, Fraction(1, 4))):
        labels, nuisance = zip(*group, strict=True)
        assert sum(labels) == 2 and accuracy(nuisance, labels) == nuisance_accuracy
        assert accuracy(tuple(labels), labels) == 1
    print("RL-E08: nuisance accuracy 3/4 -> 1/4, stable signal 1 -> 1")

    objects = dict(zip("ABCD", (1, 0, 0, 1), strict=True))
    records = [(name, record_id, label) for name, label in objects.items() for record_id in range(2)]
    for row_split, expected in ((True, 1), (False, 0)):
        if row_split:
            train = [row for row in records if row[1] == 0]
            test = [row for row in records if row[1] == 1]
        else:
            train = [row for row in records if row[0] != "D"]
            test = [row for row in records if row[0] == "D"]
        lookup = {name: label for name, _, label in train}
        overlap = set(lookup).intersection(name for name, _, _ in test)
        assert overlap == (set("ABCD") if row_split else set())
        assert accuracy([lookup.get(o, 0) for o, _, _ in test], [y for _, _, y in test]) == expected
    print("RL-E09: overlapping-object split 1; held-out-object split 0")

    for a, b in product((-1, 1), repeat=2):
        first, second = mix((a, b))
        assert (Fraction(first + second, 2), Fraction(first - second, 2)) == (a, b)
    for fixed in (-1, 1):
        assert tuple(high - low for high, low in zip(mix((1, fixed)), mix((-1, fixed)), strict=True)) == (2, 2)
        assert tuple(high - low for high, low in zip(mix((fixed, 1)), mix((fixed, -1)), strict=True)) == (2, -2)
        assert (1 - (-1), fixed - fixed) == (2, 0) and (fixed - fixed, 1 - (-1)) == (0, 2)
    print("RL-E10: recovered both inputs; mixed interventions (2,2),(2,-2) vs separate axes")

    true_positive, true_negative, positive, negative = 2, 14, 4, 16
    assert Fraction(true_positive + true_negative, positive + negative) == Fraction(4, 5)
    sensitivity, specificity = Fraction(true_positive, positive), Fraction(true_negative, negative)
    assert (sensitivity, specificity) == (Fraction(1, 2), Fraction(7, 8))
    assert (sensitivity + specificity) / 2 == Fraction(11, 16)
    assert Fraction(negative, positive + negative) == Fraction(4, 5)
    assert (Fraction(0, positive) + Fraction(negative, negative)) / 2 == Fraction(1, 2)
    print("RL-E11: both ordinary accuracy 4/5; balanced accuracy 11/16 versus 1/2")

    high, low = Fraction(3, 8), Fraction(1, 8)
    quarter = Fraction(1, 4)
    table_a = ((high, low), (low, high))
    table_b = ((quarter, 0), (quarter, quarter), (0, quarter))
    assert majority_errors(table_a) == majority_errors(table_b) == quarter
    h_a, conditional_a, info_a = label_information(table_a)
    h_b, conditional_b, info_b = label_information(table_b)
    assert h_a == h_b == 1 and isclose(conditional_a, entropy((quarter, 1 - quarter)))
    assert conditional_b == info_b == 0.5 and round(info_a, 6) == 0.188722
    print("RL-E12: both minimum errors 1/4; mutual information 0.188722 versus 1/2")


def check_project():
    training = list(product((-1, 1), repeat=2))
    test = list(product((-2, 2), (-3, 3)))
    encoders = (
        ("identity", lambda x: x, (1, 1), (0, 0), False),
        ("signal", lambda x: (x[0], 0), (1, Fraction(1, 2)), (0, 1), True),
        ("nuisance", lambda x: (0, x[1]), (Fraction(1, 2), 1), (1, 0), False),
    )
    for name, encode, expected_accuracy, expected_collisions, invariant in encoders:
        assert all((encode((s, n)) == encode((s, -n))) == invariant for s, n in test)
        recorded_accuracy, lower_errors, collision_masses = [], [], []
        for axis in (0, 1):
            fit = [(encode(x), int(x[axis] > 0)) for x in training]
            evaluated = [(encode(x), int(x[axis] > 0)) for x in test]
            head = fit_centroid_head(fit)
            predictions = [predict(head, z) for z, _ in evaluated]
            observed = accuracy(predictions, [y for _, y in evaluated])
            error, collisions = empirical_bounds(evaluated)
            assert error == 1 - observed
            recorded_accuracy.append(observed)
            lower_errors.append(error)
            collision_masses.append(collisions)
        assert tuple(recorded_accuracy) == expected_accuracy
        assert tuple(collision_masses) == expected_collisions
        print(f"project {name}: scores {', '.join(map(str, recorded_accuracy))}; "
              f"risk floors {', '.join(map(str, lower_errors))}; collisions {', '.join(map(str, collision_masses))}")


if __name__ == "__main__":
    check_lesson()
    check_exercises()
    check_project()
    print("PASS: representation-learning")
