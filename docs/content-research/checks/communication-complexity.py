"""Recompute communication lengths, covering bounds, and collision rates."""
from fractions import Fraction
from itertools import combinations, product


def subsets(items):
    return [s for n in range(1, len(items) + 1) for s in combinations(items, n)]


def pairs(a, b):
    return frozenset(product(a, b))


def minimum_cover(matrix):
    rows, columns = range(len(matrix)), range(len(matrix[0]))
    candidates = []
    for r, c in product(subsets(rows), subsets(columns)):
        rectangle = pairs(r, c)
        if len({matrix[i][j] for i, j in rectangle}) == 1:
            candidates.append(rectangle)
    target = pairs(rows, columns)
    for n in range(1, len(candidates) + 1):
        if any(frozenset().union(*family) == target for family in combinations(candidates, n)):
            return n
    raise AssertionError('Each individual cell is a monochromatic rectangle.')


def real_rank(matrix):
    rows = [list(map(Fraction, row)) for row in matrix]
    pivot = 0
    for column in range(len(rows[0])):
        idx = next((i for i in range(pivot, len(rows)) if rows[i][column]), None)
        if idx is None:
            continue
        rows[pivot], rows[idx] = rows[idx], rows[pivot]
        line = rows[pivot]
        for r in rows[pivot + 1:]:
            scale = r[column] / line[column]
            r[:] = [x-scale*y for x, y in zip(r, line)]
        pivot += 1
    return pivot


def dot(a, b):
    return (a & b).bit_count() % 2


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label} {actual}')


def main():
    labels = range(3)
    cover = minimum_cover([[int(a == b) for b in labels] for a in labels])
    check('主例 最小矩形覆盖和位数', (cover, (cover-1).bit_length(), max(len(f'{x % 3:02b}')+1 for x in range(6))),
          (6, 3, 3))
    counts = {x.bit_count() for x in range(1 << 7)}
    assert any(a+b >= 10 for a, b in product(counts, repeat=2))
    check('CC-E01 单向、叶输出位数', ((len(counts)-1).bit_length(), (len(counts)-1).bit_length()+1), (3, 4))
    strings = [f'{n:02b}' for n in range(4)]
    transcript = sorted((a, b) for a, b in product(strings, repeat=2) if a[0]+b[0] == '10')
    check('CC-E02 转录 10 与输出', (transcript, 1 ^ 0),
          ([('10', '00'), ('10', '01'), ('11', '00'), ('11', '01')], 1))
    observed = {(0, 0), (0, 2), (1, 2)}
    check('CC-E03 矩形缺项', pairs({i for i, _ in observed}, {j for _, j in observed})-observed, {(1, 0)})
    diagonal = {pair for pair in product(range(8), repeat=2) if pair[0] == pair[1]}
    leaves = len(diagonal)+1
    check('CC-E04 叶数下界、位数上下界', (leaves, (leaves-1).bit_length(), 3+1), (9, 4, 4))
    f = [(s, s ^ 7) for s in range(8)]
    assert all(not (a & b) for a, b in f)
    assert all((a & d) or (c & b) for (a, b), (c, d) in combinations(f, 2))
    check('CC-E05 欺骗集及位数下界', (len(f), (len(f)-1).bit_length()), (8, 3))
    rank = real_rank([[1, 1, 0], [1, 1, 0], [0, 1, 1]])
    check('CC-E06 实秩、加一叶的位数下界', (rank, rank.bit_length()), (2, 2))
    r1, r2 = pairs([1], [0, 1]), pairs([0, 1], [1])
    keep = pairs([0], [1])
    assert r1 | r2 == r1 | keep
    assert not (r1 & keep)
    check('CC-E07 重叠数及 1 覆盖数', (len(r1 & r2), len(r1 | keep)), (1, 3))
    x, y = int('1010', 2), int('1100', 2)
    single = sum(dot(x, r) == dot(y, r) for r in range(16))
    double = sum(all(dot(x, r) == dot(y, r) for r in pair) for pair in product(range(16), repeat=2))
    check('CC-E08 内积差、单次及双次碰撞', (f'{x ^ y:04b}', single, double), ('0110', 8, 64))
    reused = sum(all(dot(x, r) == dot(y, r) for r in (v, v)) for v in range(16))
    check('CC-E09 重用碰撞及独立种子导致误拒', (reused, (dot(1, 1), dot(1, 2))), (8, (1, 0)))
    n = 5
    summaries = {tuple((x >> i) & 1 for i in range(n)) for x in range(1 << n)}
    check('CC-E10 区别行数、单向位数、交互上界', (len(summaries), (len(summaries)-1).bit_length(), (n-1).bit_length()+1),
          (32, 5, 4))
    query_vectors = [tuple(int(i == j) for j in range(n)) for i in range(n)]
    possible_outputs = {tuple(sum(a*b for a, b in zip(row, query)) for query in query_vectors) for row in summaries}
    check('CC-E11 状态签名数、位数下界', (len(possible_outputs), (len(possible_outputs)-1).bit_length()), (32, 5))
    error = [int(a == b) for a, b in product(range(4), repeat=2)]
    check('CC-E12 平均、最坏与全不等分布错误', (Fraction(sum(error), len(error)), max(error), min(error)),
          (Fraction(1, 4), 1, 0))


if __name__ == '__main__':
    main()
