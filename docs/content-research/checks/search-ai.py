"""Run the original search-ai graph and local-search examples."""
from collections import defaultdict, deque
from heapq import heappop, heappush
from itertools import count
from math import inf


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError(f"{label}: {actual!r} != {expected!r}")
    print(f"{label}: {actual!r}")


def graph(edges):
    adjacent = defaultdict(list)
    for start, end, cost in edges:
        adjacent[start].append((end, cost))
    return dict(adjacent)


def unweighted_order_search(adjacent, start, goal, depth_first=False):
    """Use FIFO or LIFO, recording discovery immediately."""
    queue = deque([((start,), 0)])
    seen = {start}
    trace = []
    scans = 0
    while queue:
        path, cost = queue.pop() if depth_first else queue.popleft()
        node = path[-1]
        trace.append(node)
        if node == goal:
            return path, cost, tuple(trace), scans
        edges = adjacent.get(node, ())
        scans += len(edges)
        for next_node, edge_cost in reversed(edges) if depth_first else edges:
            if next_node not in seen:
                seen.add(next_node)
                queue.append(((*path, next_node), cost + edge_cost))
    return None, None, tuple(trace), scans


def best_first(adjacent, start, goal, heuristic=None, *, greedy=False, reopen=True):
    """Keep the actual route in each entry so even a stale route is auditable."""
    heuristic = {} if heuristic is None else heuristic
    tie = count()

    def record(path, cost):
        h = heuristic.get(path[-1], 0)
        return (h if greedy else cost + h), next(tie), cost, path

    heap = [record((start,), 0)]
    best_cost = {start: 0}
    closed = set()
    trace = []
    rejected = []
    scans = 0
    while heap:
        priority, _, cost, path = heappop(heap)
        node = path[-1]
        if cost != best_cost[node]:
            rejected.append((node, cost))
            continue
        trace.append((node, cost, priority))
        if node == goal:
            return path, cost, tuple(trace), tuple(rejected), scans
        closed.add(node)
        for next_node, edge in adjacent.get(node, ()):
            scans += 1
            candidate = cost + edge
            if not reopen and next_node in closed:
                continue
            if candidate < best_cost.get(next_node, inf):
                best_cost[next_node] = candidate
                heappush(heap, record((*path, next_node), candidate))
    return None, None, tuple(trace), tuple(rejected), scans


def simple_path_costs(adjacent, start, goal):
    def paths(path, current_cost):
        if path[-1] == goal:
            yield current_cost
            return
        for next_node, cost in adjacent.get(path[-1], ()):
            if next_node not in path:
                yield from paths((*path, next_node), current_cost + cost)

    return sorted(paths((start,), 0))


def reweighted(edges, h):
    return tuple((u, v, cost + h[v] - h[u]) for u, v, cost in edges)


def consistency_violations(edges, h):
    return tuple((u, v) for u, v, cost in reweighted(edges, h) if cost < 0)


def check_lesson():
    edges = (
        ("S", "A", 2), ("S", "B", 1), ("S", "T", 9), ("A", "C", 2),
        ("A", "T", 5), ("B", "A", 3), ("B", "C", 6), ("C", "T", 2),
    )
    adjacent = graph(edges)
    h = dict(zip("SABCT", (5, 4, 6, 2, 0)))
    rewritten = reweighted(edges, h)
    check("lesson transformed weights", tuple(cost for _, _, cost in rewritten),
          (1, 2, 4, 0, 1, 1, 2, 0))
    costs = simple_path_costs(adjacent, "S", "T")
    check("lesson every simple path cost", costs, [6, 7, 8, 9, 9, 9])
    check("lesson transformed path costs",
          simple_path_costs(graph(rewritten), "S", "T"), [x - 5 for x in costs])
    check("lesson BFS path, cost, valid pops, edge scans",
          unweighted_order_search(adjacent, "S", "T"),
          (("S", "T"), 9, ("S", "A", "B", "T"), 7))
    check("lesson UCS path, cost, (node, g, key), stale, edge scans",
          best_first(adjacent, "S", "T"),
          (("S", "A", "C", "T"), 6,
           (("S", 0, 0), ("B", 1, 1), ("A", 2, 2), ("C", 4, 4), ("T", 6, 6)), (), 8))
    astar = best_first(adjacent, "S", "T", h)
    check("lesson A-star path, cost, (node, g, key), stale, edge scans", astar,
          (("S", "A", "C", "T"), 6,
           (("S", 0, 5), ("A", 2, 6), ("C", 4, 6), ("T", 6, 6)), (), 6))
    transformed = best_first(graph(rewritten), "S", "T")
    check("lesson transform uses the same pop order and shifted keys",
          tuple((node, priority) for node, _, priority in transformed[2]),
          tuple((node, priority - h["S"]) for node, _, priority in astar[2]))
    check("project greedy fourth run",
          best_first(adjacent, "S", "T", h, greedy=True),
          (("S", "T"), 9, (("S", 0, 5), ("T", 9, 0)), (), 3))


