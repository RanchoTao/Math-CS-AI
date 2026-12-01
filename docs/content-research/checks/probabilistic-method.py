"""Evaluate all finite constructions from the probability method lesson."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, e, ceil


def assignments(n):
    return product((0, 1), repeat=n)


def average(values):
    values = list(values)
    return F(sum(values), len(values))


def cut(edges, color):
    return sum(color[u] != color[v] for u, v in edges)


def circle(n):
    return {tuple(sorted((i, (i+1) % n))) for i in range(n)}


def induced(edges, vertices):
    return {edge for edge in edges if set(edge) <= vertices}


def label(n, *items):
    print(f'PMT-E{n:02d}', *items)


def main():
    edges = circle(14)
    sample = {0, 1, 2, 4, 5, 7, 8, 10, 11, 12}
    violations = induced(edges, sample)
    survivor = sample-{min(edge) for edge in violations}
    vertex_counts, edge_counts = [], []
    for bits in assignments(14):
        s = {i for i, bit in enumerate(bits) if bit}
        vertex_counts.append(len(s))
        edge_counts.append(len(induced(edges, s)))
    means = average(vertex_counts), average(edge_counts)
    bound = ceil(means[0]-means[1])
    assert len(violations) == 6 and survivor == {2, 5, 8, 12} and not induced(edges, survivor)
    assert means == (7, F(7, 2)) and bound == 4
    print('Example', means, bound, sorted(violations), sorted(survivor))

    p_same = average(len(set(bits)) == 1 for bits in assignments(4))
    bad_mean = 5*p_same
    assert (p_same, bad_mean, 1-bad_mean) == (F(1, 8), F(5, 8), F(3, 8))
    label(1, p_same, bad_mean, 1-bad_mean)

    graph = circle(4) | {(0, 2)}
    cuts = [cut(graph, color) for color in assignments(4)]
    assert (average(cuts), ceil(average(cuts)), max(cuts), cut(graph, (0, 1, 0, 1))) == (F(5, 2), 3, 4, 4)
    label(2, average(cuts), ceil(average(cuts)), max(cuts))

    perms = list(permutations(range(4)))
    scores = [sum(2**i for i, v in enumerate(perm) if i == v) for perm in perms]
    both = average(perm[:2] == (0, 1) for perm in perms)
    one = average(perm[0] == 0 for perm in perms)
    assert (average(scores), both, one) == (F(15, 4), F(1, 12), F(1, 4)) and both != one**2
    label(3, average(scores), both, one**2)

    graph = {(0, 1), (1, 2), (2, 3), (3, 4), (0, 2), (2, 4)}
    color = ()
    means = [average(cut(graph, suffix) for suffix in assignments(5))]
    for vertex in range(5):
        options = [
            average(cut(graph, color+(bit,)+suffix) for suffix in assignments(4-vertex))
            for bit in (0, 1)
        ]
        assert average(options) == means[-1]
        best = max(range(2), key=options.__getitem__)
        color += (best,)
        means.append(options[best])
    assert color == (0, 1, 0, 1, 0) and means == [3, 3, F(7, 2), F(7, 2), 4, 4]
    assert cut(graph, color) == 4
    label(4, color, means, cut(graph, color))

    def f(p):
        return 20*p-24*p*p

    p = F(20, 48)
    bounds = [f(q) for q in (p, F(3, 4))]
    assert p == F(5, 12) and bounds == [F(25, 6), F(3, 2)]
    assert list(map(ceil, bounds)) == [5, 2]
    label(5, p, bounds, list(map(ceil, bounds)))

    counts = [sum(u*v for u, v in zip(a, a[1:])) for a in assignments(5)]
    freqs = Counter(counts)
    assert freqs == {0: 13, 1: 10, 2: 6, 3: 2, 4: 1}
    tail = average(x >= 2 for x in counts)
    assert average(counts) == 1 and tail == F(9, 32) <= average(counts)/2 == F(1, 2)
    label(6, sorted(freqs.items()), average(counts), tail)

    counts = [sum((s and x and y, s and z and w)) for s, x, y, z, w in assignments(5)]
    moments = average(counts), average(x*x for x in counts)
    lower = moments[0]**2/moments[1]
    prob = average(x > 0 for x in counts)
    assert (moments, lower, prob) == ((F(1, 4), F(5, 16)), F(1, 5), F(7, 32))
    label(7, moments, lower, prob)

    values = (0, 2)
    moments = average(values), average(x*x for x in values)
    lower = moments[0]**2/moments[1]
    assert moments == (1, 2) and lower == average(x > 0 for x in values) == F(1, 2)
    label(8, moments, lower)

    blocks = [{(i+j) % 100 for j in range(7)} for i in range(100)]
    degree = max(sum(bool(a & b) for b in blocks)-1 for a in blocks)
    prob = average(len(set(seq)) == 1 for seq in assignments(7))
    criterion, union = e*prob*(degree+1), len(blocks)*prob
    assert (degree, prob, union) == (12, F(1, 64), F(25, 16)) and round(criterion, 6) == 0.552151
    label(9, degree, prob, union, round(criterion, 6))

    events = [(x == 1, y == 1, x == y) for x, y in product(range(3), repeat=2)]
    marginals = [average(bits[i] for bits in events) for i in range(3)]
    pairs = [average(bits[i] and bits[j] for bits in events) for i, j in combinations(range(3), 2)]
    all_three = average(all(bits) for bits in events)
    assert marginals == [F(1, 3)]*3 and pairs == [F(1, 9)]*3
    assert all_three == F(1, 9) and all_three/pairs[0] == 1 and F(1, 3)**3 == F(1, 27)
    label(10, marginals, pairs, all_three)

    x, y = F(1, 3), F(1, 5)
    star_limits = x*(1-y)**3, y*(1-x)
    avoid = (1-x)*(1-y)**3
    symmetric = e*F(1, 6)*4
    assert star_limits == (F(64, 375), F(2, 15))
    assert star_limits[0] >= F(1, 6) and star_limits[1] >= F(1, 8)
    assert avoid == F(128, 375) and round(symmetric, 6) == 1.812188
    label(11, star_limits, avoid, round(symmetric, 6))

    n = 6
    valid = [seq for seq in assignments(n) if all(len({seq[(i+j) % n] for j in range(3)}) == 2 for i in range(n))]
    via_runs = sum(F(n*2*comb(k, n-k), k) for k in (4, 6))
    assert len(valid) == via_runs == 20 and F(len(valid), 2**n) == F(5, 16)
    label(12, len(valid), F(len(valid), 2**n), via_runs)


if __name__ == '__main__':
    main()
