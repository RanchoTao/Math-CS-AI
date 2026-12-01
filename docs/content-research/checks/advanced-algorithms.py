"""Recompute the finite examples and probability checks with the Python standard library."""

from collections import defaultdict, deque
from fractions import Fraction
from itertools import combinations, permutations, product


def vertices_of(capacity, source="s", sink="t"):
    return {source, sink} | {vertex for edge in capacity for vertex in edge}


def balance_of(flow):
    balance = defaultdict(int)
    for (tail, head), amount in flow.items():
        balance[tail] += amount
        balance[head] -= amount
    return balance


def feasible(capacity, flow, source="s", sink="t"):
    return (all(0 <= flow[e] <= limit for e, limit in capacity.items())
            and all(value == 0 for node, value in balance_of(flow).items()
                    if node not in (source, sink)))


def residual(capacity, flow):
    adjacency = defaultdict(dict)
    for (u, v), limit in capacity.items():
        if flow[(u, v)] < limit:
            adjacency[u][v] = limit - flow[(u, v)]
        if flow[(u, v)] > 0:
            adjacency[v][u] = flow[(u, v)]
    return adjacency


def augment(flow, graph, path):
    edges = list(zip(path, path[1:]))
    push = min(graph[u][v] for u, v in edges)
    for u, v in edges:
        if (u, v) in flow:
            flow[(u, v)] += push
        else:
            flow[(v, u)] -= push
    return push


def bfs_parents(graph, source):
    parents = {source: None}
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in sorted(graph[u]):
            if v not in parents:
                parents[v] = u
                queue.append(v)
    return parents


def edmonds_karp(capacity, source="s", sink="t"):
    flow = dict.fromkeys(capacity, 0)
    history = []
    while True:
        graph = residual(capacity, flow)
        parents = bfs_parents(graph, source)
        if sink not in parents:
            return flow, set(parents), history
        path = [sink]
        while path[-1] != source:
            path.append(parents[path[-1]])
        path.reverse()
        history.append((path, augment(flow, graph, path)))
        assert feasible(capacity, flow, source, sink)


def cut_capacity(capacity, source_side):
    return sum(limit for (u, v), limit in capacity.items() if u in source_side and v not in source_side)


def enumerate_cuts(capacity, source="s", sink="t"):
    other = sorted(vertices_of(capacity, source, sink) - {source, sink})
    for size in range(len(other) + 1):
        for members in combinations(other, size):
            source_side = {source, *members}
            yield source_side, cut_capacity(capacity, source_side)


def certificate(capacity, flow, source_side, source="s", sink="t"):
    assert source in source_side and sink not in source_side
    assert feasible(capacity, flow, source, sink)
    value = balance_of(flow)[source]
    assert value == cut_capacity(capacity, source_side)
    assert value == min(cost for _, cost in enumerate_cuts(capacity, source, sink))
    return value


def compare_quicksort(pivot_priority):
    comparisons = set()

    def visit(keys):
        if len(keys) < 2:
            return
        pivot, *others = keys
        comparisons.update(tuple(sorted((pivot, value))) for value in others)
        visit([value for value in others if value < pivot])
        visit([value for value in others if value > pivot])

    visit(pivot_priority)
    return comparisons


def matrix_vector(matrix, vector):
    return tuple(sum(a*b for a, b in zip(row, vector)) for row in matrix)


def rent_or_buy(days, rent_first, price=5):
    return days if days <= rent_first else rent_first + price


def report(label, values):
    print(f"{label}: {values}")


