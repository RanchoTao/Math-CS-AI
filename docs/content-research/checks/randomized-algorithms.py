from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial
from random import Random


def sorted_pairs(order):
    visited = []
    priority = {key: i for i, key in enumerate(order)}

    def quicksort(values):
        if len(values) < 2:
            return tuple(values)
        pivot = min(values, key=priority.__getitem__)
        lower, upper = [], []
        for value in values:
            if value == pivot:
                continue
            visited.append(tuple(sorted((pivot, value))))
            (lower if value < pivot else upper).append(value)
        return quicksort(lower) + (pivot,) + quicksort(upper)

    actual = quicksort(order)
    assert actual == tuple(sorted(order))
    assert len(visited) == len(set(visited))
    return visited


def schedule_distribution(n):
    return Counter(len(sorted_pairs(order)) for order in permutations(range(1, n + 1)))


def average_histogram(history):
    return Q(sum(cost * count for cost, count in history.items()), sum(history.values()))


def report(name, got, expected):
    assert got == expected, (name, got, expected)
    print(f"{name}: {got}")


def reservoir_one(values, draws):
    kept = values[0]
    for value, draw in zip(values[1:], draws):
        if draw == 1:
            kept = value
    return kept


def quickselect(keys, kth, pivots):
    visits = []
    draws = iter(pivots)
    active = keys
    while len(active) > 1:
        pivot = next(draws)
        assert pivot in active
        smaller = [x for x in active if x < pivot]
        larger = [x for x in active if x > pivot]
        cost = len(active) - 1
        visits.append((pivot, kth, len(smaller), cost))
        rank = len(smaller) + 1
        if kth == rank:
            return pivot, visits
        if kth < rank:
            active = smaller
        else:
            kth -= rank
            active = larger
    return active[0], visits


def tree_search_path(order, target):
    root, *remaining = order
    children = {key: [None, None] for key in order}
    for key in remaining:
        node = root
        while True:
            side = int(key > node)
            if children[node][side] is None:
                children[node][side] = key
                break
            node = children[node][side]
    path = [root]
    while path[-1] != target:
        node = path[-1]
        path.append(children[node][int(target > node)])
    return path


