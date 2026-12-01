"""Check GPU Computing lesson arithmetic and CPU models without timing a device."""

from collections import Counter
from fractions import Fraction
from itertools import product
from statistics import median


def show(label, value):
    print(f"{label}: {value}")


def ceil_div(x, y):
    return (x + y - 1) // y


def reference_matmul(a, b):
    return [[sum(a_i * b_i for a_i, b_i in zip(row, column)) for column in zip(*b)] for row in a]


def tiled_matmul(a, b, rows, cols, depth):
    """Single assignment to each valid output, with literal padding in the CPU model."""
    m, n, k_size = len(a), len(b[0]), len(b)
    output = [[None for _ in range(n)] for _ in range(m)]
    access = Counter()
    write_count = Counter()
    contributions = {}
    for i0 in range(0, m, rows):
        for j0 in range(0, n, cols):
            local = [[0 for _ in range(cols)] for _ in range(rows)]
            for k0 in range(0, k_size, depth):
                tile_a = [[0 for _ in range(depth)] for _ in range(rows)]
                tile_b = [[0 for _ in range(cols)] for _ in range(depth)]
                for i, d in product(range(rows), range(depth)):
                    if i0 + i < m and k0 + d < k_size:
                        tile_a[i][d] = a[i0 + i][k0 + d]
                        access["a"] += 1
                for d, j in product(range(depth), range(cols)):
                    if j0 + j < n and k0 + d < k_size:
                        tile_b[d][j] = b[k0 + d][j0 + j]
                        access["b"] += 1

                # Each input tile is now completely populated for the model's read phase.
                stage = reference_matmul(tile_a, tile_b)
                contributions[i0, j0, k0] = stage
                for i, j in product(range(rows), range(cols)):
                    local[i][j] += stage[i][j]
                    access["padded_fma"] += depth
                    if i0 + i < m and j0 + j < n:
                        access["valid_fma"] += min(depth, k_size - k0)

            for i, j in product(range(rows), range(cols)):
                if i0 + i < m and j0 + j < n:
                    output[i0 + i][j0 + j] = local[i][j]
                    write_count[i0 + i, j0 + j] += 1
                    access["writes"] += 1
    assert write_count == {(i, j): 1 for i, j in product(range(m), range(n))}
    return output, access, contributions


def model_counts(m, n, k_size, rows, cols, item_bytes=4):
    reads_a = m * k_size * ceil_div(n, cols)
    reads_b = k_size * n * ceil_div(m, rows)
    written = m * n
    flops = 2 * m * n * k_size
    tiled_bytes = (reads_a + reads_b + written) * item_bytes
    direct_bytes = (flops + written) * item_bytes
    return (reads_a, reads_b, written, flops, tiled_bytes, direct_bytes,
            Fraction(flops, tiled_bytes), Fraction(flops, direct_bytes))


def test_matrix(rows, cols, offset):
    return [[(row * 3 + column * 7 + offset) % 9 - 4 for column in range(cols)] for row in range(rows)]


a = [[1, 2, 0, 1], [0, -1, 3, 2], [2, 0, 1, -1]]
b = [[1, 0, 2, 0, 1], [0, 1, 1, -1, 2], [2, 0, 1, 1, 0], [1, 2, 0, 1, -1]]
expected = [[2, 4, 4, -1, 4], [8, 3, 2, 6, -4], [3, -2, 5, 0, 3]]
observed, counts, phases = tiled_matmul(a, b, 2, 3, 2)
assert observed == expected == reference_matmul(a, b)
assert [phases[2, 3, k][0][1] for k in (0, 2)] == [2, 1]
assert [counts[key] for key in ("a", "b", "writes", "valid_fma")] == [24, 40, 15, 60]
sample = model_counts(3, 5, 4, 2, 3)
assert sample == (24, 40, 15, 120, 316, 540, Fraction(30, 79), Fraction(2, 9))
show("worked matrix, useful counts, bytes and intensity", (observed, sample))

checks = 0
for m, n, k_size, dims in product(range(1, 5), range(1, 5), range(1, 5), [(1, 1, 1), (2, 3, 2), (3, 2, 5)]):
    a = test_matrix(m, k_size, 0)
    b = test_matrix(k_size, n, 4)
    result, counts, _ = tiled_matmul(a, b, *dims)
    assert result == reference_matmul(a, b)
    assert tuple(counts[key] for key in ("a", "b", "writes")) == model_counts(m, n, k_size, *dims[:2])[:3]
    checks += 1
show("general-load checks against instrumented tile executions", checks)

a, b = [3, -1, 0, 9, 2, 5, -4], [2, 3, 1, -2, -2, 0, 6]
block_width = 4
output = [0] * len(a)
writes, invalid = Counter(), []
for block, lane in product(range(ceil_div(len(a), block_width)), range(block_width)):
    i = block * block_width + lane
    if i < len(output):
        output[i] = a[i] + b[i]
        writes[i] += 1
    else:
        invalid.append(i)
assert output == [5, 2, 1, 7, 0, 5, 2] and invalid == [7]
assert writes == dict.fromkeys(range(7), 1)
show("GC-E01 output and skipped indices", (output, invalid))

def offset(i, j, stride):
    return i * stride[0] + j * stride[1]


