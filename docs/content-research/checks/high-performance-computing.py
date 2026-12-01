"""Independently check the HPC worked example and exercises with Python 3."""
from fractions import Fraction as F
from itertools import product
from math import ceil, log2


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def outgoing_faces(n, rows, cols, rank=(0, 0)):
    y, x = rank
    messages = []
    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        neighbor = ((y+dy) % rows, (x+dx) % cols)
        if neighbor != rank:
            messages.append(n // cols if dy else n // rows)
    return messages


def message_time(messages, alpha, beta):
    return sum(alpha + beta * words for words in messages)


def tiled_matmul(a, b, tile):
    n = len(a)
    result = [[0] * n for _ in range(n)]
    for ii, jj, kk in product(range(0, n, tile), repeat=3):
        for i in range(ii, min(ii + tile, n)):
            for j in range(jj, min(jj + tile, n)):
                for k in range(kk, min(kk + tile, n)):
                    result[i][j] += a[i][k] * b[k][j]
    return result


def tile_traffic(n, tile):
    bytes_moved = 0
    ops = 0
    for ii, jj in product(range(0, n, tile), repeat=2):
        width_i = min(tile, n - ii)
        width_j = min(tile, n - jj)
        bytes_moved += 8 * width_i * width_j
        for kk in range(0, n, tile):
            width_k = min(tile, n - kk)
            bytes_moved += 8 * width_k * (width_i + width_j)
            ops += 2 * width_i * width_j * width_k
    return bytes_moved, ops, F(ops, bytes_moved)


def main():
    slab = outgoing_faces(1024, 16, 1)
    tiled = outgoing_faces(1024, 4, 4)
    b = F(1, 1000)
    show("example message lengths", (slab, tiled), ([1024, 1024], [256, 256, 256, 256]))
    threshold = b * (sum(slab)-sum(tiled)) / (len(tiled)-len(slab))
    show("example times at 5 us, 0.3 us, and crossover",
         ([tuple(message_time(s, a, b) for s in (slab, tiled))
           for a in (F(5), F(3, 10))], threshold),
         ([(F("12.048"), F("21.024")), (F("2.648"), F("2.224"))], F("0.512")))
    assert message_time(slab, threshold, b) == message_time(tiled, threshold, b)

    data = []
    for count, elapsed in ((4, 48), (8, 30)):
        speedup = F(160, elapsed)
        data.append((speedup, speedup / count, elapsed - F(160, count)))
    show("HP-E01 speedup, efficiency, overhead", data,
         [(F(10, 3), F(5, 6), 8), (F(16, 3), F(2, 3), 10)])

    one_throughput = F(1000, 5)
    many_throughput = F(8000) / F("7.5")
    show("HP-E02 weak efficiency, throughput ratio",
         (F(5) / F("7.5"), many_throughput / one_throughput), (F(2, 3), F(16, 3)))

    serial, parallel = F(1, 10), F(9, 10)
    elapsed = serial + parallel / 8
    assert all(1 / (serial + parallel / p) < 1 / serial for p in range(1, 1000))
    show("HP-E03 eight-unit time, speedup, limit",
         (elapsed, 1 / elapsed, 1 / serial), (F(17, 80), F(80, 17), 10))

    chunks = [4096] * 64
    small = message_time(chunks, F(3), F("0.0002"))
    merged = message_time([sum(chunks)], F(3), F("0.0002"))
    show("HP-E04 bytes, times and savings",
         (sum(chunks), small, merged, small - merged),
         (262144, F("244.4288"), F("55.4288"), 189))

    weights = [8, 7, 6, 5, 4, 4, 2, 2, 1, 1]
    contiguous = [sum(weights[:4]), sum(weights[4:7]), sum(weights[7:])]
    greedy = [0] * 3
    for weight in weights:
        rank = min(range(3), key=greedy.__getitem__)
        greedy[rank] += weight
    show("HP-E05 contiguous, greedy, lower bound",
         (contiguous, greedy, ceil(F(sum(weights), 3))), ([26, 10, 4], [14, 13, 13], 14))

    data = []
    for shape in ((9, 1), (3, 3)):
        messages = outgoing_faces(144, *shape)
        data.append((len(messages), sum(messages), message_time(messages, F(".08"), F(".002"))))
    show("HP-E06 messages, words, us", data, [(2, 288, F(".736")), (4, 192, F(".704"))])
    show("HP-E06 tiled savings", data[0][2] - data[1][2], F(".032"))

    ranks = list(range(8))
    rounds, messages = 0, 0
    while len(ranks) > 1:
        messages += len(ranks) // 2
        ranks = ranks[::2]
        rounds += 1
    hop = message_time([8], F(2), F(".001"))
    assert rounds == ceil(log2(8))
    show("HP-E07 hops, messages, tree and serial time",
         (rounds, messages, rounds * hop, messages * hop), (3, 7, F("6.024"), F("14.056")))

    inside, edge = 0, 0
    for r, c in product(range(8), repeat=2):
        if all(0 <= y < 8 and 0 <= x < 8 for y, x in
               ((r-1, c), (r+1, c), (r, c-1), (r, c+1))):
            inside += 1
        else:
            edge += 1
    serial = 24 + F(inside + edge, 2)
    overlap = max(24, F(inside, 2)) + F(edge, 2)
    show("HP-E08 interior, edge, serial, overlap",
         (inside, edge, serial, overlap), (36, 28, 56, 38))

    show("HP-E09 tiled traffic, FLOP, intensity",
         [tile_traffic(64, tile) for tile in (8, 16)],
         [(557056, 524288, F(16, 17)), (294912, 524288, F(16, 9))])

    a = [[1, 2, 0], [0, 1, 3], [2, 0, 1]]
    b = [[2, 0, 1], [1, 2, 0], [0, 1, 2]]
    expected = [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]
    show("HP-E10 scalar reference", expected, [[4, 4, 1], [1, 5, 6], [4, 1, 4]])
    show("HP-E10 blocked product, including tails", tiled_matmul(a, b, 2), expected)

    approx = [F("1.1"), F("1.9")]
    ax = [sum(x*y for x, y in zip(row, approx)) for row in ((2, 1), (1, 3))]
    residual = [rhs - result for rhs, result in zip((4, 7), ax)]
    forward = [estimate - truth for truth, estimate in zip((1, 2), approx)]
    show("HP-E11 Ax, residuals and relative errors",
         (ax, residual, max(map(abs, residual)) / 7, max(map(abs, forward)) / 2),
         ([F("4.1"), F("6.8")], [F("-.1"), F(".2")], F(1, 35), F(1, 20)))

    traces = [(96, 0, 8), (26, 12, 8), (20, 24, 8)]
    totals = list(map(sum, traces))
    speedups = [F(totals[0], value) for value in totals[1:]]
    choice = min(zip(totals, (1, 4, 8)))[1]
    changes = [b - a for a, b in zip(traces[1], traces[2])]
    show("HP-E12 totals, speedups, best rank count, stage differences",
         (totals, speedups, choice, changes), ([104, 46, 52], [F(52, 23), 2], 4, [-6, 12, 0]))


if __name__ == "__main__":
    main()
