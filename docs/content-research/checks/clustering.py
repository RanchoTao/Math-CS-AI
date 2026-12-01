"""Recompute the original clustering page with exact rational arithmetic."""
from collections import deque
from fractions import Fraction as F
from itertools import combinations, product


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError(f"{label}: {actual!r} != {expected!r}")
    print(f"{label}: {actual!r}")


def mean(values):
    return F(sum(values), len(values))


def squared_distance(point, center):
    return sum((x - y) ** 2 for x, y in zip(point, center))


def lloyd_round(points, centers):
    labels = tuple(
        min(range(len(centers)), key=lambda i: (x - centers[i]) ** 2)
        for x in points
    )
    groups = [
        [x for x, label in zip(points, labels) if label == i]
        for i in range(len(centers))
    ]
    updated = tuple(
        mean(group) if group else center for group, center in zip(groups, centers)
    )
    before = sum((x - centers[label]) ** 2 for x, label in zip(points, labels))
    after = sum((x - updated[label]) ** 2 for x, label in zip(points, labels))
    return labels, updated, before, after


def fixed_point(points, centers):
    for _ in range(20):
        labels, next_centers, before, after = lloyd_round(points, centers)
        if after > before:
            raise AssertionError("mean update increased the objective")
        if next_centers == centers:
            return labels, centers, after
        centers = next_centers
    raise AssertionError("example did not reach a fixed point")


def linkage_distances(left, right):
    distances = [abs(x - y) for x, y in product(left, right)]
    return min(distances), max(distances), mean(distances)


def hierarchy(points, rule, cut_height):
    clusters = [(x,) for x in points]
    heights = []
    cut = list(clusters)
    while len(clusters) > 1:
        steps = [
            (linkage_distances(clusters[i], clusters[j])[rule], i, j)
            for i, j in combinations(range(len(clusters)), 2)
        ]
        height, i, j = min(steps)
        pair = tuple(sorted(clusters[i] + clusters[j]))
        clusters = [group for index, group in enumerate(clusters) if index not in (i, j)]
        clusters.append(pair)
        heights.append(height)
        if height <= cut_height:
            cut = sorted(clusters)
    return tuple(heights), cut


def dbscan(points, eps, min_pts, order=None):
    """Use input positions so co-located observations count separately."""
    neighbors = [
        [j for j, other in enumerate(points) if abs(x - other) <= eps]
        for x in points
    ]
    core = [len(row) >= min_pts for row in neighbors]
    types = tuple(
        "core" if core[i] else "border" if any(core[j] for j in row) else "noise"
        for i, row in enumerate(neighbors)
    )
    labels = [-1] * len(points)
    next_label = 0
    for seed in range(len(points)) if order is None else order:
        if not core[seed] or labels[seed] >= 0:
            continue
        labels[seed] = next_label
        queue = deque([seed])
        while queue:
            for j in neighbors[queue.popleft()]:
                if labels[j] >= 0:
                    continue
                labels[j] = next_label
                if core[j]:
                    queue.append(j)
        next_label += 1
    return tuple(map(len, neighbors)), types, tuple(labels)


def check_kmeans():
    points = [0, 2, 5, 9, 10]
    first = lloyd_round(points, (0, 2))
    second = lloyd_round(points, first[1])
    check("lesson first labels, centers, objectives", first,
          ((0, 1, 1, 1, 1), (0, F(13, 2)), 122, 41))
    check("lesson second labels, centers, objectives", second,
          ((0, 0, 1, 1, 1), (1, 8), F(99, 4), 16))
    check("lesson next labels", lloyd_round(points, second[1])[0], second[0])
    check("lesson successive cut midpoints",
          tuple(mean(pair) for pair in ((0, 2), first[1], second[1])),
          (1, F(13, 4), F(9, 2)))

    p, q, r = (0, 0), (3, 1), (1, 2)
    check("CL-E01 original squared distances",
          (squared_distance(p, q), squared_distance(p, r)), (10, 5))
    check("CL-E01 scaled squared distances",
          (squared_distance(p, (q[0], 2 * q[1])),
           squared_distance(p, (r[0], 2 * r[1]))), (13, 17))

    points_2d = [(1, 1), (3, 5), (5, 3)]
    center = tuple(mean(values) for values in zip(*points_2d))
    candidate = (2, 4)
    costs = tuple(sum(squared_distance(point, c) for point in points_2d)
                  for c in (center, candidate))
    check("CL-E02 center, costs and identity difference",
          (center, costs, len(points_2d) * squared_distance(center, candidate)),
          ((3, 3), (16, 22), 6))

    other = [0, 4, 7, 10]
    check("CL-E03 fixed point from (0,4)", fixed_point(other, (0, 4)),
          ((0, 1, 1, 1), (0, 7), 18))
    check("CL-E03 fixed point from (0,10)", fixed_point(other, (0, 10)),
          ((0, 0, 1, 1), (2, F(17, 2)), F(25, 2)))
    check("CL-E04 one round with a tie", lloyd_round([0, 3, 6, 10], (0, 6)),
          ((0, 0, 1, 1), (F(3, 2), 8), 25, F(25, 2)))
    empty = lloyd_round([1, 5, 8], (1, 1))
    check("CL-E05 empty cluster counts, centers and objectives",
          ((empty[0].count(0), empty[0].count(1)), *empty[1:]),
          ((3, 0), (F(14, 3), 1), 65, F(74, 3)))
    check("CL-E05 formerly empty cluster can receive a point",
          lloyd_round([1, 5, 8], empty[1])[0], (1, 0, 0))


