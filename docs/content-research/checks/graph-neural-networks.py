"""Recompute the worked graph and GN-E01–GN-E12 with the Python standard library."""

from fractions import Fraction as F
from itertools import permutations
from math import exp, isclose, log, sqrt


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def check_close(label, actual, expected, tolerance=1e-12):
    assert isclose(actual, expected, rel_tol=0, abs_tol=tolerance), (label, actual, expected)
    print(f"{label}: {actual:.12f}")


def neighbors(size, edges):
    adjacency = [set() for _ in range(size)]
    for source, target in edges:
        adjacency[source].add(target)
        adjacency[target].add(source)
    return [tuple(sorted(row)) for row in adjacency]


def neighborhood_sums(features, adjacency):
    return tuple(sum(features[neighbor] for neighbor in row) for row in adjacency)


def layer(features, edges, self_weight=1):
    sums = neighborhood_sums(features, neighbors(len(features), edges))
    return tuple(self_weight * node + incoming for node, incoming in zip(features, sums))


def mean(values):
    return sum(values) / F(len(values)) if values else F(0)


def relocate(values, permutation):
    reordered = [None] * len(values)
    for old_label, new_label in enumerate(permutation):
        reordered[new_label] = values[old_label]
    return tuple(reordered)


def relabel(edges, permutation):
    return tuple((permutation[left], permutation[right]) for left, right in edges)


def softmax(logits):
    highest = max(logits)
    weights = [exp(score - highest) for score in logits]
    total = sum(weights)
    return [weight / total for weight in weights]


def attend(scores, messages):
    weights = softmax(scores)
    return weights, sum(weight * message for weight, message in zip(weights, messages))


def central_differences(function, arguments, step=1e-5):
    differences = []
    for index in range(len(arguments)):
        upper, lower = list(arguments), list(arguments)
        upper[index] += step
        lower[index] -= step
        differences.append((function(upper) - function(lower)) / (2 * step))
    return differences


def test_relabelings(features, edges):
    original = layer(features, edges)
    tested = 0
    for permutation in permutations(range(len(features))):
        moved = layer(relocate(features, permutation), relabel(edges, permutation))
        assert moved == relocate(original, permutation), (permutation, moved)
        assert sum(moved) == sum(original)
        tested += 1
    return tested


def sigmoid(logit):
    return 1 / (1 + exp(-logit))


def masked_loss(logits, labels, train_mask):
    terms = []
    for logit, label, included in zip(logits, labels, train_mask):
        if included:
            probability = sigmoid(logit)
            terms.append(-log(probability if label else 1 - probability))
    return sum(terms) / len(terms)


def graph_score(features, edges):
    adjacency = neighbors(len(features), edges)
    return sum(value * mean([features[u] for u in row])
               for value, row in zip(features, adjacency))


