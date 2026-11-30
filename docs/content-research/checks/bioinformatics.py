
"""Reproduce the synthetic comparisons in the Bioinformatics lesson."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import log2, sqrt


def check(label, result, expected):
    assert result == expected, (label, result, expected)
    print(label, result, flush=True)


def alignment(x, y, local=False):
    m, n = len(x), len(y)
    scores = [[0] * (n + 1) for _ in range(m + 1)]
    if not local:
        for i in range(1, m + 1):
            scores[i][0] = -2 * i
        for j in range(1, n + 1):
            scores[0][j] = -2 * j

    def candidates(i, j):
        if i and j:
            yield (i - 1, j - 1, x[i - 1], y[j - 1], 2 if x[i - 1] == y[j - 1] else -1)
        if i:
            yield (i - 1, j, x[i - 1], "-", -2)
        if j:
            yield (i, j - 1, "-", y[j - 1], -2)

    for i, j in product(range(1, m + 1), range(1, n + 1)):
        best = max(scores[a][b] + weight for a, b, _, _, weight in candidates(i, j))
        scores[i][j] = max(0, best) if local else best
    end = max(product(range(m + 1), range(n + 1)), key=lambda ij: scores[ij[0]][ij[1]]) if local else (m, n)

    @lru_cache(maxsize=None)
    def traceback(i, j):
        if (i == j == 0) or (local and scores[i][j] == 0):
            return (("", ""),)
        return tuple((left + u, right + v) for a, b, u, v, weight in candidates(i, j)
                     if scores[a][b] + weight == scores[i][j]
                     for left, right in traceback(a, b))

    paths = traceback(*end)
    return scores[end[0]][end[1]], scores, paths


def score_pairs(a, b):
    assert len(a) == len(b)
    assert all(u != "-" or v != "-" for u, v in zip(a, b))
    return sum(-2 if "-" in (u, v) else 2 if u == v else -1 for u, v in zip(a, b))


def cpm(count, size):
    return F(10**6 * count, size)


def rank(rows):
    rows = [list(map(F, row)) for row in rows]
    active = 0
    for j in range(len(rows[0])):
        pivot = next((k for k in range(active, len(rows)) if rows[k][j]), None)
        if pivot is None:
            continue
        rows[active], rows[pivot] = rows[pivot], rows[active]
        for k in range(active + 1, len(rows)):
            factor = rows[k][j] / rows[active][j]
            rows[k] = [u - factor * v for u, v in zip(rows[k], rows[active])]
        active += 1
    return active


def predict(rows, coeffs):
    return tuple(sum(x * c for x, c in zip(row, coeffs)) for row in rows)


def distances_sq(left, right):
    assert len(left) == len(right) > 0
    return [sum((u - v)**2 for u, v in zip(a, b)) for a, b in zip(left, right)]


def exercises():
    score, grid, paths = alignment("XZY", "XY")
    check("Example", (score, grid, paths, score_pairs(*paths[0])),
          (2, [[0, -2, -4], [-2, 2, 0], [-4, 0, 1], [-6, -2, 2]],
           (("XZY", "X-Y"),), 2))
    print("BIO-E01: symbol columns, feature by sample, matched point pairs")
    check("BIO-E02", alignment("XZ", "XY"),
          (1, [[0, -2, -4], [-2, 2, 0], [-4, 0, 1]], (("XZ", "XY"),)))
    score, _, paths = alignment("X", "XX")
    check("BIO-E03", (score, set(paths), alignment("", "XX")[0], [score_pairs(*a) for a in paths]),
          (0, {("X-", "XX"), ("-X", "XX")}, -4, [0, 0]))
    g, _, gp = alignment("XZY", "WZYV")
    local, _, lp = alignment("XZY", "WZYV", local=True)
    check("BIO-E04", (g, gp, local, lp), (1, (("XZY-", "WZYV"),), 4, (("ZY", "ZY"),)))
    g, _, _ = alignment("XXXX", "YYYY")
    local, grid, lp = alignment("XXXX", "YYYY", local=True)
    check("BIO-E05", (g, local, any(map(any, grid)), lp), (-4, 0, False, (("", ""),)))
    depth_cpm = [cpm(c, n) for c, n in ((3000, 10**6), (9000, 3 * 10**6))]
    check("BIO-E06", (depth_cpm, depth_cpm[1] / depth_cpm[0], F(9000, 3000)),
          ([3000, 3000], 1, 3))

    values = tuple(cpm(c, n * 10**6) for c, n in ((120, 1), (220, 2), (220, 1), (480, 2)))
    mean_a, mean_b = sum(values[:2]) / 2, sum(values[2:]) / 2
    gain = mean_b / mean_a
    check("BIO-E07", (values, mean_a, mean_b, gain, log2(gain)),
          ((120, 110, 220, 240), 115, 230, 2, 1))
    a, b = ((20, 80), (20, 180))
    left, right = cpm(a[0], sum(a)), cpm(b[0], sum(b))
    check("BIO-E08", (sum(a), sum(b), left, right, right / left, left / right),
          (100, 200, 200_000, 100_000, F(1, 2), 2))

    confounded = [(1, i, i) for i in (0, 0, 1, 1)]
    outcomes = (10, 12, 20, 22)
    means = (F(sum(outcomes[:2]), 2), F(sum(outcomes[2:]), 2))
    check("BIO-E09", (means, means[1] - means[0], rank(confounded),
                      predict(confounded, (11, 10, 0)), predict(confounded, (11, 0, 10))),
          ((11, 21), 10, 2, (11, 11, 21, 21), (11, 11, 21, 21)))
    crossed = [(1, condition, batch) for batch, condition in product((0, 1), repeat=2)]
    observations = (11, 14, 21, 24)
    fit = (observations[0], observations[1] - observations[0], observations[2] - observations[0])
    check("BIO-E10", (rank(crossed), fit, predict(crossed, fit)), (3, (11, 3, 10), observations))

    p = [(i, 0, 0) for i in range(3)]
    sq = distances_sq(p, [(i, i, 0) for i in range(3)])
    avg = F(sum(sq), len(sq))
    check("BIO-E11 (squared displacement, mean square)", (sq, avg), ([0, 1, 4], F(5, 3)))
    print("BIO-E11 RMSD", sqrt(avg), flush=True)

    ref = [(i, 0, 0) for i in range(6)]
    small = distances_sq(ref[:1], [(0, 0, 0)])
    large = distances_sq(ref[:5], [(i, 1, 0) for i in range(5)])
    metrics = [(sqrt(F(sum(s), len(s))), F(len(s), len(ref))) for s in (small, large)]
    check("BIO-E12", metrics, [(0, F(1, 6)), (1, F(5, 6))])


if __name__ == "__main__":
    exercises()
