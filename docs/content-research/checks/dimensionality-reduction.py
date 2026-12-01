"""Recompute the dimensionality-reduction examples with Python's standard library."""

from collections import Counter
from fractions import Fraction as F
from heapq import heappop, heappush
from math import inf, isclose, sqrt


def mean_and_covariance(points):
    mean = tuple(F(sum(column), len(column)) for column in zip(*points))
    centered = [tuple(value - m for value, m in zip(point, mean)) for point in points]
    covariance = tuple(tuple(F(sum(row[i] * row[j] for row in centered), len(points))
                             for j in range(len(mean))) for i in range(len(mean)))
    return mean, centered, covariance


def project(vector, axis):
    coefficient = F(sum(x * u for x, u in zip(vector, axis)), sum(u*u for u in axis))
    return tuple(coefficient * component for component in axis)


def squared_error(left, right):
    return sum((x-y)**2 for x, y in zip(left, right))


def average(numbers):
    return F(sum(numbers), len(numbers))


def distances(graph, source):
    remaining = [(0, source)]
    visited = {}
    while remaining:
        distance, vertex = heappop(remaining)
        if vertex in visited:
            continue
        visited[vertex] = distance
        for neighbor, weight in graph[vertex]:
            if neighbor not in visited:
                heappush(remaining, (distance + weight, neighbor))
    return {vertex: visited.get(vertex, inf) for vertex in graph}


def main():
    original = [(-3, -1), (-3, 3), (3, -1), (3, 3)]
    mean, centered, covariance = mean_and_covariance(original)
    test_axis = (1, 0)
    projections = [project(row, test_axis) for row in centered]
    recovered = [tuple(value + m for value, m in zip(row, mean)) for row in projections]
    mse = average([squared_error(left, right) for left, right in zip(original, recovered)])
    total = sum(covariance[i][i] for i in range(len(covariance)))
    ratio = covariance[0][0] / total
    assert mean == (0, 1) and covariance == ((9, 0), (0, 4))
    assert recovered[-1] == (3, 1) and mse == 4 and ratio == F(9, 13)
    print('Lesson example:', mean, covariance, recovered, mse, ratio)

    for axis in [(1, 0), (0, 1), (F(3, 5), F(4, 5)), (-1, 0)]:
        errors = [squared_error(row, project(row, axis)) for row in centered]
        assert sum(u*u for u in axis) == 1 and average(errors) >= 4
        assert average(errors) == total - 9*axis[0]**2 - 4*axis[1]**2
    print('Lesson derivation: four unit directions satisfy the exact identity and lower bound')

    mean1, points1, c1 = mean_and_covariance([(1, 2), (3, 8), (5, 2)])
    assert mean1 == (3, 4) and points1 == [(-2, -2), (0, 4), (2, -2)]
    assert c1 == ((F(8, 3), 0), (0, 8))
    print('DR-E01:', mean1, points1, c1)

    eigenpairs = [(6, (1, 1)), (2, (1, -1))]
    for coefficient, (x, y) in eigenpairs:
        assert (4*x + 2*y, 2*x + 4*y) == (coefficient*x, coefficient*y)
    point = (2, 0)
    reconstruction = project(point, eigenpairs[0][1])
    score = 2 / sqrt(2)
    assert isclose(score, sqrt(2)) and reconstruction == (1, 1)
    assert squared_error(point, reconstruction) == 2
    print('DR-E02:', [value for value, _ in eigenpairs], score, reconstruction, 2)

    eigenvalues = (9, 4, 1)
    below, above = (F(sum(eigenvalues[:k]), sum(eigenvalues)) for k in (1, 2))
    assert below == F(9, 14) and above == F(13, 14)
    assert below < F(9, 10) <= above and sum(eigenvalues[2:]) == 1
    print('DR-E03:', below, above, 'two directions; discarded variance 1')

    converted = tuple(F(sv*sv, 4) for sv in (6, 4, 2))
    assert converted == eigenvalues
    print('DR-E04:', converted)

    axes = (100, 4)
    scaled = axes[0], axes[1] * 10**2
    standardized = tuple(F(value, value) for value in scaled)
    assert scaled == (100, 400) and axes[0] > axes[1] and scaled[0] < scaled[1]
    assert standardized == (1, 1)
    print('DR-E05:', axes, scaled, standardized, 'first axis changes from x to y')

    train, held = [2, 4, 6], 100
    train_mean, merged_mean = average(train), average(train + [held])
    transformed = held - train_mean, held - merged_mean
    assert (train_mean, merged_mean) == (4, 28) and transformed == (96, 72)
    print('DR-E06:', train_mean, merged_mean, transformed)

    loading = (2, 1)
    noise = (1, 3)
    shared = tuple(tuple(a*b for b in loading) for a in loading)
    combined = tuple(tuple(value + (noise[i] if i == j else 0) for j, value in enumerate(row))
                     for i, row in enumerate(shared))
    assert shared == ((4, 2), (2, 1)) and combined == ((5, 2), (2, 4))
    print('DR-E07:', shared, combined)

    latent_mean, z = (1, -2), 3
    decoded = tuple(m + w*z for m, w in zip(latent_mean, loading))
    negated = tuple(-value for value in loading)
    assert tuple(m + w*(-z) for m, w in zip(latent_mean, negated)) == decoded == (7, 1)
    assert tuple(tuple(a*b for b in negated) for a in negated) == shared
    print('DR-E08:', decoded, 'unchanged when both signs flip')

    graph = {'A': [('B', 1)], 'B': [('A', 1), ('C', 1)],
             'C': [('B', 1), ('D', 2)], 'D': [('C', 2)], 'E': []}
    distance = distances(graph, 'A')
    direct = sqrt(squared_error((0, 0), (1, 3)))
    assert distance['D'] == 4 and distance['E'] == inf and direct < 4
    print('DR-E09:', distance['D'], distance['E'], direct)

    true_neighbors = {'B', 'C'}
    other_neighbors = [{'C', 'D'}, {'D', 'E'}]
    retention = [F(len(neighbors & true_neighbors), len(true_neighbors)) for neighbors in other_neighbors]
    assert retention == [F(1, 2), 0]
    print('DR-E10:', retention)

    grid = [(-5, -1), (-5, 1), (5, -1), (5, 1)]
    _, _, c_grid = mean_and_covariance(grid)
    by_x = {x: Counter(y > 0 for xx, y in grid if xx == x) for x, _ in grid}
    accuracy_x = F(sum(max(counts.values()) for counts in by_x.values()), len(grid))
    accuracy_y = F(sum((y > 0) == (y == 1) for _, y in grid), len(grid))
    trace = sum(c_grid[i][i] for i in range(2))
    ratios = [c_grid[i][i]/trace for i in range(2)]
    assert ratios == [F(25, 26), F(1, 26)] and (accuracy_x, accuracy_y) == (F(1, 2), 1)
    print('DR-E11:', ratios, (accuracy_x, accuracy_y))

    errors = average([4, 1, 4]), average([1, 1, 1])
    preservation = F(sum([2, 2, 1]), 6), F(sum([0, 1, 0]), 6)
    assert errors == (3, 1) and preservation == (F(5, 6), F(1, 6))
    print('DR-E12:', errors, preservation)

    axis_errors = [average([squared_error(row, project(row, axis)) for row in centered])
                   for axis in ((1, 0), (0, 1))]
    assert axis_errors == [4, 9]
    _, _, changed = mean_and_covariance([(x, 2*y) for x, y in original])
    assert changed == ((9, 0), (0, 16))
    print('Project:', axis_errors, 'second-axis rescaling gives', changed)


if __name__ == '__main__':
    main()
