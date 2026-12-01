
"""Independently verify approximation examples and all exercises."""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, exp, log


def check(label, result, expected):
    if result != expected:
        raise AssertionError(f"{label}: {result!r} != {expected!r}")
    print(label, result, flush=True)


def subsets(n):
    return (subset for size in range(n + 1) for subset in combinations(range(n), size))


def covered(edges, vertices):
    return all(a in vertices or b in vertices for a, b in edges)


def vertex_opt(edges, weights):
    return min(sum(weights[i] for i in s) for s in subsets(len(weights)) if covered(edges, s))


def dual_load(edges, edge_weights, n):
    return tuple(sum(y for edge, y in zip(edges, edge_weights) if i in edge) for i in range(n))


def cost(weights, vector):
    return sum(w * x for w, x in zip(weights, vector))


def half_grid_opt(edges, n):
    grid = product((0, F(1, 2), 1), repeat=n)
    feasible = (v for v in grid if all(v[a] + v[b] >= 1 for a, b in edges))
    return min(feasible, key=lambda v: (sum(v), sum(abs(x - F(1, 2)) for x in v), v))


def threshold(vector, t, strict=False):
    return tuple(i for i, x in enumerate(vector) if (x > t if strict else x >= t))


def greedy_sets(sets, weights):
    unseen = set.union(*(set(s) for s in sets))
    selection, prices = [], {}
    while unseen:
        i = min((i for i, s in enumerate(sets) if s & unseen),
                key=lambda i: (weights[i] / len(sets[i] & unseen), i))
        new = sets[i] & unseen
        unit_price = weights[i] / len(new)
        selection.append(i)
        prices.update({x: unit_price for x in new})
        unseen -= new
    return tuple(selection), prices


def example():
    edges = ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (5, 6))
    weights = (1, 1, 1, 1, 1, 2, 5)
    x, y = (F(1, 2),) * 5 + (1, 0), (F(1, 2),) * 5 + (2,)
    assert all(x[a] + x[b] >= 1 for a, b in edges)
    assert all(a <= b for a, b in zip(dual_load(edges, y, 7), weights))
    lp, opt = cost(weights, x), vertex_opt(edges, weights)
    selected = threshold(x, F(1, 2))
    assert covered(edges, selected)
    alg = sum(weights[i] for i in selected)
    check("Example", (lp, sum(y), opt, alg, F(opt, lp), F(alg, opt)),
          (F(9, 2), F(9, 2), 5, 7, F(10, 9), F(7, 5)))


