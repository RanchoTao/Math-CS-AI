from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import ceil, comb


def edges(vertices):
    return set(combinations(vertices, 2))


def largest_clique(n, eligible):
    for size in range(n, 0, -1):
        if any(edges(nodes) <= eligible for nodes in combinations(range(n), size)):
            return size
    return 0


@cache
def upper_bound(s, t):
    if min(s, t) == 2:
        return max(s, t)
    return upper_bound(s - 1, t) + upper_bound(s, t - 1)


def check(label, result, expected):
    assert result == expected, (label, result, expected)
    print(label, result)


def main():
    all_edges = edges(range(8))
    circle = {(a, b) for a, b in all_edges if (b - a) % 8 in (1, 7)}
    red = circle | {(a, b) for a, b in all_edges if b - a == 4}
    forced_red_degree = set(range(9)) & {d for d in range(9) if d < 4 and 8 - d < 6}
    assert forced_red_degree == {3} and (9 * next(iter(forced_red_degree))) % 2 == 1
    pentagon = {(a,b) for a,b in edges(range(5)) if (b-a) % 5 in (1,4)}
    assert largest_clique(5, pentagon) == largest_clique(5, edges(range(5))-pentagon) == 2
    check('RA example K8 red and blue clique maxima', (largest_clique(8, red), largest_clique(8, all_edges - red)), (2, 3))
    star = {(0, v) for v in range(1, 5)}
    check('RA-E01', (largest_clique(5, star), largest_clique(5, edges(range(5)) - star)), (2, 4))
    bipartite = {(a,b) for a in range(4) for b in range(4,8)}
    check('RA-E02', (largest_clique(8, bipartite), largest_clique(8, all_edges - bipartite)), (2, 4))
    check('RA-E03 minimum larger neighbourhood', min(max(r, 17 - r) for r in range(18)), 9)
    check('RA-E04', (upper_bound(4,5),upper_bound(5,4),upper_bound(5,5)), (35,35,70))
    four_sets = [x for x in combinations(range(8), 4) if not edges(x) & circle]
    assert all(edges(x) & red for x in four_sets)
    check('RA-E05 independent four-sets of the cycle', four_sets, [(0,2,4,6),(1,3,5,7)])
    k4 = sorted(edges(range(4)))
    triangles = [edges(x) for x in combinations(range(4), 3)]
    bad_colourings = 0
    for mask in product([0, 1], repeat=len(k4)):
        colour = dict(zip(k4, mask))
        bad_colourings += any(len({colour[e] for e in triangle}) == 1 for triangle in triangles)
    check('RA-E06', bad_colourings, 46)
    check('RA-E07', Fraction(comb(12,5), 2**(comb(5,2)-1)), Fraction(99,64))
    a, b = (Fraction(comb(12,k),2**comb(k,2)) for k in (4,5))
    check('RA-E08', (a,b,a+b), (Fraction(495,64),Fraction(99,128),Fraction(1089,128)))
    expectation = Fraction(comb(11,5),2**(comb(5,2)-1))
    check('RA-E09', (expectation, ceil(11-expectation)), (Fraction(231,256),11))
    partitions = [(r,g,16-r-g) for r in range(17) for g in range(17-r)]
    check('RA-E10 minimum largest class', min(map(max, partitions)), 6)
    triples = list(combinations([2,4,5,7],3))
    check('RA-E11 witnessing triples', triples, [(2,4,5),(2,4,7),(2,5,7),(4,5,7)])
    assert set(t[:2] for t in triples) == {(2,4),(2,5),(4,5)}
    count = len(edges(range(5)))
    subset = comb(count,4)
    check('RA-E12 search sizes', (subset,2**count-subset,2**(count-1)), (210,814,512))


if __name__ == '__main__':
    main()
