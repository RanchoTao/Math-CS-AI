"""Recompute the tensor, pipeline, and expert examples with the standard library."""
from fractions import Fraction as F
from math import prod


def check(label, value, expected):
    assert value == expected, (label, value, expected)
    print(f'{label}  {value}')


def matmul_vector(x, matrix):
    return tuple(sum(a * b for a, b in zip(x, col)) for col in zip(*matrix))


def vadd(*xs):
    return tuple(sum(col) for col in zip(*xs))


a = ((1, -1, 2, 0), (0, 1, 1, 2))
b = ((1, 0), (0, 1), (1, 1), (-1, 2))
x = (2, 1)
z_pieces = [matmul_vector(x, [row[i:i + 2] for row in a]) for i in range(0, 4, 2)]
y_pieces = [tuple(max(0, z) for z in piece) for piece in z_pieces]
out_pieces = [matmul_vector(y, b[2 * i:2 * i + 2]) for i, y in enumerate(y_pieces)]
dense = matmul_vector(tuple(max(0, z) for z in matmul_vector(x, a)), b)
check('MP-example', (z_pieces, y_pieces, out_pieces, vadd(*out_pieces), dense),
      ([(2, -1), (5, 2)], [(2, 0), (5, 2)], [(2, 0), (3, 9)], (5, 9), (5, 9)))
n, d, h, tp = 3, 4, 6, 3
check('MP-E01', ((d, h // tp), (n, h // tp), (n, h // tp * tp)), ((4, 2), (3, 2), (3, 6)))
x2, w2, bias = (2, -1), ((1, 3), (4, 2)), (1, -1)
pieces = [matmul_vector((xi,), (row,)) for xi, row in zip(x2, w2)]
check('MP-E02', (pieces, vadd(*pieces), vadd(*pieces, bias), vadd(matmul_vector(x2, w2), bias)),
      ([(2, 6), (-4, -2)], (-2, 4), (-1, 3), (-1, 3)))
partials = (-2, 3)
check('MP-E03', (sum(max(0, v) for v in partials), max(0, sum(partials))), (3, 1))
dy = matmul_vector((1, -2), tuple(zip(*b)))
dbefore = tuple(g if z > 0 else 0 for g, z in zip(dy, matmul_vector(x, a)))
dx_pieces = [matmul_vector(dbefore[i:i + 2], tuple(zip(*(row[i:i + 2] for row in a)))) for i in range(0, 4, 2)]
check('MP-E04', (dy, dbefore, dx_pieces, vadd(*dx_pieces)),
      ((1, -2, -1, -5), (1, 0, -1, -5), [(1, 0), (-2, -11)], (-1, -11)))
p, m, fwd, bwd = 4, 8, 2, 3
ideal, bubble = m * (fwd + bwd), (p - 1) * (fwd + bwd)
check('MP-E05', (ideal, bubble, ideal + bubble, F(bubble, ideal), F(bubble, ideal + bubble)),
      (40, 15, 55, F(3, 8), F(3, 11)))
durations, m = [1, 3, 2], 4
finish = [[0] * (m + 1) for _ in range(len(durations) + 1)]
for j, duration in enumerate(durations, 1):
    for k in range(1, m + 1):
        finish[j][k] = max(finish[j - 1][k], finish[j][k - 1]) + duration
check('MP-E06', [row[1:] for row in finish[1:]], [[1, 2, 3, 4], [4, 7, 10, 13], [6, 9, 12, 15]])
full, recompute, budget = 6 * 12, 6 * 3 + 12, 32
check('MP-E07', (full, recompute, full <= budget, recompute <= budget), (72, 30, False, True))
requests, capacity = (5, 2, 1, 0), 3
served = tuple(min(n, capacity) for n in requests)
overflow = sum(requests) - sum(served)
check('MP-E08', (served, overflow, F(overflow, sum(requests))), ((3, 2, 1, 0), 2, F(1, 4)))
routes = [(0, 1, 1, 1), (0, 0, 0, 1)]
remote = [sum(r != origin for r in row) for origin, row in enumerate(routes)]
dispatch = sum(remote) * 256 * 2
check('MP-E09', (remote, dispatch, dispatch, 2 * dispatch), ([3, 3], 3072, 3072, 6144))
d, p, t, global_batch, microbatch = 2, 4, 4, 192, 3
check('MP-E10', (d * p * t, F(global_batch, d * microbatch)), (32, 32))
nbytes = prod((2, 512, 1024)) * 2
startup_ms = F(4, 100)
payload_ms = F(nbytes * 1000, 8 * 2 ** 30)
check('MP-E11', (F(nbytes, 2 ** 20), round(float(payload_ms), 4), round(float(startup_ms + payload_ms), 4),
                    startup_ms + payload_ms > F(20, 100)), (2, 0.2441, 0.2841, True))
speedup, devices = F(3300, 1200), 4
baseline_peak, per_card_peak = 16, 7
check('MP-E12', (speedup, speedup / devices, baseline_peak - per_card_peak, devices * per_card_peak,
                    devices * per_card_peak - baseline_peak), (F(11, 4), F(11, 16), 9, 28, 12))
