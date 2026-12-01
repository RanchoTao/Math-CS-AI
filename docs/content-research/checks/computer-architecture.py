"""Recompute the lesson and CA-E01–CA-E12 using only the standard library."""

from collections import deque
from fractions import Fraction as F


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def run_lesson(load_fault=False):
    initial = {"r1": 3, "r2": 4, "r3": 0, "r4": 0, "m8": 11, "m12": 0}
    architectural = initial.copy()
    rob = deque((1, 2, 3, 4))
    destinations = {1: "r1", 2: "r3", 3: "r4", 4: "m12"}
    results, completed, committed = {}, [], []
    exception_cycle = None

    for cycle in range(1, 9):
        head = rob[0] if rob else None
        if head in results:
            value = results[head]
            if value is None:
                exception_cycle = cycle
                rob.clear()
                break
            architectural[destinations[head]] = value
            committed.append((head, cycle))
            rob.popleft()

        previous = results.copy()
        ready_now = {}
        if cycle == 2:
            ready_now[2] = initial["r2"] + 2
        if cycle == 4:
            ready_now[1] = None if load_fault else initial["m8"]
        if 3 not in previous and 1 in previous and 2 in previous:
            ready_now[3] = previous[1] + previous[2]
        if 4 not in previous and 3 in previous:
            ready_now[4] = previous[3]
        completed.extend((index, cycle) for index in ready_now)
        results.update(ready_now)
        if cycle == 2:
            assert architectural["r3"] == 0

    final = tuple(architectural[key] for key in ("r1", "r3", "r4", "m12"))
    return completed, committed, final, exception_cycle


def schedule(latencies, parents, issue_limit, slots, *, in_order=False):
    """Return each request's issue and completion ticks."""
    pending = list(latencies)
    timeline = {}
    tick = 0
    while pending:
        done = {name for name, (_, end) in timeline.items() if end <= tick}
        active = len(timeline) - len(done)
        budget = min(issue_limit, slots - active)
        for name in pending.copy():
            if budget == 0:
                break
            if not parents[name] <= done:
                if in_order:
                    break
                continue
            timeline[name] = (tick, tick + latencies[name])
            pending.remove(name)
            budget -= 1
        tick += 1
    return timeline


def makespan(timeline):
    return max(end for _, end in timeline.values())