def main():
    lesson = {("s", "a"): 3, ("s", "b"): 2, ("a", "c"): 3, ("a", "d"): 3,
              ("b", "c"): 2, ("c", "t"): 2, ("d", "t"): 3}
    flow = dict.fromkeys(lesson, 0)
    paths = ("sact", "sbcadt", "sadt")
    for path, expected_push in zip(paths, (2, 2, 1)):
        graph = residual(lesson, flow)
        assert augment(flow, graph, path) == expected_push
        assert feasible(lesson, flow)
    assert list(flow.values()) == [3, 2, 0, 3, 2, 2, 3]
    reachable = set(bfs_parents(residual(lesson, flow), "s"))
    assert reachable == {"s"} and certificate(lesson, flow, reachable) == 5
    report("Lesson", f"paths={paths}; pushes=(2,2,1); final={list(flow.values())}; cut={{s}} value=5")

    for edge, new_limit, expected in ((("s", "a"), 2, 4), (("a", "c"), 1, 5)):
        changed = dict(lesson)
        changed[edge] = new_limit
        changed_flow, changed_cut, _ = edmonds_karp(changed)
        assert certificate(changed, changed_flow, changed_cut) == expected
        report("Project", f"{edge} changed to {new_limit}; certified value={expected}")

    small = {("s", "u"): 5, ("s", "v"): 4, ("u", "v"): 2, ("u", "t"): 4, ("v", "t"): 4}
    starting = dict(zip(small, (3, 2, 1, 2, 3)))
    assert feasible(small, starting) and balance_of(starting)["s"] == 5
    modified = dict(starting)
    modified[("v", "t")] = 2
    assert not feasible(small, modified) and balance_of(modified)["v"] == -1
    report("AA-E01", "candidate value=5; changing last entry violates conservation at v")

    graph = residual(small, starting)
    assert graph["u"]["v"] == graph["v"]["u"] == 1
    assert (graph["s"]["v"], graph["v"]["u"], graph["u"]["t"]) == (2, 1, 2)
    flow = dict(starting)
    assert augment(flow, graph, ("s", "v", "u", "t")) == 1
    assert list(flow.values()) == [3, 3, 0, 3, 3]
    assert feasible(small, flow) and balance_of(flow)["s"] == 6
    report("AA-E02", f"bottleneck=1; new flow={list(flow.values())}; value=6")

    cut = {"s", "v"}
    outgoing = sum(f for (u, v), f in starting.items() if u in cut and v not in cut)
    incoming = sum(f for (u, v), f in starting.items() if u not in cut and v in cut)
    assert (outgoing, incoming, outgoing - incoming, cut_capacity(small, cut)) == (6, 1, 5, 9)
    report("AA-E03", f"out={outgoing}, back={incoming}, net={outgoing-incoming}, cut=9")

    four = {("s", "p"): 4, ("s", "q"): 3, ("p", "q"): 2, ("p", "t"): 1, ("q", "t"): 4}
    proposed = dict(zip(four, (3, 2, 2, 1, 4)))
    costs = [capacity for _, capacity in enumerate_cuts(four)]
    assert costs == [7, 6, 8, 5] and certificate(four, proposed, {"s", "p", "q"}) == 5
    variation = dict(four)
    variation[("p", "q")] = 1
    updated, cut, _ = edmonds_karp(variation)
    assert [capacity for _, capacity in enumerate_cuts(variation)] == [7, 5, 8, 5]
    assert cut == {"s", "p"} and certificate(variation, updated, cut) == 5
    report("AA-E04", f"cut capacities={costs}; value=5; variation value=5, source side={{s,p}}")

    flow, reach, history = edmonds_karp(four)
    assert history == [(["s", "p", "t"], 1), (["s", "q", "t"], 3), (["s", "p", "q", "t"], 1)]
    assert list(flow.values()) == [2, 3, 1, 1, 4]
    assert reach == {"s", "p", "q"} and certificate(four, flow, reach) == 5
    report("AA-E05", f"augmentations={history}; final={list(flow.values())}; value=5")

    choices = {"A": ("1", "3"), "B": ("1", "2"), "C": ("2",), "D": ("3", "4")}
    match = {("s", person): 1 for person in choices}
    match.update({(person, time): 1 for person, times in choices.items() for time in times})
    match.update({(time, "t"): 1 for time in "1234"})
    flow, cut, _ = edmonds_karp(match)
    selected = {(person, time) for person, times in choices.items() for time in times if flow[(person, time)]}
    assert selected == {("A", "3"), ("B", "1"), ("C", "2"), ("D", "4")}
    assert certificate(match, flow, cut) == 4
    del match[("D", "4")]
    flow, cut, _ = edmonds_karp(match)
    assert certificate(match, flow, cut) == 3
    report("AA-E06", f"full assignment={sorted(selected)}; after removing D->4 value=3")

    priorities = list(permutations((2, 3, 4, 5)))
    compared = sum((2, 5) in compare_quicksort(priority) for priority in priorities)
    total = sum(len(compare_quicksort(priority)) for priority in priorities)
    assert Fraction(compared, len(priorities)) == Fraction(1, 2)
    assert Fraction(total, len(priorities)) == Fraction(29, 6)
    report("AA-E07", f"comparison probability={compared}/{len(priorities)}; E[count]={Fraction(total, len(priorities))}")

    a, b, claimed = ((1, 1), (0, 1)), ((0, 1), (1, 0)), ((1, 0), (1, 0))
    samples = list(product((0, 1), repeat=2))
    accepted = {r for r in samples if matrix_vector(a, matrix_vector(b, r)) == matrix_vector(claimed, r)}
    assert accepted == {(0, 0), (1, 0)}
    accepted_three = sum(all(r in accepted for r in draw) for draw in product(samples, repeat=3))
    assert Fraction(len(accepted), len(samples)) == Fraction(1, 2)
    assert Fraction(accepted_three, len(samples)**3) == Fraction(1, 8)
    report("AA-E08", f"single false accepts={sorted(accepted)}; probabilities=1/2 and 1/8")

    star = [("c", leaf) for leaf in "abde"]
    picked = []
    covered = set()
    for edge in star:
        if not covered.intersection(edge):
            picked.append(edge)
            covered.update(edge)
    vertices = sorted({vertex for edge in star for vertex in edge})
    optimum = next(size for size in range(len(vertices) + 1)
                   if any(all(set(edge).intersection(choice) for edge in star)
                          for choice in combinations(vertices, size)))
    assert len(picked) == 1 and len(covered) == 2 and optimum == 1
    assert all(covered.intersection(edge) for edge in star)
    report("AA-E09", "maximal matching length=1; its cover=2; optimum=1; ratio=2")

    candidates = {"A": set("abcd"), "B": set("abe"), "C": set("cdf")}
    universe = set("abcdef")
    remaining = set(universe)
    chosen = []
    while remaining:
        label = max(candidates, key=lambda item: len(remaining & candidates[item]))
        chosen.append(label)
        remaining -= candidates[label]
    opt = next(size for size in range(1, 4)
               if any(set().union(*(candidates[label] for label in combo)) == universe
                      for combo in combinations(candidates, size)))
    assert chosen == ["A", "B", "C"] and opt == 2
    report("AA-E10", f"greedy={chosen}; optimum={{B,C}}; ratio={Fraction(len(chosen), opt)}")

    data = [(days, rent_or_buy(days, 4), min(days, 5), Fraction(rent_or_buy(days, 4), min(days, 5)))
            for days in (2, 5, 8)]
    assert data == [(2, 2, 2, 1), (5, 9, 5, Fraction(9, 5)), (8, 9, 5, Fraction(9, 5))]
    report("AA-E11", f"days, online, offline, ratio={data}")

    worst_ratios = []
    for threshold in range(21):
        observed = max(Fraction(rent_or_buy(t, threshold), min(t, 5)) for t in range(1, 42))
        formula = Fraction(threshold + 5, min(threshold + 1, 5))
        assert observed == formula
        worst_ratios.append(formula)
    assert worst_ratios[:6] == [5, 3, Fraction(7, 3), 2, Fraction(9, 5), 2]
    assert min(worst_ratios) == Fraction(9, 5) and worst_ratios.index(min(worst_ratios)) == 4
    report("AA-E12", "optimal threshold d=4; strict worst-case ratio=9/5")


if __name__ == "__main__":
    main()
