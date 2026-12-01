"""Independently check the Combinatorial Optimization lesson's finite instances."""
from collections import Counter, deque
from fractions import Fraction as F
from itertools import combinations, product


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(label, actual, flush=True)


def subsets(items, maximum=None):
    if maximum is None:
        maximum = len(items)
    for n in range(maximum + 1):
        yield from combinations(items, n)


def capacity_matrix(arcs):
    cap = [[0]*4 for _ in range(4)]
    for u, v, amount in arcs:
        cap[u][v] += amount
    return cap


def push(residual, path):
    pairs = tuple(zip(path, path[1:]))
    amount = min(residual[u][v] for u, v in pairs)
    assert amount > 0
    for u, v in pairs:
        residual[u][v] -= amount
        residual[v][u] += amount
    return amount


def search(residual):
    parent = {0: None}
    queue = deque([0])
    while queue:
        u = queue.popleft()
        if u == 3:
            path = []
            while u is not None:
                path.append(u)
                u = parent[u]
            return tuple(reversed(path)), None
        for v, remainder in enumerate(residual[u]):
            if remainder > 0 and v not in parent:
                parent[v] = u
                queue.append(v)
    return (), set(parent)


def cut(arcs, side):
    return sum(x for u, v, x in arcs if u in side and v not in side)


def min_cut(arcs):
    return min(cut(arcs, {0, *inner}) for inner in subsets((1, 2)))


def max_flow(arcs):
    residual = capacity_matrix(arcs)
    value = 0
    while True:
        path, side = search(residual)
        if not path:
            return value, side
        value += push(residual, path)


def independent(edges):
    return len({u for u, _ in edges}) == len(edges) == len({v for _, v in edges})


def coverage(sets, selection):
    return len(set().union(*(sets[k] for k in selection)))


def main():
    arcs = [(0,1,3), (0,2,2), (1,2,2), (1,3,2), (2,3,3)]
    residual = capacity_matrix(arcs)
    chosen_paths = [(0,1,2,3),(0,1,3),(0,2,3)]
    amounts = [push(residual, path) for path in chosen_paths]
    exposed = tuple(residual[u][v] for u,v in ((0,2),(2,1),(1,3)))
    final_path, _ = search(residual)
    amounts.append(push(residual, final_path))
    path, side = search(residual)
    assert not path
    flow = tuple(c-residual[u][v] for u,v,c in arcs)
    check("Example (augmentations, final path, per-arc flow, value, source side, cut)",
          (amounts, final_path, flow, sum(amounts), side, cut(arcs,side)),
          ([2,1,1,1], (0,2,1,3), (3,2,1,2,3), 5, {0}, 5))

    triangle = [(0,1),(1,2),(2,0)]
    def degrees(selection):
        return tuple(sum(i in edge for edge in selection) for i in range(3))
    integer = max(len(s) for s in subsets(triangle) if max(degrees(s)) <= 1)
    fractions = [F(1,2)] * 3
    fractional_degrees = [sum(f for e,f in zip(triangle,fractions) if i in e) for i in range(3)]
    check("CO-E01", (integer,fractional_degrees,sum(fractions)), (1,[1,1,1],F(3,2)))

    a_in, b_in, a_out, b_out = 2,1,1,2
    east = a_in-a_out
    check("CO-E02", ((a_in-a_out, b_in-b_out), east, (a_in-a_out-east,b_in+east-b_out), a_in+b_in),
          ((1,-1), 1, (0,0), 3))
    check("CO-E03", (exposed,min(exposed),flow[1:4]), ((1,2,1),1,(2,1,2)))
    sides = [{0,*s} for s in subsets((1,2))]
    cut_sizes = [cut(arcs,s) for s in sides]
    check("CO-E04", (cut_sizes,[s for s,c in zip(sides,cut_sizes) if c == min(cut_sizes)]),
          ([5,6,6,5],[{0},{0,1,2}]))
    costs = [(x,4-x,3*x+5*(4-x)) for x in range(3) if 0 <= 4-x <= 3]
    check("CO-E05", (min(costs,key=lambda row:row[-1]),costs), ((2,2,16),[(1,3,18),(2,2,16)]))

    bipartite_edges = [(1,1),(1,2),(2,1),(2,3),(3,3)]
    initial = {(1,1),(2,3)}
    chosen = ((3,3),(2,3),(2,1),(1,1),(1,2))
    augmented = initial.symmetric_difference(chosen)
    opt = max(len(s) for s in subsets(bipartite_edges) if independent(s))
    check("CO-E06", (augmented,independent(augmented),opt), ({(3,3),(2,1),(1,2)},True,3))
    values = ((3,7),(6,2))
    row, col = (3,2),(0,0)
    slacks = [values[i][j]-row[i]-col[j] for i,j in product(range(2),repeat=2)]
    check("CO-E07", (values[0][0]+values[1][1],values[0][1]+values[1][0],sum(row)+sum(col),slacks),
          (5,13,5,[0,4,4,0]))

    weights = dict(zip("abcde",(6,9,2,7,4)))
    family = [set(s) for s in subsets(tuple(weights))
              if len(set(s) & set("ab")) <= 1 and len(set(s) & set("cde")) <= 2]
    greedy = set()
    for x in sorted(weights, key=weights.get, reverse=True):
        if greedy | {x} in family:
            greedy.add(x)
    finite_exchange = all(any(x | {e} in family for e in y-x)
                          for x,y in product(family,repeat=2) if len(x)<len(y))
    check("CO-E08", (greedy,max(sum(weights[x] for x in s) for s in family), finite_exchange),
          (set("bde"),20,True))

    path_edges = ((0,1),(1,2),(2,3))
    def disjoint(edges):
        endpoints = [v for edge in edges for v in edge]
        return len(endpoints) == len(set(endpoints))
    weights = dict(zip(path_edges,(4,7,4)))
    opt = max(sum(weights[e] for e in s) for s in subsets(path_edges) if disjoint(s))
    check("CO-E09", (weights[(1,2)],opt,[disjoint(((1,2),e)) for e in ((0,1),(2,3))]),(7,8,[False,False]))

    collection = dict(A={0,1}, B={1,2}, C={0,3})
    marginal = [coverage(collection,s+"C")-coverage(collection,s) for s in ("","A","AB")]
    check("CO-E10", marginal,[2,1,1])
    collection = dict(P={1,2,3,4}, Q={1,2,5}, R={3,4,6})
    prefix = ""
    for _ in range(2):
        prefix += min((x for x in collection if x not in prefix),
                      key=lambda x:(-coverage(collection,prefix+x),x))
    optimal = max((coverage(collection,s),s) for s in subsets(tuple(collection),2))
    measured = coverage(collection,prefix)
    check("CO-E11", (prefix,measured,optimal,F(measured,optimal[0]),1-(1-F(1,2))**2),
          ("PQ",5,(6,("Q","R")),F(5,6),F(3,4)))

    candidates = [(0,1),(0,2),(1,2),(2,1),(1,3),(2,3)]
    counts = Counter()
    for capacities in product((0,1),repeat=6):
        network = [(u,v,c) for (u,v),c in zip(candidates,capacities)]
        flow, side = max_flow(network)
        assert flow == cut(network,side) == min_cut(network)
        counts[flow] += 1
    check("CO-E12 (configuration count and value range)", (sum(counts.values()), sorted(counts)), (64,[0,1,2]))
    print("CO-E12 histogram", sorted(counts.items()), flush=True)


if __name__ == "__main__":
    main()
