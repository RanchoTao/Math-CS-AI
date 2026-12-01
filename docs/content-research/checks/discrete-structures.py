"""Recompute the finite models in the discrete-structures lesson."""

from itertools import product


def properties(carrier, relation):
    reflexive = all((x, x) in relation for x in carrier)
    symmetric = all((y, x) in relation for x, y in relation)
    antisymmetric = all(x == y or (y, x) not in relation for x, y in relation)
    transitive = all(
        y != u or (x, v) in relation
        for (x, y), (u, v) in product(relation, repeat=2)
    )
    return reflexive, symmetric, antisymmetric, transitive


def blocks_from_relation(carrier, relation):
    return frozenset(frozenset(y for y in carrier if (x, y) in relation) for x in carrier)


def relation_from_blocks(blocks):
    return {pair for block in blocks for pair in product(block, repeat=2)}


def is_partition(carrier, blocks):
    return (
        all(block and block <= set(carrier) for block in blocks)
        and all(sum(x in block for block in blocks) == 1 for x in carrier)
    )


def order_extrema(carrier, relation):
    below = {x: {y for y in carrier if (y, x) in relation} for x in carrier}
    above = {x: {y for y in carrier if (x, y) in relation} for x in carrier}
    return (
        {x for x in carrier if below[x] == {x}},
        {x for x in carrier if above[x] == {x}},
        {x for x in carrier if above[x] == set(carrier)},
        {x for x in carrier if below[x] == set(carrier)},
    )


def transitive_closure(carrier, covers):
    relation = set(covers) | {(x, x) for x in carrier}
    for k in carrier:
        for start, finish in product(carrier, repeat=2):
            if (start, k) in relation and (k, finish) in relation:
                relation.add((start, finish))
    return relation


def neighbors(vertices, edge_list):
    result = {vertex: set() for vertex in vertices}
    for left, right in edge_list:
        result[left].add(right)
        result[right].add(left)
    return result


def simple_paths(start, finish, adjacent):
    if start == finish:
        return [(start,)]
    return [
        (start, *tail)
        for step in sorted(adjacent[start])
        for tail in simple_paths(step, finish, {k: v - {start} for k, v in adjacent.items()})
    ]


def graph_blocks(vertices, edge_list):
    adjacent = neighbors(vertices, edge_list)
    return frozenset(
        frozenset(y for y in vertices if simple_paths(x, y, adjacent)) for x in vertices
    )


def cycle_exists(vertices, edge_list):
    return any(
        simple_paths(edge[0], edge[1], neighbors(vertices, [other for other in edge_list if other != edge]))
        for edge in edge_list
    )


universe = tuple("xyz")
all_pairs = tuple(product(universe, repeat=2))
blocks_seen = set()
for mask in range(1 << len(all_pairs)):
    relation = {pair for i, pair in enumerate(all_pairs) if mask & (1 << i)}
    reflexive, symmetric, _, transitive = properties(universe, relation)
    if reflexive and symmetric and transitive:
        blocks = blocks_from_relation(universe, relation)
        assert is_partition(universe, blocks) and relation_from_blocks(blocks) == relation
        blocks_seen.add(blocks)
assert len(blocks_seen) == 5
print("推导抽查：3 元集合的 512 个二元关系中有 5 个等价关系；逐个往返还原")

vertices = tuple("abcdefg")
tags = dict(zip(vertices, ("白窄", "灰宽", "白窄", "灰宽", "白宽", "白窄", "灰窄"), strict=True))
relation = {(x, y) for x, y in product(vertices, repeat=2) if tags[x] == tags[y]}
expected = frozenset(map(frozenset, ("acf", "bd", "e", "g")))
counts = [sum((x, y) in relation for y in vertices) for x in vertices]
assert blocks_from_relation(vertices, relation) == expected
assert len(relation) == sum(counts) == 15 and counts == [3, 2, 3, 2, 1, 3, 1]
print(f"例子：四块 acf、bd、e、g；行数 {counts}；对数 {len(relation)}")

carrier = "uvwz"
relation = {(x, x) for x in carrier} | {("u", "v"), ("v", "w"), ("u", "w")}
assert properties(carrier, relation) == (True, False, True, True) and len(relation) == 7
print("DSTR-E01：自反、反对称、传递成立，不对称，7 个对")

carrier = "pqr"
chain = {(x, y) for x, y in product(carrier, repeat=2) if abs(carrier.index(x) - carrier.index(y)) <= 1}
assert properties(carrier, chain) == (True, True, False, False)
repair = set(product(carrier, repeat=2)) - chain
assert repair == {("p", "r"), ("r", "p")}
assert len(chain | repair) == 9 and properties(carrier, chain | repair) == (True, True, False, True)
for pair in repair:
    reflexive, symmetric, _, transitive = properties(carrier, chain | {pair})
    assert not (reflexive and symmetric and transitive)
print("DSTR-E02：原有 7 对，最少添加 (p,r)、(r,p) 后共 9 对")

tags = dict(zip(vertices, (2, 0, 2, 1, 0, 2, 1), strict=True))
relation = {(x, y) for x, y in product(vertices, repeat=2) if tags[x] == tags[y]}
expected = frozenset(map(frozenset, ("acf", "be", "dg")))
assert blocks_from_relation(vertices, relation) == expected and len(relation) == 17
print("DSTR-E03：acf、be、dg 三类，共 17 个有序对")