a_shape, a_stride = (3, 5), (7, 1)
b_shape, b_stride = a_shape[::-1], a_stride[::-1]
row = [offset(1, j, a_stride) for j in range(a_shape[1])]
assert b_shape == (5, 3) and b_stride == (1, 7)
assert offset(1, 4, a_stride) == offset(4, 1, b_stride) == 11
assert row == list(range(7, 12))
show("GC-E02 stride and selected offsets", (row, b_shape, b_stride, offset(4, 1, b_stride)))

model = model_counts(5, 4, 3, 3, 2)
assert model == (30, 24, 20, 120, 296, 560, Fraction(15, 37), Fraction(3, 14))
_, counts, _ = tiled_matmul(test_matrix(5, 3, 0), test_matrix(3, 4, 1), 3, 2, 2)
assert tuple(counts[x] for x in ("a", "b", "writes")) == model[:3]
show("GC-E03 read counts, writes, flops, bytes and intensity", model)

a, b = [[2, 0, 1], [-1, 3, 2]], [[1, 4], [2, -1], [0, 5]]
result, counts, phases = tiled_matmul(a, b, 2, 2, 2)
assert result == [[2, 13], [5, 3]] == reference_matmul(a, b)
assert phases == {(0, 0, 0): [[2, 8], [5, -7]], (0, 0, 2): [[0, 5], [0, 10]]}
assert (counts["a"], counts["b"]) == (6, 6)
show("GC-E04 stage contributions and result", (phases, result))

shared = {"a": 2, "b": 3}
correct = shared["a"] * shared["b"]
shared["a"] = 5
wrong = shared["a"] * shared["b"]
assert (correct, wrong) == (6, 15)
show("GC-E05 correct and mixed-stage products", (correct, wrong))

levels = [[3, -2, 8, 1, 4, 0, 0, 0]]
while len(levels[-1]) > 1:
    layer = iter(levels[-1])
    levels.append([a + b for a, b in zip(layer, layer)])
assert levels[1:] == [[1, 9, 4, 0], [10, 4], [14]]
negatives = [-6, -8, -1]
assert max(negatives) == -1 and max(negatives + [0]) == 0
show("GC-E06 reduction rounds, max without and with zero padding", (levels[1:], -1, 0))

powers = [2, 4, 2]
stabilized = [Fraction(x, max(powers)) for x in powers]
denominator = sum(stabilized)
valid, invalid = ([x / (denominator + padding) for x in stabilized] for padding in (0, 1))
assert stabilized == [Fraction(1, 2), 1, Fraction(1, 2)] and denominator == 2
assert valid == [Fraction(1, 4), Fraction(1, 2), Fraction(1, 4)] and sum(valid) == 1
assert invalid == [Fraction(1, 6), Fraction(1, 3), Fraction(1, 6)]
show("GC-E07 stabilized weights, correct and bad normalized weights", (stabilized, valid, invalid))

a, b, c = list(range(10)), list(range(2, 12)), list(range(-2, 8))
tmp = [x * y for x, y in zip(a, b)]
assert [x + y for x, y in zip(tmp, c)] == [x * y + z for x, y, z in zip(a, b, c)]
two = 4 * (len(a) + len(b) + len(tmp) + len(tmp) + len(c) + len(c))
fused = 4 * (len(a) + len(b) + len(c) + len(c))
assert (two, fused, two - fused, Fraction(two - fused, two)) == (240, 160, 80, Fraction(1, 3))
show("GC-E08 split bytes, fused bytes, saved bytes and fraction", (two, fused, two - fused, Fraction(two - fused, two)))

ref = [Fraction(x) for x in ("1000", "0", "-2")]
candidate = [Fraction(x) for x in ("1000.09", "0.00011", "-2.00021")]
errors = [abs(x - y) for x, y in zip(ref, candidate)]
bounds = [Fraction(1, 10000) * (1 + abs(x)) for x in ref]
passed = [err <= bound for err, bound in zip(errors, bounds)]
assert errors == [Fraction("0.09"), Fraction("0.00011"), Fraction("0.00021")]
assert bounds == [Fraction("0.1001"), Fraction("0.0001"), Fraction("0.0003")]
assert passed == [True, False, True] and not all(passed)
show("GC-E09 exact errors, thresholds and verdicts", (errors, bounds, passed))

peak = 16 * 10 ** 12
bandwidth = 400 * 10 ** 9
ridge = Fraction(peak, bandwidth)
limits = [Fraction(min(peak, bandwidth * intensity), 10 ** 12) for intensity in (12, 60)]
assert ridge == 40 and limits == [Fraction("4.8"), 16]
show("GC-E10 ridge and two TFLOP/s ceilings", (ridge, limits))

new = median([Fraction(x) for x in ("2.0", "2.4", "2.1", "1.9", "2.6")])
base = median([Fraction(x) for x in ("3.2", "3.1", "3.3", "3.0", "3.4")])
assert (new, base, base / new) == (Fraction("2.1"), Fraction("3.2"), Fraction(32, 21))
show("GC-E11 synthetic medians in microseconds and speed ratio", (new, base, base / new))

a, b = test_matrix(1, 3, 0), test_matrix(3, 7, 1)
actual, counts, phases = tiled_matmul(a, b, 2, 4, 2)
assert actual == reference_matmul(a, b)
assert (counts["valid_fma"], counts["padded_fma"], counts["a"], counts["b"], counts["writes"]) == (21, 64, 6, 21, 7)
assert len(phases) == 4
show("GC-E12 synthetic edge block: useful FMAs, padded FMAs, loads and stores", counts)
