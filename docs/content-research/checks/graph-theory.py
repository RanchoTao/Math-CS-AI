"""Recompute the examples on small finite graphs using only the standard library."""

from collections import deque
from itertools import combinations, product


def check(label, actual, expected):
    assert actual == expected, f"{label}: {actual!r} != {expected!r}"
    print(f"{label}: {actual}")


def edge_set(pairs):
    return {frozenset(pair) for pair in pairs}


def adjacency(vertices, edges):
    neighbors = {vertex: set() for vertex in vertices}
    for a, b in edges:
        neighbors[a].add(b)
        neighbors[b].add(a)
    return neighbors


def components(vertices, edges):
    neighbors = adjacency(vertices, edges)
    seen = set()
    parts = []
    for start in vertices:
        if start in seen:
            continue
        waiting = [start]
        reached = {start}
        while waiting:
            vertex = waiting.pop()
            for other in neighbors[vertex] - reached:
                reached.add(other)
                waiting.append(other)
        parts.append(frozenset(reached))
        seen.update(reached)
    return set(parts)


def shortest(vertices, edges, start, goal):
    neighbors = adjacency(vertices, edges)
    pending = deque([(start,)])
    seen = {start}
    while pending:
        path = pending.popleft()
        vertex = path[-1]
        if vertex == goal:
            return path
        for neighbor in sorted(neighbors[vertex] - seen):
            seen.add(neighbor)
            pending.append(path + (neighbor,))
    return ()


def colorings(vertices, edges, num_colors):
    for colors in product(range(1, num_colors + 1), repeat=len(vertices)):
        assignment = dict(zip(vertices, colors))
        if all(assignment[a] != assignment[b] for a, b in edges):
            yield assignment


def greedy(vertices, edges, order):
    neighbors = adjacency(vertices, edges)
    colors = {}
    for vertex in order:
        used = {colors[neighbor] for neighbor in neighbors[vertex] if neighbor in colors}
        chosen = next(color for color in range(1, len(vertices) + 1) if color not in used)
        colors[vertex] = chosen
    return tuple(colors[vertex] for vertex in order)


def covering_matchings(neighbors, removed=None):
    options = [sorted(values - {removed}) for values in neighbors.values()]
    return [assignment for assignment in product(*options) if len(set(assignment)) == len(assignment)]


def max_matching_size(neighbors):
    maximum = 0
    for assignment in product(*[(None, *sorted(options)) for options in neighbors.values()]):
        assigned = [right for right in assignment if right is not None]
        if len(set(assigned)) == len(assigned):
            maximum = max(maximum, len(assigned))
    return maximum


def hall_surplus(neighbors):
    vertices = tuple(neighbors)
    return {
        group: len(set().union(*(neighbors[vertex] for vertex in group))) - len(group)
        for size in range(1, len(vertices) + 1)
        for group in combinations(vertices, size)
    }


def verify_matching_lesson():
    neighbors = {"a": {1, 2}, "b": {2, 3}, "c": {3, 4}}
    check("worked nonempty Hall surpluses", list(hall_surplus(neighbors).values()), [1, 1, 1, 1, 2, 1, 1])
    check("worked matchings after a deletion", [covering_matchings(neighbors, item) for item in range(1, 5)], [
        [(2, 3, 4)], [(1, 3, 4)], [(1, 2, 4)], [(1, 2, 3)],
    ])
    options = list(product("abc", range(1, 5)))
    cases = 0
    robust = 0
    for bits in product((False, True), repeat=len(options)):
        graph = {vertex: set() for vertex in "abc"}
        for (left, right), present in zip(options, bits):
            if present:
                graph[left].add(right)
        criterion = all(surplus >= 1 for surplus in hall_surplus(graph).values())
        continues = all(covering_matchings(graph, removed) for removed in range(1, 5))
        assert criterion == continues
        cases += 1
        robust += continues
    check("fixed bipartition cases for Hall deletion", cases, 4096)
    print("Hall deletion cases satisfying the criterion:", robust)
    assert not hall_surplus({})
    assert covering_matchings({}, 1) == [()]