valid_blocks = list(map(set, ("ac", "be", "d")))
overlap_blocks = list(map(set, ("ac", "bc", "de")))
assert is_partition("abcde", valid_blocks) and not is_partition("abcde", overlap_blocks)
relation = relation_from_blocks(valid_blocks)
overlap = relation_from_blocks(overlap_blocks)
assert len(relation) == 9 and {y for x, y in relation if x == "a"} == {"a", "c"}
assert ("a", "c") in overlap and ("c", "b") in overlap and ("a", "b") not in overlap
print("DSTR-E04：P 为划分且给出 9 对；Q 跨两块共享 c，未给出 (a,b)")

carrier = tuple(map(frozenset, ("", "a", "b", "bc", "abc")))
order = {(a, b) for a, b in product(carrier, repeat=2) if a <= b}
covers = {(a, b) for a, b in order if a < b and not any(a < c < b for c in carrier)}
assert {("".join(sorted(a)), "".join(sorted(b))) for a, b in covers} == {
    ("", "a"), ("", "b"), ("a", "abc"), ("b", "bc"), ("bc", "abc")
}
_, _, least, greatest = order_extrema(carrier, order)
assert (least, greatest) == ({frozenset()}, {frozenset("abc")})
assert (frozenset("a"), frozenset("bc")) not in order and (frozenset("bc"), frozenset("a")) not in order
print("DSTR-E05：五条覆盖；{a} 与 {b,c} 不可比；∅ 最小，{a,b,c} 最大")

carrier = "pqrst"
edges = [("p", "r"), ("q", "r"), ("r", "s"), ("r", "t")]
order = transitive_closure(carrier, edges)
assert len(order) == 13
assert order - set(edges) - {(x, x) for x in carrier} == {("p", "s"), ("p", "t"), ("q", "s"), ("q", "t")}
assert order_extrema(carrier, order) == ({"p", "q"}, {"s", "t"}, set(), set())
print("DSTR-E06：4 覆盖 + 4 两步严格对 + 5 自反 = 13；pq 极小，st 极大，无最小或最大")

vertices = "ABCDEF"
route_edges = ["AB", "AC", "BC", "CD", "DE"]
adjacent = neighbors(vertices, route_edges)
degrees = [len(adjacent[x]) for x in vertices]
assert degrees == [2, 2, 3, 2, 1, 0] and sum(degrees) == 2 * len(route_edges) == 10
print(f"DSTR-E07：度 {degrees}；度数和 10，5 条边，F 孤立")

paths = simple_paths("A", "E", adjacent)
assert {"".join(path): len(path) - 1 for path in paths} == {"ACDE": 3, "ABCDE": 4}
walk = "ABACDE"
assert all(y in adjacent[x] for x, y in zip(walk, walk[1:], strict=False))
assert len(walk) - 1 == 5 and len(set(walk)) < len(walk)
cycle = "ABCA"
assert all(y in adjacent[x] for x, y in zip(cycle, cycle[1:], strict=False))
assert len(cycle) - 1 == 3 and len(set(cycle[:-1])) == 3
print("DSTR-E08：ACDE 长 3、ABCDE 长 4；ABCA 是 3 环；ABACDE 是 5 步游走")

blocks = graph_blocks(vertices, route_edges)
assert blocks == frozenset(map(frozenset, ("ABCDE", "F")))
reach = {(x, y) for x, y in product(vertices, repeat=2) if simple_paths(x, y, adjacent)}
assert reach == relation_from_blocks(blocks) and len(reach) == 26
print("DSTR-E09：两可达类 ABCDE、F；关系对数 26")

vertices = "abcdef"
tree_edges = ["ab", "bc", "bd", "de", "df"]
adjacent = neighbors(vertices, tree_edges)
assert simple_paths("c", "f", adjacent) == [tuple("cbdf")]
assert len(graph_blocks(vertices, tree_edges)) == 1 and not cycle_exists(vertices, tree_edges)
assert cycle_exists(vertices, tree_edges + ["cf"]) and len(tree_edges + ["cf"]) == 6
split = [edge for edge in tree_edges if edge != "bd"]
assert graph_blocks(vertices, split) == frozenset(map(frozenset, ("abc", "def")))
assert len(graph_blocks(vertices, split + ["cf"])) == 1 and not cycle_exists(vertices, split + ["cf"])
assert len(split + ["cf"]) == 5
print("DSTR-E10：原图路径 cbdf；直接加边后有 6 边和环；删 bd 后加 cf 恢复 5 边树")

counterexample = ["ab", "bc", "ac", "de", "ef"]
assert len(vertices) == 6 and len(counterexample) == 5
assert len(graph_blocks(vertices, counterexample)) == 2 and cycle_exists(vertices, counterexample)
forest = [edge for edge in counterexample if edge != "ac"]
assert len(forest) == 4 and len(graph_blocks(vertices, forest)) == 2 and not cycle_exists(vertices, forest)
print("DSTR-E11：反例 6 顶点、5 边、2 分量而有环；删 ac 后 4 边、2 分量、无环")

for root, expected_depths, expected_parent in (
    ("a", [0, 1, 2, 2, 3, 3], "a"),
    ("e", [3, 2, 3, 1, 0, 2], "d"),
):
    root_paths = [simple_paths(root, target, adjacent)[0] for target in vertices]
    depths = [len(path) - 1 for path in root_paths]
    parent_b = simple_paths(root, "b", adjacent)[0][-2]
    assert depths == expected_depths and parent_b == expected_parent
    print(f"DSTR-E12：根 {root}，深度 {depths}，b 的父点 {parent_b}")
