"""Recompute distributed-training examples with standard-library CPU arithmetic."""
from fractions import Fraction as F
from itertools import chain


def record(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def average(values):
    return F(sum(values), len(values))


def row_times_matrix(x, rows):
    return tuple(sum(a * b for a, b in zip(x, column)) for column in zip(*rows))


def schedule_buckets(readies, cost, backward_done, overlap):
    finish = F(0)
    intervals = []
    for ready in readies:
        start = max(finish, ready if overlap else backward_done)
        finish = start + cost
        intervals.append((start, finish))
    return intervals, max(finish, backward_done) - backward_done


def flow_phase(stages, batches):
    """Schedule unit tasks with stage and batch predecessors."""
    finish = {}
    for stage in range(stages):
        for batch in range(batches):
            deps = (finish.get((stage - 1, batch), 0), finish.get((stage, batch - 1), 0))
            finish[stage, batch] = max(deps) + 1
    return max(finish.values()), len(finish)


examples = [[-1, 3], [2, 4, 6]]
sizes, sums = [len(group) for group in examples], [sum(group) for group in examples]
local = [average(group) for group in examples]
weight = [F(len(examples) * n, sum(sizes)) for n in sizes]
global_gradient = average(list(chain.from_iterable(examples)))
naive_gradient = average(local)
weighted_process_average = average([c * g for c, g in zip(weight, local)])
record("example sample counts, sums, local means, scale factors", (sizes, sums, local, weight), ([2, 3], [2, 12], [1, 4], [F(4, 5), F(6, 5)]))
record("example true, naive, adjusted gradient and steps", (global_gradient, naive_gradient, weighted_process_average, 2 - F(1, 10) * global_gradient, 2 - F(1, 10) * naive_gradient), (F(14, 5), F(5, 2), F(14, 5), F(43, 25), F(7, 4)))

groups = [[1, 3], [2, 6], [-2, 4]]
local = [average(group) for group in groups]
record("DT-E01 means and flattened average", (local, average(local), average(list(chain.from_iterable(groups)))), ([2, 4, 1], F(7, 3), F(7, 3)))
counts, means = [4, 4, 1], [2, 4, 8]
gradient_sums = [n * g for n, g in zip(counts, means)]
record("DT-E02 microbatch sums, sample and naive averages", (gradient_sums, F(sum(gradient_sums), sum(counts)), average(means)), ([8, 16, 8], F(32, 9), F(14, 3)))
per_rank_batches = [[range(5) for _ in range(3)] for _ in range(8)]
sizes = [sum(map(len, microbatches)) for microbatches in per_rank_batches]
record("DT-E03 local effective batch, global batch, model updates", (set(sizes), sum(sizes), int(all(sizes))), ({15}, 120, 1))

rank_vectors = [(1, 0, 3), (2, 4, 0), (0, -1, 2)]
reduce_scatter = tuple(sum(vector[rank] for vector in rank_vectors) for rank in range(len(rank_vectors)))
all_gather = [tuple(reduce_scatter) for _ in rank_vectors]
all_reduce = tuple(map(sum, zip(*rank_vectors)))
record("DT-E04 reduce-scatter, all-gather, all-reduce", (reduce_scatter, all_gather, all_reduce), ((3, 3, 5), [(3, 3, 5)] * 3, (3, 3, 5)))

ranks, buffer_size, rate, startup = 4, 24, 6, F(1, 20)
chunk = F(buffer_size, ranks)
rounds = 2 * (ranks - 1)
record("DT-E05 chunk, rounds, per-rank sent and received, latency", (chunk, rounds, chunk * rounds, chunk * rounds, rounds * (startup + chunk / rate)), (6, 6, 36, 36, F(63, 10)))
ready_times = (5, 9)
record("DT-E06 overlap communication and wait", schedule_buckets(ready_times, 3, 10, True), ([(5, 8), (9, 12)], 2))
record("DT-E06 sequential communication and wait", schedule_buckets(ready_times, 3, 10, False), ([(10, 13), (13, 16)], 6))

x, weight_matrix = (1, 2), [(2, 1, -1, 3), (0, 4, 2, 1)]
columns = [row_times_matrix(x, [row[i:i + 2] for row in weight_matrix]) for i in (0, 2)]
columns_joined = tuple(chain.from_iterable(columns))
record("DT-E07 column pieces and reconstructed output", (columns, columns_joined, row_times_matrix(x, weight_matrix)), ([(2, 9), (3, 5)], (2, 9, 3, 5), (2, 9, 3, 5)))
x, weight_matrix = (1, 2, 3, 4), [(1, 0), (2, 1), (-1, 3), (4, -2)]
rows = [row_times_matrix(x[i:i + 2], weight_matrix[i:i + 2]) for i in (0, 2)]
row_outputs = tuple(map(sum, zip(*rows)))
record("DT-E08 partial row products and reconstructed output", (rows, row_outputs, row_times_matrix(x, weight_matrix)), ([(5, 2), (13, 1)], (18, 3), (18, 3)))

stages = 3
for batches, expected in [(4, (12, F(1, 3))), (8, (20, F(1, 5)))]:
    time_f, events_f = flow_phase(stages, batches)
    time_b, events_b = flow_phase(stages, batches)
    slots = time_f + time_b
    capacity = slots * stages
    idle = capacity - events_f - events_b
    record(f"DT-E09 {batches} microbatches: slots, idle share", (slots, F(idle, capacity)), expected)

counts = 2**20
bytes_per_param = [2, 2, 12]
mib = 2**20
ranks = 4
per_rank = [sum(counts * F(b, ranks if i >= split_at else 1) / mib
                for i, b in enumerate(bytes_per_param))
            for split_at in (3, 2, 1, 0)]
record("DT-E10 per-rank model-state MiB", per_rank, [16, 7, F(11, 2), 4])

batch = 96
one_ms, four_ms = 240, 80
speedup = F(one_ms, four_ms)
record("DT-E11 throughputs, speedup, scaling efficiency", (F(batch * 1000, one_ms), F(batch * 1000, four_ms), speedup, speedup / 4), (400, 1200, 3, F(3, 4)))

samples = list(range(0, 12, 2))
w, eta = F(1), F(1, 4)
grads = [w - x for x in samples]
local = [average(grads[i:i + 2]) for i in range(0, len(grads), 2)]
plain, distributed = average(grads), average(local)
record("DT-E12 local means, gradients, and updated weights", (local, plain, distributed, w - eta * plain, w - eta * distributed), ([0, -4, -8], -4, -4, 2, 2))