def check_graph_exercises():
    vertices = "abcdef"
    edges = edge_set(("ab", "ac", "ad", "bc", "cd", "ce", "ef"))
    degrees = [len(values) for values in adjacency(vertices, edges).values()]
    picked = set("acef")
    induced = sorted("".join(sorted(edge)) for edge in edges if edge <= picked)
    check("GT-E01 degrees, sum, edges, and induced subgraph", (degrees, sum(degrees), len(edges), induced),
          ([3, 2, 4, 2, 2, 1], 14, 7, ["ac", "ce", "ef"]))
    assert shortest("acef", edge_set(induced), "a", "f") == ("a", "c", "e", "f")

    shared_cycles = edge_set(("ab", "bc", "ca", "cd", "de", "ef", "fc"))
    bridge_edges = [edge for edge in shared_cycles if len(components(vertices, shared_cycles - {edge})) > 1]
    cuts = []
    for removed in vertices:
        remainder = tuple(vertex for vertex in vertices if vertex != removed)
        part_edges = {edge for edge in shared_cycles if removed not in edge}
        parts = components(remainder, part_edges)
        if len(parts) > 1:
            cuts.append((removed, sorted("".join(sorted(part)) for part in parts)))
    check("GT-E02 edge count, bridges and cut partitions", (len(shared_cycles), bridge_edges, cuts),
          (7, [], [("c", ["ab", "def"])]))

    tree = edge_set(("ab", "ac", "ad", "ce", "ef"))
    augmented = tree | edge_set(("bc",))
    replacement = augmented - edge_set(("ac",))
    check("GT-E03 connectivity and edge count before/after replacement",
          [(len(components(vertices, chosen)), len(chosen)) for chosen in (tree, replacement)], [(1, 5), (1, 5)])
    check("GT-E03 unique tree route, graph route, and old route closed by bc",
          (shortest(vertices, tree, "b", "e"), shortest(vertices, edges, "b", "e"),
           shortest(vertices, tree, "b", "c")), (tuple("bace"), tuple("bce"), tuple("bac")))

    hex_path = edge_set(("ab", "bc", "cd", "de", "ef", "fa", "cg", "gh"))
    same_color_edge = edge_set(("he",))
    colors = {vertex: int(vertex in "bdfg") + 1 for vertex in "abcdefgh"}
    assert all(colors[a] != colors[b] for a, b in hex_path)
    assert not list(colorings("abcdefgh", hex_path | same_color_edge, 2))
    witness = "cdehgc"
    assert edge_set(zip(witness, witness[1:])) <= hex_path | same_color_edge
    check("GT-E04 valid sides and odd cycle length",
          ("".join(v for v in colors if colors[v] == 1), "".join(v for v in colors if colors[v] == 2), len(witness) - 1),
          ("aceh", "bdfg", 5))

    neighbors = {"a": {"p", "q"}, "b": {"p", "r"}, "c": {"q"}}
    candidates = {(left, right) for left in neighbors for right in neighbors[left]}
    matching = {("a", "q"), ("b", "r")}
    endpoints = set().union(*map(set, matching))
    assert all(set(pair) & endpoints for pair in candidates - matching)
    path = [("c", "q"), ("a", "q"), ("a", "p")]
    assert set(path) <= candidates and [pair in matching for pair in path] == [False, True, False]
    assert {"c", "p"}.isdisjoint(endpoints)
    bigger = matching ^ set(path)
    assert len(set().union(*map(set, bigger))) == 2 * len(bigger)
    check("GT-E05 augmented matching and maximum size", (sorted(bigger), max_matching_size(neighbors)),
          ([("a", "p"), ("b", "r"), ("c", "q")], 3))

    bottleneck = {"a": {"p"}, "b": {"p", "q"}, "c": {"q"}, "d": {"r", "s"}}
    witness = ("a", "b", "c")
    check("GT-E06 bottleneck, maximum size, and number of covers",
          (hall_surplus(bottleneck)[witness], max_matching_size(bottleneck), len(covering_matchings(bottleneck))),
          (-1, 3, 0))
    assert all(right in bottleneck[left] for left, right in (("a", "p"), ("c", "q"), ("d", "r")))

    modified = {"a": {1}, "b": {2, 3}, "c": {3, 4}}
    check("GT-E07 covers with and without deletion",
          (covering_matchings(modified), [covering_matchings(modified, removed) for removed in range(1, 5)]),
          ([(1, 2, 3), (1, 2, 4), (1, 3, 4)], [[], [(1, 3, 4)], [(1, 2, 4)], [(1, 2, 3)]]))

    rim = "abcde"
    wheel = edge_set(("ab", "bc", "cd", "de", "ea")) | edge_set(("o" + v for v in rim + "f"))
    degrees = adjacency("abcdeof", wheel)
    clique = max(len(group) for size in range(1, 8) for group in combinations("abcdeof", size)
                 if edge_set(combinations(group, 2)) <= wheel)
    sample_color = dict(zip("abcdeof", (1, 2, 1, 2, 3, 4, 1)))
    assert all(sample_color[a] != sample_color[b] for a, b in wheel)
    minimum = next(num for num in range(1, 5) if next(colorings("abcdeof", wheel, num), None) is not None)
    check("GT-E08 chromatic number, maximum degree, clique size", (minimum, max(map(len, degrees.values())), clique),
          (4, 6, 3))

    crown_vertices = ("a1", "a2", "a3", "b1", "b2", "b3", "h")
    crown_edges = edge_set((f"a{i}", f"b{j}") for i in range(1, 4) for j in range(1, 4) if i != j)
    crown_edges |= edge_set((("h", "a3"),))
    alternating = ("a1", "b1", "a2", "b2", "a3", "b3", "h")
    check("GT-E09 two greedy orders", (greedy(crown_vertices, crown_edges, alternating),
                                      greedy(crown_vertices, crown_edges, crown_vertices)),
          ((1, 1, 2, 2, 3, 3, 1), (1, 1, 1, 2, 2, 2, 2)))
    assert not list(colorings(crown_vertices, crown_edges, 1))
    assert list(colorings(crown_vertices, crown_edges, 2))

    color_edges = edge_set(("ab", "bc", "ca", "cd", "de", "ea"))
    found = list(colorings("abcde", color_edges, 3))
    check("GT-E10 labeled colorings and fixed triangle cases",
          (len(found), [(row["d"], row["e"]) for row in found if [row[v] for v in "abc"] == [1, 2, 3]]),
          (18, [(1, 2), (1, 3), (2, 3)]))

    pruned = shared_cycles - edge_set(("ab",))
    odds = [vertex for vertex, items in adjacency(vertices, pruned).items() if len(items) % 2]
    for walk, target in (("cabcdefc", shared_cycles), ("acdefcb", pruned)):
        walked_edges = [frozenset(pair) for pair in zip(walk, walk[1:])]
        assert set(walked_edges) == target and len(walked_edges) == len(target)
    check("GT-E11 two trail lengths and odd vertices", (len(shared_cycles), len(pruned), odds),
          (7, 6, ["a", "b"]))

    forest_vertices = tuple(range(10))
    forest = edge_set(((1, 2), (2, 3), *((4, n) for n in range(5, 10))))
    forest_parts = components(forest_vertices, forest)
    assert all(len(components(forest_vertices, forest | {frozenset(new)})) >= 2
               for new in combinations(forest_vertices, 2))
    tree = forest | edge_set(((0, 1), (3, 4)))
    old_route = shortest(forest_vertices, tree, 2, 9)
    check("GT-E12 counts and cycle formed after adding 2-9",
          (len(forest), len(forest_parts), len(tree), len(components(forest_vertices, tree)), old_route + (2,)),
          (7, 3, 9, 1, (2, 3, 4, 9, 2)))


if __name__ == "__main__":
    check("entry two-element subsets", list(combinations("abc", 2)), [("a", "b"), ("a", "c"), ("b", "c")])
    verify_matching_lesson()
    check_graph_exercises()