def check_search_protocol():
    # The charge transition is a different state even though the location is unchanged.
    moves = {"S": [("C", 1), ("T", 2)], "C": [("T", 2)], "T": []}
    expanded = []
    for location, battery in ((place, level) for place in moves for level in range(3)):
        expanded.extend(((location, battery), (end, battery - needed), 1)
                        for end, needed in moves[location] if battery >= needed)
        if location == "C" and battery < 2:
            expanded.append(((location, battery), ("C", 2), 1))

    expected_path = (("S", 1), ("C", 0), ("C", 2), ("T", 0))
    check("SA-E01 battery-state route and time",
          best_first(graph(expanded), ("S", 1), ("T", 0))[:2], (expected_path, 3))
    check("SA-E01 no other terminal charge is reachable",
          tuple(best_first(graph(expanded), ("S", 1), ("T", level))[0] for level in (1, 2)),
          (None, None))

    neighbors = dict(S=("A", "B"), A=("C",), B=("T", "C"),
                     C=("D", "S"), D=("T",), T=())
    edges = graph((u, v, 1) for u, children in neighbors.items() for v in children)
    check("SA-E02 BFS path, length and trace",
          unweighted_order_search(edges, "S", "T")[:3],
          (("S", "B", "T"), 2, ("S", "A", "B", "C", "T")))
    check("SA-E02 DFS path, length and trace",
          unweighted_order_search(edges, "S", "T", depth_first=True)[:3],
          (("S", "A", "C", "D", "T"), 4, ("S", "A", "C", "D", "T")))

    edges = graph((("S", "A", 6), ("S", "B", 2), ("S", "T", 12),
                   ("B", "A", 2), ("B", "T", 7), ("A", "T", 3)))
    check("SA-E03 weighted path, valid and stale pops",
          best_first(edges, "S", "T"),
          (("S", "B", "A", "T"), 7, (("S", 0, 0), ("B", 2, 2),
           ("A", 4, 4), ("T", 7, 7)), (("A", 6),), 6))

    edges = (("S", "A", 3), ("S", "B", 1), ("A", "T", 4), ("B", "T", 12))
    h = dict(zip("SABT", (3, 3, 2, 0)))
    check("SA-E04 heuristic consistency", consistency_violations(edges, h), ())
    check("SA-E04 greedy, UCS routes and costs",
          (best_first(graph(edges), "S", "T", h, greedy=True)[:2],
           best_first(graph(edges), "S", "T")[:2]),
          ((("S", "B", "T"), 13), (("S", "A", "T"), 7)))