def main():
    normal = run_lesson()
    check("lesson normal completion, retirement, final state, exception",
          normal,
          ([(2, 2), (1, 4), (3, 5), (4, 6)],
           [(1, 5), (2, 6), (3, 7), (4, 8)], (11, 6, 17, 17), None))
    check("lesson load fault", run_lesson(load_fault=True),
          ([(2, 2), (1, 4)], [], (3, 0, 0, 0), 5))
    sequential = {"r1": 3, "r2": 4, "r3": 0, "r4": 0, "m8": 11, "m12": 0}
    sequential["r1"] = sequential["m8"]
    sequential["r3"] = sequential["r2"] + 2
    sequential["r4"] = sequential["r1"] + sequential["r3"]
    sequential["m12"] = sequential["r4"]
    assert tuple(sequential[key] for key in ("r1", "r3", "r4", "m12")) == normal[2]

    instructions = 3 * 10**8
    cycles_a, cycles_b = instructions * F(6, 5), instructions
    time_a, time_b = cycles_a / (3 * 10**9), F(cycles_b, 2 * 10**9)
    check("CA-E01 cycles, IPCs, seconds, speedup",
          (cycles_a, cycles_b, instructions / cycles_a, F(instructions, cycles_b),
           time_a, time_b, time_b / time_a),
          (360000000, 300000000, F(5, 6), 1, F(3, 25), F(3, 20), F(5, 4)))

    l1, l2, dram = 1, 4, 40
    miss_1, miss_2 = F(1, 5), F(1, 4)
    global_miss = miss_1 * miss_2
    weights = (1 - miss_1, miss_1 - global_miss, global_miss)
    paths = (l1, l1 + l2, l1 + l2 + dram)
    weighted = sum(weight * time for weight, time in zip(weights, paths))
    nested = l1 + miss_1 * (l2 + miss_2 * dram)
    check("CA-E02 global miss, path weights, nested and path latency",
          (global_miss, weights, sum(weights), nested, weighted),
          (F(1, 20), (F(4, 5), F(3, 20), F(1, 20)), 1, F(19, 5), F(19, 5)))

    l1_references, l1_misses, l2_hits = 1200, 240, 180
    old_misses, new_misses = l1_misses - l2_hits, 30
    local = tuple(F(misses, l1_misses) for misses in (old_misses, new_misses))
    global_rates = tuple(F(misses, l1_references) for misses in (old_misses, new_misses))
    assert tuple(rate * F(l1_misses, l1_references) for rate in local) == global_rates
    check("CA-E03 L2 misses, local old/new, global old/new",
          (old_misses, new_misses, local, global_rates),
          (60, 30, (F(1, 4), F(1, 8)), (F(1, 20), F(1, 40))))

    bindings = {f"r{index}": f"p{index}" for index in range(1, 5)}
    values = dict(zip(bindings.values(), (2, 3, 5, 19)))
    renamed = []
    operations = (("r4", "r1", "r2"), ("r1", "r2", "r3"), ("r4", "r1", "r4"))
    for tag_number, (dst, read_a, read_b) in enumerate(operations, start=8):
        source_a, source_b = bindings[read_a], bindings[read_b]
        dest_tag = f"p{tag_number}"
        bindings[dst] = dest_tag
        values[dest_tag] = values[source_a] + values[source_b]
        renamed.append((source_a, source_b, dest_tag, values[dest_tag]))
    check("CA-E04 renamed operands, destinations and values",
          renamed, [("p1", "p2", "p8", 5), ("p2", "p3", "p9", 8), ("p9", "p8", "p10", 13)])

    times = dict(zip("ABCD", (4, 1, 2, 1)))
    parents = {"A": set(), "B": {"A"}, "C": set(), "D": {"C"}}
    ordered = schedule(times, parents, issue_limit=2, slots=4, in_order=True)
    flexible = schedule(times, parents, issue_limit=2, slots=4)
    check("CA-E05 issue/completion ordered",
          (ordered, makespan(ordered)),
          ({"A": (0, 4), "B": (4, 5), "C": (4, 6), "D": (6, 7)}, 7))
    check("CA-E05 issue/completion out of order",
          (flexible, makespan(flexible)),
          ({"A": (0, 4), "C": (0, 2), "D": (2, 3), "B": (4, 5)}, 5))
    parents["D"].add("B")
    extended = schedule(times, parents, issue_limit=2, slots=4)
    check("CA-E05 extension B to D", (extended["D"], makespan(extended)), ((5, 6), 6))

    committed_tag = "r6"
    values = {"r0": 1, committed_tag: 6}
    checkpoint = {"r": committed_tag}
    speculative = checkpoint.copy()
    speculative["r"] = "wrong"
    values[speculative["r"]] = 99
    speculative = checkpoint.copy()
    del values["wrong"]
    restored = values[speculative["r"]]
    values["right"] = restored + 4
    speculative["r"] = "right"
    committed_tag = speculative["r"]
    check("CA-E06 restored value, correct retirement",
          (restored, values[committed_tag]), (6, 10))

    queue = deque()
    accepted, occupancy = [], []
    next_index = 0
    for tick in range(5):
        if queue and (queue[0] != 0 or tick >= 4):
            queue.popleft()
        amount = min(2, 4 - len(queue))
        queue.extend(range(next_index, next_index + amount))
        next_index += amount
        accepted.append(amount)
        occupancy.append(len(queue))
    check("CA-E07 admissions, end occupancy, total",
          (accepted, occupancy, next_index),
          ([2, 2, 0, 0, 1], [2, 4, 4, 4, 4], 5))

    loads = dict.fromkeys(range(4), 12)
    independent = {key: set() for key in loads}
    chain = {key: {key - 1} if key else set() for key in loads}
    parallel = schedule(loads, independent, issue_limit=4, slots=2)
    dependent = schedule(loads, chain, issue_limit=4, slots=2)
    check("CA-E08 independent times, dependent times, makespans",
          (list(parallel.values()), list(dependent.values()),
           makespan(parallel), makespan(dependent)),
          ([(0, 12), (0, 12), (12, 24), (12, 24)],
           [(0, 12), (12, 24), (24, 36), (36, 48)], 24, 48))

    demand_base, prefills, useful, induced = 40, 20, 12, 5
    demand_after = demand_base - useful + induced
    fills_after = demand_after + prefills
    check("CA-E09 usefulness, demand misses, fills, relative fills, deltas",
          (F(useful, prefills), demand_after, fills_after, F(fills_after, demand_base),
           demand_after - demand_base, fills_after - demand_base),
          (F(3, 5), 33, 53, F(53, 40), -7, 13))

    count, walk, faults = 1000, 48, 2
    cycles = count + walk * 30 + faults * 530
    check("CA-E10 TLB hits, misses, total and mean cycles",
          (count - walk - faults, walk + faults, cycles, F(cycles, count)),
          (950, 50, 3500, F(7, 2)))

    accelerated_fraction = F(3, 5)
    improved_time = 1 - accelerated_fraction + accelerated_fraction / 3
    check("CA-E11 new fraction, speedup, speedup limit",
          (improved_time, 1 / improved_time, 1 / (1 - accelerated_fraction)),
          (F(3, 5), F(5, 3), F(5, 2)))

    loads = dict.fromkeys(range(8), 20)
    cases = {
        "independent": {key: set() for key in loads},
        "two chains": {key: {key - 1} if key not in (0, 4) else set() for key in loads},
        "one chain": {key: {key - 1} if key else set() for key in loads},
    }
    expected = {"independent": [160, 80, 40], "two chains": [160, 80, 80],
                "one chain": [160, 160, 160]}
    for case, graph in cases.items():
        times = []
        for capacity in (1, 2, 4):
            timeline = schedule(loads, graph, issue_limit=8, slots=capacity)
            assert len(timeline) == 8 and all(end - start == 20 for start, end in timeline.values())
            times.append(makespan(timeline))
        check(f"CA-E12 {case} totals, time per request",
              (times, [F(time, len(loads)) for time in times]),
              (expected[case], [F(time, 8) for time in expected[case]]))


if __name__ == "__main__":
    main()