def exercises():
    check("AA-E01", (F(36, 24), F(15, 20)), (F(3, 2), F(3, 4)))
    used, matching = set(), []
    for a, b in ((1, 2), (0, 1), (2, 3), (3, 4)):
        if a not in used and b not in used:
            matching.append((a, b))
            used.update((a, b))
    path = tuple((i, i + 1) for i in range(4))
    p_opt = vertex_opt(path, [1] * 5)
    check("AA-E02", (matching, sorted(used), covered(path, used), p_opt, F(len(used), p_opt)),
          ([(1, 2), (3, 4)], [1, 2, 3, 4], True, 2, 2))
    check("AA-E03", F(2 + 17, vertex_opt(((0, 1),), (2, 17))), F(19, 2))
    path3, weights = ((0, 1), (1, 2)), (2, 3, 4)
    check("AA-E04", (cost(weights, (0, 1, 0)), dual_load(path3, (1, 2), 3),
                     sum((1, 2)), vertex_opt(path3, weights)), (3, (1, 3, 2), 3, 3))
    k4 = tuple(combinations(range(4), 2))
    x = (F(1, 2),) * 4
    high, weak = (threshold(x, F(1, 2), strict=True), threshold(x, F(1, 2)))
    opt = vertex_opt(k4, (1,) * 4)
    check("AA-E05", (sum(x), sum((F(1, 3),) * len(k4)), dual_load(k4, (F(1, 3),) * len(k4), 4),
                     covered(k4, high), covered(k4, weak), opt, F(len(weak), opt), F(opt, sum(x))),
          (2, 2, (1, 1, 1, 1), False, True, 3, F(4, 3), F(3, 2)))

    sets = ({1, 2, 3}, {1, 2, 4, 5}, {3, 6}, {4, 5}, {6})
    weights = tuple(map(F, (3, 5, "5/2", "16/5", "19/10")))
    selection, prices = greedy_sets(sets, weights)
    universe = set(range(1, 7))
    opt_cost, opt_set = min((sum(weights[i] for i in s), s) for s in subsets(len(sets))
                            if set().union(*(sets[i] for i in s)) == universe)
    alg_cost = sum(weights[i] for i in selection)
    check("AA-E06", (selection, alg_cost, opt_set, opt_cost, alg_cost / opt_cost),
          ((0, 3, 4), F(81, 10), (1, 2), F(15, 2), F(27, 25)))
    loads = tuple(sum(prices[x] for x in s) for s in sets)
    peak = max(a / b for a, b in zip(loads, weights))
    h = sum(F(1, j) for j in range(1, max(map(len, sets)) + 1))
    check("AA-E07", (tuple(prices[i] for i in sorted(prices)), loads, peak, sum(prices.values()) / peak,
                     h, sum(prices.values()) / h),
          ((1, 1, 1, F(8, 5), F(8, 5), F(19, 10)),
           (3, F(26, 5), F(29, 10), F(16, 5), F(19, 10)), F(29, 25), F(405, 58), F(25, 12), F(486, 125)))

    sets = (set("ab"), set("ac"), set("abc"), set("c"))
    x, weights = (F(2, 3), F(1, 3), F(1, 3), F(1, 3)), (3, 2, 4, 1)
    f = max(sum(c in s for s in sets) for c in "abc")
    totals = tuple(sum(y for s, y in zip(sets, x) if c in s) for c in "abc")
    picked = threshold(x, F(1, f))
    check("AA-E08", (f, totals, picked, sum(weights[i] for i in picked),
                     cost(weights, x), f * cost(weights, x)),
          (3, (F(4, 3), 1, 1), (0, 1, 2, 3), 10, F(13, 3), 13))

    sets, weights = (set("ab"), set("bc"), set("ac")), (2, 3, 5)
    miss_a = fail = total_cost = 0
    for bits in product((0, 1), repeat=6):
        idx = [i for i in range(3) if bits[i] or bits[3 + i]]
        observed = set().union(*(sets[i] for i in idx))
        miss_a += "a" not in observed
        fail += observed != set("abc")
        total_cost += sum(weights[i] for i in idx)
    check("AA-E09", (F(miss_a, 64), F(3 * miss_a, 64), F(fail, 64), F(total_cost, 64)),
          (F(1, 16), F(3, 16), F(5, 32), F(15, 2)))
    t = ceil(log(4 * 6))
    check("AA-E10", (t, 6 * exp(-t) < F(1, 4), 4 * t, F(1, 1) / (1 - (F(1, 4) * 2))),
          (4, True, 16, 2))

    weights, profits, capacity = (4, 5, 7, 3), (12, 14, 20, 7), 10
    epsilon = F(2, 5)
    scale = epsilon * max(profits) / len(profits)
    q = tuple(p // scale for p in profits)
    states = {0: (0, ())}
    for i, (weight, value) in enumerate(zip(weights, q)):
        nxt = dict(states)
        for old, (used_weight, items) in states.items():
            total = old + value
            option = (used_weight + weight, items + (i,))
            if option[0] <= capacity and (total not in nxt or option < nxt[total]):
                nxt[total] = option
        states = nxt
    q_best = max(states)
    _, choice = states[q_best]
    scaled = sum(profits[i] for i in choice)
    true, true_choice = max((sum(profits[i] for i in s), s) for s in subsets(len(weights))
                            if sum(weights[i] for i in s) <= capacity)
    check("AA-E11", (scale, q, q_best, choice, scaled, true_choice, true, F(scaled, true)),
          (2, (6, 7, 10, 3), 13, (0, 1), 26, (2, 3), 27, F(26, 27)))
    assert scaled >= (1 - epsilon) * true

    ratios, total = [], 0
    for active in subsets(len(k4)):
        edges = tuple(k4[i] for i in active)
        frac = half_grid_opt(edges, 4)
        picked = threshold(frac, F(1, 2))
        opt = vertex_opt(edges, (1,) * 4)
        assert covered(edges, picked) and len(picked) <= 2 * sum(frac) <= 2 * opt
        if opt:
            ratios.append(F(len(picked), opt))
        total += 1
    check("AA-E12", (total, len(ratios), max(ratios)), (64, 63, 2))


if __name__ == "__main__":
    example()
    exercises()
