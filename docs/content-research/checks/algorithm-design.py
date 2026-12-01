"""Recompute the examples in algorithm-design.json with the Python standard library."""

from collections import deque
from itertools import combinations, permutations
from math import inf


def greedy_cover(points, width, *, inclusive=True):
    ordered = sorted(points)
    intervals = []
    i = 0
    while i < len(ordered):
        start = ordered[i]
        end = start + width
        intervals.append((start, end))
        i += 1
        while i < len(ordered) and (
            ordered[i] <= end if inclusive else ordered[i] < end
        ):
            i += 1
    return intervals


def cover_oracle(points, width):
    starts = sorted(set(points))
    for count in range(len(starts) + 1):
        for selected in combinations(starts, count):
            if all(any(a <= p <= a + width for a in selected) for p in starts):
                return count
    raise AssertionError("A singleton interval at each point is always feasible")


def merge_count(values):
    if len(values) < 2:
        return list(values), 0
    half = len(values) // 2
    left, left_count = merge_count(values[:half])
    right, right_count = merge_count(values[half:])
    count = left_count + right_count
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            count += len(left) - i
            j += 1
    return merged + left[i:] + right[j:], count


def inversion_oracle(values):
    return sum(a > b for a, b in combinations(values, 2))


def merge_comparison_bound(n):
    if n == 1:
        return 0
    return 2 * merge_comparison_bound(n // 2) + n - 1


def independent_choices(weights):
    table = [0]
    take_last = [False]
    for i, weight in enumerate(weights):
        before = max(0, i - 1)
        take = table[before] + weight
        take_last.append(take > table[-1])
        table.append(max(take, table[-1]))
    selected = []
    i = len(weights)
    while i > 0:
        if take_last[i]:
            selected.append(i - 1)
            i -= 2
        else:
            i -= 1
    return table, tuple(reversed(selected))


def independent_oracle(weights):
    indices = range(len(weights))
    return max(
        sum(weights[i] for i in selected)
        for size in range(len(weights) + 1)
        for selected in combinations(indices, size)
        if all(b - a > 1 for a, b in zip(selected, selected[1:]))
    )


def dag_paths(graph, order, start):
    distance = dict.fromkeys(order, inf)
    distance[start] = 0
    path = {start: (start,)}
    for a in order:
        for b, weight in graph[a]:
            if distance[a] + weight < distance[b]:
                distance[b] = distance[a] + weight
                path[b] = path[a] + (b,)
    return distance, path


def shortest_simple_path(graph, start, end):
    middle = sorted(set(graph) - {start, end})
    weight = {(a, b): w for a, edges in graph.items() for b, w in edges}
    candidates = []
    for length in range(len(middle) + 1):
        for permutation in permutations(middle, length):
            sequence = (start,) + permutation + (end,)
            edges = list(zip(sequence, sequence[1:]))
            if all(edge in weight for edge in edges):
                candidates.append((sum(weight[edge] for edge in edges), sequence))
    return min(candidates)


def bfs(graph, start):
    queue = deque([start])
    distance = {start: 0}
    paths = {start: (start,)}
    order = []
    while queue:
        a = queue.popleft()
        order.append(a)
        for b in graph[a]:
            if b not in distance:
                distance[b] = distance[a] + 1
                paths[b] = paths[a] + (b,)
                queue.append(b)
    return order, distance, paths


def first_depth_path(graph, current, end):
    if current == end:
        return (current,)
    for neighbor in graph[current]:
        suffix = first_depth_path(graph, neighbor, end)
        if suffix:
            return (current,) + suffix
    return ()


def dijkstra_finalizing(graph, start):
    distance = dict.fromkeys(graph, inf)
    distance[start] = 0
    predecessor = {}
    todo = set(graph)
    while todo:
        a = min(todo, key=distance.get)
        if distance[a] == inf:
            break
        todo.remove(a)
        for b, weight in graph[a]:
            if b in todo and distance[a] + weight < distance[b]:
                distance[b] = distance[a] + weight
                predecessor[b] = (a, weight)
    return distance, predecessor


def spanning_weight(vertices, edges):
    neighbor = {a: [] for a in vertices}
    for a, b, _ in edges:
        neighbor[a].append(b)
        neighbor[b].append(a)
    reached = bfs(neighbor, vertices[0])[1]
    if len(reached) == len(vertices):
        return sum(weight for _, _, weight in edges)
    return inf


def main():
    lesson_points = [0, 1, 3, 5, 7, 8, 12]
    lesson_intervals = greedy_cover(lesson_points, 3)
    assert lesson_intervals == [(0, 3), (5, 8), (12, 15)]
    assert cover_oracle(lesson_points, 3) == 3
    print("lesson: 3 intervals, anchors 0, 5, 12")

    points = [5, 1, 1, 2, 4]
    assert greedy_cover(points, 1) == [(1, 2), (4, 5)]
    assert cover_oracle(points, 1) == 2 and not greedy_cover([], 1)
    print("AG-E01: 2 intervals; empty input 0")

    points = [-4, -2, 0, 1, 4, 5, 9]
    intervals = greedy_cover(points, 3)
    assert intervals == [(-4, -1), (0, 3), (4, 7), (9, 12)]
    starts = [a for a, _ in intervals]
    assert [b - a for a, b in zip(starts, starts[1:])] == [4, 4, 5]
    assert cover_oracle(points, 3) == 4
    print("AG-E02: 4 anchors; consecutive gaps 4, 4, 5")

    assert greedy_cover([0, 2, 3, 6, 8], 2) == [(0, 2), (3, 5), (6, 8)]
    assert cover_oracle([0, 2, 3, 6, 8], 2) == 3
    assert cover_oracle([], 0) == 0 and cover_oracle([2, 2, 5], 0) == 2
    print("AG-E03: minimum 3; empty 0; duplicate zero-width 2")

    values = [9, 2, 7, 1, 5]
    assert merge_count(values) == ([1, 2, 5, 7, 9], 7)
    assert inversion_oracle(values[:2]) == 1 and inversion_oracle(values[2:]) == 2
    assert sum(a > b for a in values[:2] for b in values[2:]) == 4
    assert merge_count([3, 3, 1]) == ([1, 3, 3], 2)
    print("AG-E04: left 1, right 2, cross 4, total 7; ties example 2")

    assert merge_comparison_bound(8) == 17
    for k in range(10):
        n = 2**k
        assert merge_comparison_bound(n) == n * k - n + 1
    print("AG-E05: comparison bound 17 at n=8; expression checked for 10 powers")

    weights = [9, 14, 9]
    assert max(weights) == 14 and independent_oracle(weights) == 18
    print("AG-E06: greedy 14 versus optimum 18")

    weights = [8, 13, 8, 5, 6]
    table, selected = independent_choices(weights)
    assert table == [0, 8, 13, 16, 18, 22] and selected == (0, 2, 4)
    assert independent_oracle(weights) == table[-1]
    assert independent_choices([]) == ([0], ())
    print("AG-E07: states 0, 8, 13, 16, 18, 22; indices 0, 2, 4")

    dag = {"S": [("A", 4), ("B", 2)], "A": [("C", -5), ("T", 8)],
           "B": [("C", 1)], "C": [("T", 3)], "T": []}
    distance, paths = dag_paths(dag, "SABCT", "S")
    assert distance == {"S": 0, "A": 4, "B": 2, "C": -1, "T": 2}
    assert (distance["T"], paths["T"]) == shortest_simple_path(dag, "S", "T")
    assert paths["T"] == ("S", "A", "C", "T")
    print("AG-E08: distances 0, 4, 2, -1, 2; S-A-C-T")

    graph = {"S": "BA", "B": "CD", "A": "T", "C": "T", "D": "T",
             "T": "", "U": ""}
    order, distance, paths = bfs(graph, "S")
    assert order == list("SBACDT")
    assert distance["T"] == 2 and paths["T"] == ("S", "A", "T")
    assert "U" not in distance and first_depth_path(graph, "S", "T") == tuple("SBCT")
    print("AG-E09: S,B,A,C,D,T; lengths 2 vs 3; U unreachable")

    negative = {"s": [("a", 2), ("b", 5)], "a": [], "b": [("a", -4)]}
    assert dijkstra_finalizing(negative, "s")[0]["a"] == 2
    assert shortest_simple_path(negative, "s", "a") == (1, ("s", "b", "a"))
    positive = {"s": [("a", 2), ("b", 5)], "a": [("b", 1)], "b": []}
    assert dijkstra_finalizing(positive, "s")[0]["b"] == 3
    print("AG-E10: negative-edge failure 2 vs 1; nonnegative example 3")

    vertices = "ABCD"
    edges = [("A", "B", 2), ("A", "C", 4), ("A", "D", 10),
             ("B", "C", 3), ("B", "D", 6), ("C", "D", 3)]
    tree = [edges[i] for i in (0, 3, 5)]
    assert spanning_weight(vertices, tree) == 8
    assert min(spanning_weight(vertices, e) for e in combinations(edges, 3)) == 8
    for cut, wanted in zip(("A", "AB", "ABC"), tree):
        assert min((e for e in edges if (e[0] in cut) != (e[1] in cut)),
                   key=lambda e: e[2]) == wanted
    graph = {a: [] for a in vertices}
    for a, b, weight in edges:
        graph[a].append((b, weight))
        graph[b].append((a, weight))
    distance, predecessor = dijkstra_finalizing(graph, "A")
    assert distance == {"A": 0, "B": 2, "C": 4, "D": 7}
    assert predecessor == {"B": ("A", 2), "C": ("A", 4), "D": ("C", 3)}
    assert sum(weight for _, weight in predecessor.values()) == 9
    print("AG-E11: MST weight 8; shortest-path tree weight 9")

    assert len(greedy_cover([0, 2, 4], 2, inclusive=False)) == 3
    assert len(greedy_cover([0, 2, 4], 2)) == 2
    cases = 0
    for size in range(7):
        for points in combinations(range(6), size):
            for width in range(4):
                intervals = greedy_cover(points, width)
                assert len(intervals) == cover_oracle(points, width)
                assert all(b - a == width for a, b in intervals)
                assert all(any(a <= p <= b for a, b in intervals) for p in points)
                cases += 1
    assert cases == 256
    print("AG-E12: closed 2 vs strict 3; all 256 cases verified")

    project = [-3, -1, 0, 3, 4, 9]
    assert greedy_cover(project, 2) == [(-3, -1), (0, 2), (3, 5), (9, 11)]
    assert cover_oracle(project, 2) == 4
    print("project: 4 intervals and 4 anchors")


if __name__ == "__main__":
    main()
