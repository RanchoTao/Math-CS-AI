"""Check the heterogeneous-computing example and exercises with Python 3."""
from fractions import Fraction as F
from itertools import permutations
from math import fsum, prod


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def flow_shop(chunks, times):
    free = [F(0)] * len(times)
    completions = []
    for _ in range(chunks):
        ready = F(0)
        for j, duration in enumerate(times):
            ready = max(free[j], ready) + duration
            free[j] = ready
        completions.append(tuple(free))
    return completions


def copy_schedule(order, compute_ms, transfer_ms):
    copied_in = {}
    computed = {}
    copied_out = {}
    copy_free = compute_free = 0
    for kind, index in order:
        if kind == "in":
            copy_free += transfer_ms
            copied_in[index] = copy_free
            compute_free = max(compute_free, copy_free) + compute_ms
            computed[index] = compute_free
        elif index in computed:
            copy_free = max(copy_free, computed[index]) + transfer_ms
            copied_out[index] = copy_free
        else:
            return None
    return copy_free, tuple(copied_in.values()), tuple(computed.values()), tuple(copied_out.values())


def dependency_output(tasks):
    data = {"B": [3, 5, 1]}
    for task in tasks:
        if task == "H":
            data["A"] = [1, 4, -2]
        elif task == "K" and {"A", "B"} <= data.keys():
            data["C"] = [2 * a + b for a, b in zip(data["A"], data["B"])]
        elif task == "R" and "C" in data:
            data["host"] = data["C"].copy()
        else:
            return None
    return data.get("host")


def main():
    times = (F(4, 12), F(2, 3), F(2, 6))
    serial = 4 * sum(times)
    piped = flow_shop(4, times)[-1][-1]
    show("example serial, pipeline, speed ratio", (serial, piped, serial / piped),
         (F(16, 3), F(10, 3), F(8, 5)))

    def cpu(n):
        return F(6, 1000) * n

    def gpu(n):
        return 35 + F(3, 1000) * n + F(1, 1000) * n

    first = next(n for n in range(1, 30000) if gpu(n) < cpu(n))
    assert gpu(first - 1) == cpu(first - 1)
    show("HC-E01 break-even, strictly faster", (first - 1, first), (17500, 17501))

    array_bytes = prod((50_000_000, 32 // 8))
    requests = 3 * array_bytes
    show("HC-E02 request bytes, GB/s, H2D bytes",
         (requests, F(requests, 4 * 10**6), 2 * array_bytes),
         (600_000_000, 150, 400_000_000))

    groups = []
    for stride, offset in ((4, 0), (4, 4), (16, 0)):
        segments = {byte // 32 for j in range(8)
                    for byte in range(offset + stride*j, offset + stride*j + 4)}
        moved = 32 * len(segments)
        groups.append((len(segments), moved, F(8 * 4, moved)))
    show("HC-E03 segments, bytes, utilization", groups,
         [(1, 32, 1), (2, 64, F(1, 2)), (4, 128, F(1, 4))])

    def order_times(copy_order, compute_order):
        copied = {name: 2 * (idx + 1) for idx, name in enumerate(copy_order)}
        durations = {"A": 3, "B": 1}
        done = 0
        schedule = []
        for name in compute_order:
            start = max(done, copied[name])
            done = start + durations[name]
            schedule.append((name, start, done))
        return done + 1, schedule

    def best_for(copy_order):
        return min(order_times(copy_order, compute_order)
                   for compute_order in permutations("AB"))

    show("HC-E04 A-first and B-first best schedule", (best_for("AB"), best_for("BA")),
         ((7, [("A", 2, 5), ("B", 5, 6)]), (8, [("B", 2, 3), ("A", 4, 7)])))

    flow = flow_shop(6, (1, 3, 2))
    show("HC-E05 finish times", flow,
         [(1, 4, 6), (2, 7, 9), (3, 10, 12), (4, 13, 15), (5, 16, 18), (6, 19, 21)])
    show("HC-E05 serial and speed ratio", (6 * (1+3+2), F(6 * (1+3+2), flow[-1][-1])),
         (36, F(12, 7)))

    jobs = tuple((kind, i) for kind in ("in", "out") for i in range(3))
    witness = copy_schedule(jobs, 1, 2)
    feasible = (copy_schedule(order, 1, 2) for order in permutations(jobs))
    show("HC-E06 shared copy resource optimum", min(result[0] for result in feasible if result), 12)
    show("HC-E06 completion table", witness, (12, (2, 4, 6), (3, 5, 7), (8, 10, 12)))

    def sum_times(stages):
        return sum({"H": 3, "K": 2, "D": 2}[stage] for stage in stages)

    a = sum_times("HKD" * 4)
    b = sum_times("H" + "K" * 4 + "D")
    show("HC-E07 round-trip, resident, ratio", (a, b, F(a, b)), (28, 13, F(28, 13)))

    peak, bandwidth = 12*10**12, 600*10**9
    show("HC-E08 knee, TFLOP/s bounds", (F(peak, bandwidth),
         *(F(min(peak, bandwidth*i), 10**12) for i in (4, 40))), (20, F(12, 5), 12))

    a, b, c, d = values = [1e16, 1., -1e16, 1.]
    sequential = 0.
    for x in values:
        sequential += x
    show("HC-E09 sequential, adjacent, opposing, reference",
         (sequential, (a+b)+(c+d), (a+c)+(b+d), fsum(values)), (1., 0., 2., 2.))

    show("HC-E10 overall and kernel-only ratios", (F(10) / F("2.5"), F(10) / F("1.7")),
         (4, F(100, 17)))

    measurements = ((2, 7), (3, 3), (7, 2))
    references = tuple(min(col) for col in zip(*measurements))
    worst = tuple(max(F(m, r) for m, r in zip(row, references)) for row in measurements)
    show("HC-E11 per-platform minima and per-row worst", (references, worst),
         ((2, 2), (F(7, 2), F(3, 2), F(7, 2))))
    show("HC-E11 minimax block length", min(zip(worst, (16, 32, 64)))[1], 32)

    show("HC-E12 valid result and rejected orders",
         [dependency_output(order) for order in ("HKR", "KHR", "HRK")],
         [[5, 13, -3], None, None])


if __name__ == "__main__":
    main()
