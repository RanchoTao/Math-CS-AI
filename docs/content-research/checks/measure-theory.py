from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


def integral(poly, lo=Q(0), hi=Q(1)):
    return sum(Q(c, k + 1) * (hi ** (k + 1) - lo ** (k + 1)) for k, c in enumerate(poly))


def report(name, got, expected):
    assert got == expected, (name, got, expected)
    print(f"{name}: {got}")


def main():
    bound = integral([0, 2])
    report("Example integral of the common bound", bound, 1)
    examples = []
    for n in (1, 2, 3, 7, 20):
        cut = Q(1, n)
        signed = (-1) ** n * n
        value = integral([0, 1, signed], hi=cut) + integral([0, 1], lo=cut)
        assert value == Q(1, 2) + Q((-1) ** n, 3 * n * n)
        for k in range(51):
            x = Q(k, 50)
            trial = x + (signed * x * x if 0 < x < cut else 0)
            assert abs(trial) <= 2 * x
        examples.append((n, value))
    report("Example exact integrals", examples,
           [(1, Q(1, 6)), (2, Q(7, 12)), (3, Q(25, 54)),
            (7, Q(145, 294)), (20, Q(601, 1200))])

    x = frozenset("abcde")
    e, f = frozenset("abc"), frozenset("bcd")
    atoms = (e & f, e - f, f - e, x - (e | f))
    generated = {frozenset().union(*subset) for k in range(5) for subset in combinations(atoms, k)}
    independent = {frozenset(), e, f}
    while True:
        bigger = independent | {x - b for b in independent} | {a | b for a, b in product(independent, repeat=2)}
        if bigger == independent:
            break
        independent = bigger
    assert generated == independent
    report("MI-E01 atoms, number of events, ac measurable",
           (sorted("".join(sorted(a)) for a in atoms), len(generated), frozenset("ac") in generated),
           (["a", "bc", "d", "e"], 16, False))

    final_k = 40
    even = sum(Q(1, 2**k) for k in range(2, final_k + 1, 2)) + Q(1, 4**21) / (1 - Q(1, 4))
    odd = sum(Q(1, 2**k) for k in range(1, final_k + 1, 2)) + Q(1, 2**41) / (1 - Q(1, 4))
    tail = sum(Q(1, 2**k) for k in range(5, final_k + 1)) + Q(1, 2**40)
    report("MI-E02 total, even, odd, tail", (even + odd, even, odd, tail),
           (1, Q(1, 3), Q(2, 3), Q(1, 16)))

    mesh = {Q(k, 2**i) for i in range(6) for k in range(2**i + 1)}
    region = ((Q(0), Q(1, 3)), (Q(2, 3), Q(1)))
    lengths = sum(end - start for start, end in region)
    removed = {point for point in mesh if any(start <= point <= end for start, end in region)}
    added = mesh - removed
    assert Q(1, 2) in added and Q(1, 4) in removed
    report("MI-E03 finite dyadic demonstration, both lengths, difference mass",
           (len(mesh), len(removed), len(added), lengths, lengths, sum(0 for _ in added)),
           (33, 22, 11, Q(2, 3), Q(2, 3), 0))

    pieces = [(Q(0), Q(1, 4), -1), (Q(1, 4), Q(3, 4), 2), (Q(3, 4), Q(1), 4)]
    high = sum(hi - lo for lo, hi, c in pieces if c > 1)
    positive = sum(integral([max(c, 0)], lo, hi) for lo, hi, c in pieces)
    negative = sum(integral([max(-c, 0)], lo, hi) for lo, hi, c in pieces)
    report("MI-E04 level-set mass, positive, negative, signed and absolute",
           (high, positive, negative, positive - negative, positive + negative),
           (Q(3, 4), 2, Q(1, 4), Q(7, 4), Q(9, 4)))

    grid = [Q(k, 60) for k in range(61)]
    upper = {}
    for point in grid:
        values = (1 - Q(1, n) for n in range(1, 61) if 0 < point <= Q(1, n))
        upper[point] = max(values, default=0)
    threshold_points = [point for point in grid if upper[point] > Q(1, 2)]
    assert threshold_points == [point for point in grid if 0 < point <= Q(1, 3)]
    report("MI-E05 supremum at 1/4 and threshold grid endpoint",
           (upper[Q(1, 4)], len(threshold_points), max(threshold_points)), (Q(3, 4), 20, Q(1, 3)))

    totals = []
    for n in (1, 2, 5, 10):
        breaks = sorted({Q(0), Q(1), *(Q(1, 2**k) for k in range(1, n + 1))})
        value = Q(0)
        for lo, hi in zip(breaks, breaks[1:]):
            mid = (lo + hi) / 2
            height = sum(Q(1, 3**k) for k in range(1, n + 1) if mid < Q(1, 2**k))
            value += (hi - lo) * height
        assert value == (1 - Q(1, 6**n)) / 5
        totals.append((n, value))
    print(f"MI-E06 partition sums: {totals}")
    report("MI-E06 limit", Q(1, 6) / (1 - Q(1, 6)), Q(1, 5))

    masses = [integral([2 * n], Q(1, n), Q(2, n)) for n in range(2, 31)]
    report("MI-E07 individual spike integrals, number checked", (set(masses), len(masses)), ({2}, 29))
    assert not any(Q(1, 121) < p <= Q(2, 121) for p in grid)
    print("MI-E07 at n=121 the fixed 61-point grid sees no point in the support")

    alternating = []
    for n in (1, 2, 3, 5, 16):
        poly = [(-1) ** (n + k) * comb(n, k) for k in range(n + 1)]
        area = integral(poly)
        assert area == Q((-1) ** n, n + 1)
        alternating.append(area)
    report("MI-E08 signed integrals at 1,2,3,5,16",
           alternating, [Q(-1, 2), Q(1, 3), Q(-1, 4), Q(-1, 6), Q(1, 17)])

    intervals = [(Q(3*n - 1), Q(3*n + 1)) for n in range(1, 13)]
    assert all(hi <= next_lo for (_, hi), (next_lo, _) in zip(intervals, intervals[1:]))
    individual = [integral([1 - (lo + hi) / 2, 1], lo, (lo + hi) / 2) + integral([1 + (lo + hi) / 2, -1], (lo + hi)/2, hi) for lo, hi in intervals]
    report("MI-E09 individual mass and lower bound over 12 intervals",
           (set(individual), sum(individual)), ({1}, 12))

    for n in (1, 2, 5, 11):
        hi = Q(1, n)
        via_midpoint = (hi / 2) * hi
        low = integral([0, 1], hi=hi)
        high = integral([0, n*n], hi=hi)
        assert low == via_midpoint == Q(1, 2 * n * n)
        assert high == via_midpoint * n * n == Q(1, 2)
        print(f"MI-E10 n={n}: L1 distances {low}, {high}")

    def a(m, n):
        return int(m == n) - int(m == n + 2)

    # Each row and column has at most two nonzero terms. Use the exact support.
    row_sums = [sum(a(m, n) for n in {m, m - 2} if n >= 1) for m in range(1, 13)]
    column_sums = [sum(a(m, n) for m in (n, n + 2)) for n in range(1, 13)]
    assert row_sums[:2] == [1, 1] and not any(row_sums[2:] + column_sums)
    for n in (2, 3, 10, 30):
        square = sum(a(j, k) for j in range(1, n + 1) for k in range(1, n + 1))
        rectangle = sum(a(j, k) for j in range(1, n + 3) for k in range(1, n + 1))
        assert (square, rectangle) == (2, 0)
        print(f"MI-E11 N={n}: square {square}, expanded {rectangle}, absolute-sum lower bound {n}")

    left = integral([0, 2, 0, -2])
    right = integral([0, 0, 0, 2])
    report("MI-E12 triangular integral in both orders", (left, right), (Q(1, 2), Q(1, 2)))
    n = 80
    approx = sum(
        Q((2*i+1)*(2*j+1), n**4) for i in range(n) for j in range(i+1, n)
    )
    assert abs(approx - left) < Q(1, n)
    print(f"MI-E12 midpoint approximation: {float(approx):.9f}")

    peak_grid = [Q(2*k+1, 40) for k in range(20)]
    for n in (2, 5, 9, 20):
        lo, hi = Q(1, 5*n), Q(2, 5*n)
        exact = integral([3*n], lo, hi)
        assert exact == Q(3, 5)
        approximation = Q(sum(lo < x < hi for x in peak_grid) * (3*n), 20)
        if n == 20:
            assert approximation == 0
        print(f"Project peak n={n}: exact {exact}, grid {approximation}")


if __name__ == "__main__":
    main()