def check_heuristics():
    edges = (("S", "A", 2), ("A", "T", 3), ("S", "B", 4), ("B", "T", 2))
    h = dict(zip("SABT", (4, 3, 1, 0)))
    transformed = reweighted(edges, h)
    check("SA-E05 transformed weights", tuple(cost for _, _, cost in transformed),
          (1, 0, 1, 1))
    check("SA-E05 before and after path costs",
          (simple_path_costs(graph(edges), "S", "T"),
           simple_path_costs(graph(transformed), "S", "T")), ([5, 6], [1, 2]))

    edges = (("S", "A", 2), ("A", "T", 2), ("S", "T", 6))
    h = dict(zip("SAT", (4, 1, 0)))
    shortest = tuple(min(simple_path_costs(graph(edges), node, "T")) for node in h)
    check("SA-E06 true costs and admissibility",
          (shortest, all(estimate <= paid for estimate, paid in zip(h.values(), shortest))),
          ((4, 2, 0), True))
    check("SA-E06 inconsistent edges", consistency_violations(edges, h), (("S", "A"),))

    edges = (("S", "A", 3), ("S", "B", 1), ("B", "A", 1), ("A", "T", 3))
    h = dict(zip("SABT", (0, 0, 4, 0)))
    check("SA-E07 exact remaining costs",
          tuple(min(simple_path_costs(graph(edges), node, "T")) for node in h),
          (5, 3, 4, 0))
    check("SA-E07 inconsistent edges", consistency_violations(edges, h), (("B", "A"),))
    check("SA-E07 closed search route, cost and trace",
          best_first(graph(edges), "S", "T", h, reopen=False)[:3],
          (("S", "A", "T"), 6, (("S", 0, 0), ("A", 3, 3), ("B", 1, 5), ("T", 6, 6))))
    check("SA-E07 reopening route, cost and trace",
          best_first(graph(edges), "S", "T", h)[:3],
          (("S", "B", "A", "T"), 5,
           (("S", 0, 0), ("A", 3, 3), ("B", 1, 5), ("A", 2, 2), ("T", 5, 5))))

    def manhattan(point, goal):
        return 2 * sum(abs(a - b) for a, b in zip(point, goal))

    squares = [(x, y) for x in range(3) for y in range(2) if (x, y) != (1, 0)]
    edges = [(a, b, 2) for a in squares for b in squares if manhattan(a, b) == 2]
    goal = (2, 0)
    h = {point: manhattan(point, goal) for point in squares}
    expected = ((0, 0), (0, 1), (1, 1), (2, 1), (2, 0))
    check("SA-E08 Manhattan start, consistency and route",
          (h[(0, 0)], consistency_violations(edges, h),
           best_first(graph(edges), (0, 0), goal, h)[:2]), (4, (), (expected, 8)))
    diagonal = ((0, 0), (1, 1), 2)
    check("SA-E08 diagonal conflicts with estimate",
          (manhattan(diagonal[0], diagonal[1]),
           best_first(graph([diagonal]), diagonal[0], diagonal[1])[1]), (4, 2))


def check_edge_cases_and_local_search():
    cyclic = graph((("S", "A", 1), ("A", "S", 1)))
    check("SA-E09 unreachable", best_first(cyclic, "S", "T")[:3],
          (None, None, (("S", 0, 0), ("A", 1, 1))))
    check("SA-E09 start is goal", best_first(cyclic, "T", "T")[:3],
          (("T",), 0, (("T", 0, 0),)))
    zero_cycle = graph((("S", "B", 0), ("B", "S", 0), ("B", "T", 2), ("S", "T", 5)))
    check("SA-E09 zero-cost cycle", best_first(zero_cycle, "S", "T")[:3],
          (("S", "B", "T"), 2, (("S", 0, 0), ("B", 0, 0), ("T", 2, 2))))

    def hill_climb(scores, start, sideways):
        trace = [start]
        pos = start
        while True:
            nearby = [i for i in (pos - 1, pos + 1) if 0 <= i < len(scores)]
            if not nearby:
                break
            best = max(nearby, key=lambda i: scores[i])
            if scores[best] < scores[pos]:
                break
            if scores[best] == scores[pos]:
                if sideways == 0:
                    break
                sideways -= 1
            pos = best
            trace.append(pos)
        return tuple(trace), scores[pos]

    values = (1, 4, 3, 3, 5, 8, 2)
    traces = tuple(hill_climb(values, start, 0) for start in (0, 2, 3))
    check("SA-E10 traces, best of runs and exact global value", (
        traces, max(value for _, value in traces), max(values)),
        ((((0, 1), 4), ((2, 1), 4), ((3, 4, 5), 8)), 8, 8))

    plateau = (0, 3, 3, 6, 4)
    check("SA-E11 strict and one sideways move",
          (hill_climb(plateau, 1, 0), hill_climb(plateau, 1, 1)),
          (((1,), 3), ((1, 2, 3), 6)))

    edges = (("S", "A", 1), ("S", "B", 1), ("A", "T", 2), ("B", "C", 1), ("C", "T", 6))
    h = dict(zip("SABCT", (3, 2, 4, 3, 0)))
    check("SA-E12 nonzero heuristic consistency", consistency_violations(edges, h), ())
    results = []
    for estimate in (None, h):
        path, cost, trace, _, scans = best_first(graph(edges), "S", "T", estimate)
        results.append((path, cost, tuple(node for node, _, _ in trace), len(trace), scans))
    check("SA-E12 ablation: path, cost, pop order, pop count and scans", results,
          [(("S", "A", "T"), 3, tuple("SABCT"), 5, 5),
           (("S", "A", "T"), 3, tuple("SAT"), 3, 3)])


if __name__ == "__main__":
    check_lesson()
    check_search_protocol()
    check_heuristics()
    check_edge_cases_and_local_search()