def main():
    reference = sorted_pairs((2, 5, 1, 4, 3))
    five = schedule_distribution(5)
    harmonic_5 = sum(Q(1, k) for k in range(1, 6))
    report("Example run cost, orders, harmonic, mean",
           (len(reference), sum(five.values()), harmonic_5, average_histogram(five)),
           (7, 120, Q(137, 60), Q(37, 5)))
    print(f"Example exact cost histogram: {dict(sorted(five.items()))}")

    pairs = Counter()
    tested = 0
    for order in permutations(range(1, 8)):
        pairs.update(sorted_pairs(order))
        tested += 1
    assert tested == factorial(7)
    assert all(Q(pairs[a, b], tested) == Q(2, b + 1 - a)
               for a, b in combinations(range(1, 8), 2))
    report("RA-E01 paired probabilities and sum",
           (Q(pairs[2, 6], tested), Q(pairs[3, 4], tested), Q(pairs[2, 6] + pairs[3, 4], tested)),
           (Q(2, 5), 1, Q(7, 5)))
    print(f"Derivation all 21 pair frequencies verified over {tested} permutations")

    four = schedule_distribution(4)
    report("RA-E02 expected, best, worst, explicit trace costs",
           (average_histogram(four), min(four), max(four),
            len(sorted_pairs((2, 1, 3, 4))), len(sorted_pairs((1, 2, 3, 4)))),
           (Q(29, 6), 4, 6, 4, 6))

    roots = [t for t in range(7) if (t*t - 1) % 7 == 0]
    all_fail = sum(all((t*t - 1) % 7 == 0 for t in trial) for trial in product(range(7), repeat=3))
    report("RA-E03 roots, one round and three rounds", (roots, Q(len(roots), 7), Q(all_fail, 7**3)),
           ([1, 6], Q(2, 7), Q(8, 343)))

    good = 3
    attempts = 6
    hit = Q(good, 12)
    report("RA-E04 geometric mean and deadline failure", (1 / hit, (1 - hit)**attempts),
           (4, Q(729, 4096)))

    cost = (0, 2, 2, 8)
    mean = Q(sum(cost), len(cost))
    tail = Q(sum(x >= 6 for x in cost), len(cost))
    report("RA-E05 mean, tail probability and Markov bound", (mean, tail, mean / 6), (3, Q(1, 4), Q(1, 2)))

    p = Q(1, 5)
    size = 25
    distribution = {k: comb(size, k) * p**k * (1-p)**(size-k) for k in range(size+1)}
    assert sum(distribution.values()) == 1
    expectation = sum(Q(k, size) * mass for k, mass in distribution.items())
    variance = sum((Q(k, size) - expectation)**2 * mass for k, mass in distribution.items())
    cheby = variance / p**2
    tail_positions = {k for k in distribution if abs(Q(k, size) - p) >= p}
    assert tail_positions == {0, *range(10, 26)}
    exact_tail = sum(distribution[k] for k in tail_positions)
    assert exact_tail <= cheby
    report("RA-E06 mean, variance and Chebyshev", (expectation, variance, cheby), (p, Q(4, 625), Q(4, 25)))
    print(f"RA-E06 independent-binomial actual tail: {float(exact_tail):.8f}")

    enough = next(k for k in range(20) if Q(80, 2**k) <= Q(1, 100))
    report("RA-E07 first sufficient k and adjacent union bounds",
           (enough, Q(80, 2**(enough - 1)), Q(80, 2**enough)), (13, Q(5, 256), Q(5, 512)))

    triplets = [(u, v, u ^ v) for u, v in product((0, 1), repeat=2)]
    for i, j in combinations(range(3), 2):
        assert set((t[i], t[j]) for t in triplets) == set(product((0, 1), repeat=2))
    totals = [sum(t) for t in triplets]
    mu = Q(sum(totals), len(totals))
    variance8 = sum((value - mu)**2 for value in totals) / len(totals)
    report("RA-E08 rows, triple all-zero, sum mean and variance",
           (triplets, Q(triplets.count((0,0,0)), 4), mu, variance8),
           ([(0,0,0),(0,1,1),(1,0,1),(1,1,0)], Q(1, 4), Q(3, 2), Q(3, 4)))

    ids = ("C2", "D7", "A1", "G9", "M4")
    order9 = product(*(range(1, i + 1) for i in range(2, 6)))
    distribution9 = Counter(reservoir_one(ids, draws) for draws in order9)
    report("RA-E09 fixed output and exact counts",
           (reservoir_one(ids, (1,3,1,4)), [distribution9[k] for k in ids]),
           ("G9", [24] * 5))

    result, stages = quickselect([7,1,8,4,6,2], 4, (4,7))
    report("RA-E10 target, pivot traces, and total comparisons", (result, stages, sum(trace[-1] for trace in stages)),
           (6, [(4,4,2,5),(7,1,1,2)], 7))

    six = schedule_distribution(6)
    report("RA-E11 count of orders, first-pivot cost, random minimum, maximum and mean",
           (sum(six.values()), len(sorted_pairs(tuple(range(1,7)))), min(six), max(six), average_histogram(six)),
           (720, 15, 8, 15, Q(103, 10)))
    print(f"RA-E11 exact histogram: {dict(sorted(six.items()))}")
    for seed in (7, 29):
        rng = Random(seed)
        sample = Counter(len(sorted_pairs(rng.sample(range(1,7), 6))) for _ in range(720))
        tail = Q(sum(n for k, n in sample.items() if k >= 13), sum(sample.values()))
        print(f"RA-E11 replay seed {seed}: mean {float(average_histogram(sample)):.6f}; cost >= 13: {tail}")
    print(f"RA-E11 exact probability of cost >= 13: {Q(sum(n for k,n in six.items() if k >= 13),720)}")

    ancestor = Counter()
    lengths = Counter()
    for order in permutations(range(1,6)):
        path = tree_search_path(order, 3)
        positions = {key: i for i, key in enumerate(order)}
        for key in (1,2,4,5):
            interval = range(min(key, 3), max(key, 3)+1)
            assert (key in path) == (min(interval, key=positions.__getitem__) == key)
        ancestor.update(path[:-1])
        lengths[len(path)] += 1
    report("RA-E12 ancestor probabilities, node count and edge count",
           ([Q(ancestor[k], 120) for k in (1,2,4,5)], average_histogram(lengths), average_histogram(lengths) - 1),
           ([Q(1,3),Q(1,2),Q(1,2),Q(1,3)], Q(8,3), Q(5,3)))
    print(f"RA-E12 path-length histogram: {dict(sorted(lengths.items()))}")


if __name__ == "__main__":
    main()