def check_hierarchy_and_density():
    points = [0, 2, 5, 9]
    check("CL-E06 single merges and cut", hierarchy(points, 0, F(9, 2)),
          ((2, 3, 4), [(0, 2, 5, 9)]))
    check("CL-E06 complete merges and cut", hierarchy(points, 1, F(9, 2)),
          ((2, 4, 9), [(0, 2), (5, 9)]))
    check("CL-E07 single, complete, average", linkage_distances((0, 2), (5, 9)),
          (3, 9, 6))
    check("CL-E08 counts, types, labels", dbscan([0, 1, 2, 3, 8], 1, 3),
          ((2, 3, 3, 2, 1), ("border", "core", "core", "border", "noise"),
           (0, 0, 0, 0, -1)))

    repeated = [-2, -2, -2, -1, 0, 1, 2, 2, 2]
    counts, types, from_left = dbscan(repeated, 1, 4)
    _, reversed_types, from_right = dbscan(repeated, 1, 4, reversed(range(9)))
    check("CL-E09 counts", counts, (4, 4, 4, 5, 3, 5, 4, 4, 4))
    check("CL-E09 types", types, ("core",) * 4 + ("border",) + ("core",) * 4)
    check("CL-E09 types unchanged when scan reversed", reversed_types, types)
    check("CL-E09 labels, left first", from_left, (0, 0, 0, 0, 0, 1, 1, 1, 1))
    check("CL-E09 labels, right first", from_right, (1, 1, 1, 1, 0, 0, 0, 0, 0))


def check_evaluation():
    a = mean([abs(2 - 0)])
    b = mean([abs(2 - x) for x in (6, 10)])
    check("CL-E10 a, b and silhouette", (a, b, (b - a) / max(a, b)), (2, 6, F(2, 3)))

    points = (0, 2, 8)
    pair_losses = tuple(sum((x - mean(pair)) ** 2 for x in pair)
                        for pair in combinations(points, 2))
    check("CL-E11 all K=2 pair losses", pair_losses, (2, 32, 18))
    check("CL-E11 global optimum for K=1,2,3",
          (sum((x - mean(points)) ** 2 for x in points), min(pair_losses),
           sum((x - mean((x,))) ** 2 for x in points)), (F(104, 3), 2, 0))

    points = (0, 1, 2, 6, 8, 10, 20)
    runs = (
        (1, [(0, 1, 2)], F(4, 7)),
        (2, [(0, 1, 2), (6, 8, 10)], F(1, 7)),
        (4, [(0, 1, 2, 6, 8, 10)], F(1, 7)),
    )
    for eps, expected_groups, ratio in runs:
        _, types, labels = dbscan(points, eps, 3)
        unique_labels = sorted(set(labels) - {-1})
        groups = [tuple(x for x, tag in zip(points, labels) if tag == label)
                  for label in unique_labels]
        check(f"CL-E12 eps={eps} groups, count, noise ratio",
              (groups, len(unique_labels), F(labels.count(-1), len(points))),
              (expected_groups, len(expected_groups), ratio))
        if eps == 4:
            check("CL-E12 eps=4 direct core bridge", (abs(2 - 6), types[2], types[3]),
                  (4, "core", "core"))


def check_project():
    points = [0, 1, 2, 6, 8, 10, 20]
    check("project K-means seed (0,6)", fixed_point(points, (0, 6)),
          ((0, 0, 0, 0, 1, 1, 1), (F(9, 4), F(38, 3)), F(1241, 12)))
    check("project K-means seed (0,20)", fixed_point(points, (0, 20)),
          ((0, 0, 0, 0, 0, 0, 1), (F(9, 2), 20), F(167, 2)))
    check("project single-link cut at distance two", hierarchy(points, 0, 2),
          ((1, 1, 2, 2, 4, 10), [(0, 1, 2), (6, 8, 10), (20,)]))
    check("project complete-link cut at distance two", hierarchy(points, 1, 2),
          ((1, 2, 2, 4, 10, 20), [(0, 1, 2), (6, 8), (10,), (20,)]))


if __name__ == "__main__":
    check_kmeans()
    check_hierarchy_and_density()
    check_evaluation()
    check_project()
