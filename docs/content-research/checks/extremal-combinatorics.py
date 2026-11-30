"""Recalculate and enumerate the extremal-combinatorics examples."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from math import ceil, comb


def record(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def edge(u, v):
    return min(u, v), max(u, v)


def complete_multipartite(parts):
    return {edge(u, v) for left, right in combinations(parts, 2) for u in left for v in right}


def part_sizes_to_edges(sizes):
    return sum(a * b for a, b in combinations(sizes, 2))


def triangles(edges, n):
    return sum(all(pair in edges for pair in combinations(vertices, 2))
               for vertices in combinations(range(n), 3))


def partition_by_degree(edges, n):
    degrees = Counter(v for pair in edges for v in pair)
    maximum = max(range(n), key=lambda v: degrees[v])
    left = {other for u, v in edges for current, other in [(u, v), (v, u)] if current == maximum}
    right = set(range(n)) - left
    within = sum(u in right and v in right for u, v in edges)
    cross = sum((u in left) != (v in left) for u, v in edges)
    missing = len(left) * len(right) - cross
    return len(left), len(right), within, cross, missing


def triangle_free_graphs(n):
    universe = list(combinations(range(n), 2))
    index = {pair: i for i, pair in enumerate(universe)}
    excluded = [sum(1 << index[e] for e in combinations(vertices, 2)) for vertices in combinations(range(n), 3)]
    for mask in range(1 << len(universe)):
        if not any(mask & test == test for test in excluded):
            yield {e for i, e in enumerate(universe) if mask & (1 << i)}


parts = [list(range(2 * block, 2 * block + 2)) for block in range(5)]
edges = {edge(u, v) for k in range(5) for u in parts[k] for v in parts[(k + 1) % 5]}
left, right, removed, cross, added = partition_by_degree(edges, 10)
deficit = 10**2 // 4 - len(edges)
record("example edges, forbidden copies, parts, removed, cross, added, edit, deficit", (len(edges), triangles(edges, 10), left, right, removed, cross, added, removed + added, deficit), (20, 0, 4, 6, 4, 16, 8, 12, 5))
assert removed <= deficit and added <= 2 * deficit and removed + added <= 3 * deficit

parts = [list(range(6)), list(range(6, 13))]
edges = complete_multipartite(parts)
record("EC-E01 part sizes, edges, triangles", ([len(p) for p in parts], len(edges), triangles(edges, 13)), ([6, 7], 42, 0))
parts = [range(4), range(4, 8), range(8, 11)]
edges = complete_multipartite(parts)
cliques = sum(all(e in edges for e in combinations(vertices, 2)) for vertices in combinations(range(11), 4))
record("EC-E02 part sizes, edges, K4 copies", ([len(p) for p in parts], len(edges), cliques), ([4, 4, 3], 40, 0))
part_counts = [part_sizes_to_edges(s) for s in [(6, 4, 2), (5, 4, 3), (4, 4, 4)]]
record("EC-E03 edge counts and increments", (part_counts, [b - a for a, b in zip(part_counts, part_counts[1:])]), ([44, 47, 48], [3, 1]))

record("EC-E04 integer Mantel upper bound for n=7", 7**2 // 4, 12)
max_by_order = {}
for n in (5, 6):
    distribution = Counter()
    for graph in triangle_free_graphs(n):
        total_edges = len(graph)
        distribution[total_edges] += 1
        degrees = Counter(v for pair in graph for v in pair)
        sum_squared = sum(value**2 for value in degrees.values())
        assert (2 * total_edges)**2 <= n * sum_squared <= n**2 * total_edges
        _, _, removed, _, added = partition_by_degree(graph, n)
        deficit = n**2 // 4 - total_edges
        assert 0 <= removed <= deficit and 0 <= added <= 2 * deficit
    max_by_order[n] = (max(distribution), distribution[max(distribution)], sum(distribution.values()))
record("EC-E05 labelled candidate count, maximum, number of maximizers", (2**comb(5, 2), *max_by_order[5][:2]), (1024, 6, 10))
print("Supplementary exhaustive n=6 maximum, number of maximizers, K3-free graphs:", max_by_order[6])

n, m, d = 20, 97, 11
cross_capacity = d * (n - d)
max_removed = cross_capacity - m
max_added = cross_capacity - (m - max_removed)
deficit = n**2 // 4 - m
record("EC-E06 cross capacity, removed, added, edits, total deficit", (cross_capacity, max_removed, max_added, max_removed + max_added, deficit), (99, 2, 4, 6, 3))
old = complete_multipartite([range(6), range(6, 10)])
new = complete_multipartite([range(5), range(5, 10)])
record("EC-E07 old edge count, deficit, edits to selected balanced graph", (len(old), len(new) - len(old), len(old - new), len(new - old), len(old ^ new)), (24, 1, 4, 5, 9))
graph = complete_multipartite([range(4), range(4, 9)])
odd_cycle_exists = any(all(edge(u, cycle[(i + 1) % 5]) in graph for i, u in enumerate(cycle))
                       for cycle in permutations(range(9), 5))
record("EC-E08 density, construction edges, forbidden cycle exists", (1 - F(1, 3 - 1), len(graph), odd_cycle_exists), (F(1, 2), 20, False))

record("EC-E09 two counts for regular case", (9 * comb(4, 2), comb(9, 2)), (54, 36))
middle = [set(values) for values in combinations(range(6), 3)]
assert all(not (a <= b or b <= a) for a, b in combinations(middle, 2))
record("EC-E10 central layer size and LYM mass", (len(middle), sum(F(1, comb(6, len(s))) for s in middle)), (20, 1))
maximum_threes = max(k for k in range(comb(6, 3) + 1) if F(6, comb(6, 2)) + F(k, comb(6, 3)) <= 1)
record("EC-E11 two layer sizes and maximum allowed by LYM", (comb(6, 2), comb(6, 3), maximum_threes), (15, 20, 12))

p = F(1, 4)
expected_edges = comb(12, 2) * p
expected_triangles = comb(12, 3) * p**3
difference = expected_edges - expected_triangles
record("EC-E12 expected edges, triangles, difference, integer existence bound", (expected_edges, expected_triangles, difference, ceil(difference)), (F(33, 2), F(55, 16), F(209, 16), 14))