def main():
    path = ((0, 1), (1, 2))
    features = (1, 3, 2)
    permutation = (2, 0, 1)
    first = layer(features, path, self_weight=2)
    moved_features = relocate(features, permutation)
    second = layer(moved_features, relabel(path, permutation), self_weight=2)
    check("lesson original and relabeled features and outputs, readouts",
          (first, moved_features, second, (sum(first), sum(second)), (mean(first), mean(second))),
          ((5, 9, 7), (3, 2, 1), (9, 7, 5), (21, 21), (7, 7)))
    assert relocate(first, permutation) == second

    features = (2, 4, 6, 8)
    star = neighbors(4, ((0, 1), (0, 2), (0, 3)))
    sums = neighborhood_sums(features, star)
    means = tuple(F(total, len(row)) for total, row in zip(sums, star))
    check("GN-E01 degrees, neighbor sums, neighbor means",
          (tuple(map(len, star)), sums, means), ((3, 1, 1, 1), (18, 2, 2, 2), (6, 2, 2, 2)))

    path_four = ((0, 1), (1, 2), (2, 3))
    result = (0, 0, 0, 1)
    snapshots = []
    for _ in range(3):
        result = layer(result, path_four)
        snapshots.append(result)
    first_arrival = next(index for index, row in enumerate(snapshots, start=1) if row[0])
    check("GN-E02 layers and first arrival", (snapshots, first_arrival),
          ([(0, 0, 1, 1), (0, 1, 2, 2), (1, 3, 5, 4)], 3))

    features = ((1, 0), (0, 2), (1, 4))
    adjacency = neighbors(len(features), path)
    neighbor_vectors = tuple(tuple(sum(features[u][channel] for u in row)
                                   for channel in range(2)) for row in adjacency)
    weight_columns = list(zip((1, -1), (2, -1)))
    before_relu = [tuple(x + sum(value * weight for value, weight in zip(neighbor, column))
                         for x, column in zip(own, weight_columns))
                   for own, neighbor in zip(features, neighbor_vectors)]
    after_relu = [tuple(max(0, value) for value in row) for row in before_relu]
    check("GN-E03 neighbors, preactivations, ReLU",
          (neighbor_vectors, before_relu, after_relu),
          (((0, 2), (2, 4), (0, 2)), [(5, -2), (10, -4), (5, 2)], [(5, 0), (10, 0), (5, 2)]))

    with_self = neighbors(3, path + ((0, 0), (1, 1), (2, 2)))
    degree = tuple(map(len, with_self))
    features = (2, sqrt(6), 4)
    normalized = [sum(features[u] / sqrt(degree[v] * degree[u]) for u in row)
                  for v, row in enumerate(with_self)]
    check("GN-E04 augmented degrees", degree, (2, 3, 2))
    for index, expected in enumerate((2, 4 * sqrt(6) / 3, 3)):
        check_close(f"GN-E04 normalized output node {index + 1}", normalized[index], expected)

    features = (2, 6, 5)
    without_self = neighbors(3, ((0, 1),))
    separate = tuple(features[v] + mean([features[u] for u in row])
                     for v, row in enumerate(without_self))
    together = tuple(mean([features[v]] + [features[u] for u in row])
                     for v, row in enumerate(without_self))
    check("GN-E05 separate self and combined mean", (separate, together),
          ((8, 8, 5), (4, 4, 5)))

    scores, messages = (log(2), log(3), 0), (1, 4, 7)
    probabilities, output = attend(scores, messages)
    for index, expected in enumerate((F(1, 3), F(1, 2), F(1, 6))):
        check_close(f"GN-E06 weight {index + 1}", probabilities[index], expected)
    reordered = attend((scores[2], scores[0], scores[1]), (messages[2], messages[0], messages[1]))
    assert all(isclose(a, b, abs_tol=1e-12)
               for a, b in zip(reordered[0], (probabilities[2], probabilities[0], probabilities[1])))
    check_close("GN-E06 original and reordered outputs", output, reordered[1])
    check_close("GN-E06 weighted output", output, F(7, 2))

    gradients = [alpha * (message - output) for alpha, message in zip(probabilities, messages)]
    numeric = central_differences(lambda logits: attend(logits, messages)[1], scores)
    for index, expected in enumerate((F(-5, 6), F(1, 4), F(7, 12))):
        check_close(f"GN-E07 gradient {index + 1}", gradients[index], expected)
    error = max(abs(a - b) for a, b in zip(gradients, numeric))
    assert error < 1e-8
    assert abs(sum(gradients)) < 1e-12
    print(f"GN-E07 maximum central-difference error: {error:.3e}")

    features = (2, 1, 4, 3)
    graph = ((0, 1), (0, 2), (1, 2), (2, 3))
    update = layer(features, graph)
    check("GN-E08 outputs, readout, all permutations",
          (update, sum(update), test_relabelings(features, graph)), ((7, 7, 10, 7), 31, 24))
    extended = features + (5,)
    check("GN-E08 extension with isolated node",
          (layer(extended, graph)[-1], sum(layer(extended, graph)), test_relabelings(extended, graph)),
          (5, 36, 120))

    messages = ((1, 5), (1, 1, 5, 5))
    check("GN-E09 counts, sums and means",
          [(len(row), sum(row), mean(row)) for row in messages], [(2, 6, 3), (4, 12, 3)])

    logits, labels = (0, log(3), -log(3)), (0, 1, 1)
    train_mask = (True, True, False)
    loss = masked_loss(logits, labels, train_mask)
    alternate = masked_loss(logits, (0, 1, 0), train_mask)
    check_close("GN-E10 loss", loss, log(8 / 3) / 2)
    check("GN-E10 toggled held-out label leaves loss unchanged", alternate, loss)
    gradients = [(sigmoid(value) - label) / sum(train_mask) if included else 0
                 for value, label, included in zip(logits, labels, train_mask)]
    check("GN-E10 gradients", gradients, [F(1, 4), F(-1, 8), 0])
    numeric = central_differences(lambda values: masked_loss(values, labels, train_mask), logits)
    assert all(isclose(a, b, abs_tol=1e-8) for a, b in zip(numeric, gradients))

    ring = neighbors(4, ((0, 1), (1, 2), (2, 3), (3, 0)))
    values = (F(4), F(0), F(0), F(0))
    states = [values]
    for _ in range(3):
        values = tuple(values[v] / 2 + sum(values[u] / 4 for u in row)
                       for v, row in enumerate(ring))
        states.append(values)
    check("GN-E11 snapshots, means and ranges",
          (states[1:], [mean(row) for row in states], [max(row) - min(row) for row in states]),
          ([(2, 1, 0, 1), (F(3, 2), 1, F(1, 2), 1), (F(5, 4), 1, F(3, 4), 1)],
           [1, 1, 1, 1], [4, 2, 1, F(1, 2)]))

    same_sign = ((0, 1), (2, 3))
    different_sign = ((0, 2), (1, 3))
    features = (1, 1, -1, -1)
    permutation = (2, 0, 3, 1)
    statistics = [graph_score(features, edges) for edges in (same_sign, different_sign)]
    moved = [graph_score(relocate(features, permutation), relabel(edges, permutation))
             for edges in (same_sign, different_sign)]
    check("GN-E12 feature-only mean, edge-aware scores, relabeled scores",
          (mean(features), statistics, moved), (0, [4, -4], [4, -4]))


if __name__ == "__main__":
    main()
