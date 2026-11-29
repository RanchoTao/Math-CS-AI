"""Exact local checks for the parallel-computing worked example and exercises."""

from collections import Counter, deque
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from functools import cache
from itertools import accumulate, combinations, permutations
from math import ceil


def check(name, actual, expected):
    assert actual == expected, f"{name}: got {actual!r}, expected {expected!r}"
    print(f"{name}: {actual}", flush=True)


def ready_tasks(graph, done):
    return sorted(task for task, predecessors in graph.items()
                  if task not in done and predecessors <= done)


def greedy(graph, processors):
    done = set()
    rounds = []
    while len(done) != len(graph):
        batch = tuple(ready_tasks(graph, done)[:processors])
        assert batch, "Tasks remain but none are ready"
        rounds.append(batch)
        done.update(batch)
    return rounds


def validate_schedule(graph, processors, rounds):
    done = set()
    for batch in rounds:
        assert 0 < len(batch) <= processors
        assert len(batch) == len(set(batch))
        assert set(batch) <= set(ready_tasks(graph, done))
        done.update(batch)
    return done == set(graph)


def work_and_span(graph, costs=None):
    if costs is None:
        costs = dict.fromkeys(graph, 1)

    @cache
    def finish(task):
        return costs[task] + max((finish(parent) for parent in graph[task]), default=0)

    return sum(costs.values()), max(map(finish, graph), default=0)


def greedy_bounds(work, span, processors):
    lower = max(ceil(Fraction(work, processors)), span)
    upper = Fraction(work - span, processors) + span
    return lower, upper


def optimal_unit_time(graph, processors):
    @cache
    def run(done):
        if len(done) == len(graph):
            return 0
        choices = ready_tasks(graph, done)
        return 1 + min(run(done.union(batch))
                       for count in range(1, min(processors, len(choices)) + 1)
                       for batch in combinations(choices, count))

    return run(frozenset())


def check_lesson():
    graph = {
        "a": set(), "b": set(), "c": set(), "d": {"a"}, "e": {"b"}, "f": {"c"},
        "g": {"d", "e"}, "h": {"f"}, "j": {"a"}, "i": {"g", "h", "j"},
    }
    work, span = work_and_span(graph)
    check("lesson work and span", (work, span), (10, 4))
    schedules = [greedy(graph, p) for p in (1, 2, 3)]
    for p, rounds in enumerate(schedules, start=1):
        assert validate_schedule(graph, p, rounds)
    check("lesson serial, 2-worker and 3-worker times",
          list(map(len, schedules)), [10, 6, 4])
    check("lesson 2-worker schedule", schedules[1],
          [("a", "b"), ("c", "d"), ("e", "f"), ("g", "h"), ("j",), ("i",)])
    check("lesson 3-worker schedule", schedules[2],
          [("a", "b", "c"), ("d", "e", "f"), ("g", "h", "j"), ("i",)])
    check("lesson greedy bounds for 2 and 3 workers",
          [greedy_bounds(work, span, p) for p in (2, 3)], [(5, 7), (4, 6)])
    check("lesson exhaustive optimum for 2 and 3 workers",
          [optimal_unit_time(graph, p) for p in (2, 3)], [6, 4])
    speedups = [Fraction(work, len(rounds)) for rounds in schedules[1:]]
    efficiencies = [speedup / p for p, speedup in enumerate(speedups, start=2)]
    check("lesson speedups and efficiencies", (speedups, efficiencies),
          ([Fraction(5, 3), Fraction(5, 2)], [Fraction(5, 6), Fraction(5, 6)]))


def check_scheduling():
    graph = {"A": set(), "B": set(), "C": {"A"}, "D": {"B"}, "E": {"C", "D"}}
    costs = dict(zip("ABCDE", (2, 3, 5, 4, 2)))
    work, span = work_and_span(graph, costs)
    paths = [sum(costs[task] for task in path) for path in ("ACE", "BDE")]
    check("PC-E01 work, span, path lengths and two-worker lower bound",
          (work, span, paths, max(Fraction(work, 2), span)), (16, 9, [9, 9], 9))

    graph = {
        "a": set(), "b": set(), "c": set(), "d": {"a", "b"}, "e": {"c"},
        "f": {"d", "e"}, "g": {"d"},
    }
    work, span = work_and_span(graph)
    rounds = greedy(graph, 2)
    assert validate_schedule(graph, 2, rounds)
    check("PC-E02 schedule, work, span, and bounds",
          (rounds, work, span, greedy_bounds(work, span, 2)),
          ([("a", "b"), ("c", "d"), ("e", "g"), ("f",)], 7, 3, (4, 5)))

    graph = {"a": set(), "b": set(), "c": set(), "x": set(), "y": {"x"}, "z": {"y"}}
    rounds = greedy(graph, 2)
    check("PC-E03 lexical greedy schedule", rounds, [("a", "b"), ("c", "x"), ("y",), ("z",)])
    accelerated = [("a", "x"), ("b", "y"), ("c", "z")]
    assert validate_schedule(graph, 2, accelerated)
    check("PC-E03 greedy duration, alternate duration and brute-force optimum",
          (len(rounds), len(accelerated), optimal_unit_time(graph, 2)), (4, 3, 3))

    serial, parallel, processors, overhead = 6, 54, 6, 3
    baseline = serial + parallel
    ideal = serial + Fraction(parallel, processors)
    speedup = baseline / ideal
    measured_model = ideal + overhead
    check("PC-E04 baseline, ideal time, speedup, efficiency, limit, and overhead case",
          (baseline, ideal, speedup, speedup / processors, Fraction(baseline, serial),
           measured_model, baseline / measured_model),
          (60, 15, 4, Fraction(2, 3), 10, 18, Fraction(10, 3)))


def check_shared_memory():
    finals = Counter()
    increments = {"A": 4, "B": 7}
    for order in permutations(("Ar", "Aw", "Br", "Bw")):
        if any(order.index(actor + "r") > order.index(actor + "w") for actor in increments):
            continue
        value = 10
        cache_by_actor = {}
        for actor, operation in order:
            if operation == "r":
                cache_by_actor[actor] = value
            else:
                value = cache_by_actor[actor] + increments[actor]
        finals[value] += 1
    check("PC-E05 valid interleavings and result histogram",
          (sum(finals.values()), dict(sorted(finals.items()))), (6, {14: 2, 17: 2, 21: 2}))

    costs = (9, 8, 7, 6, 2, 1)
    contiguous = [sum(costs[start:start + 2]) for start in range(0, len(costs), 2)]
    round_robin = [sum(costs[worker::3]) for worker in range(3)]
    least_loaded = [0, 0, 0]
    for cost in costs:
        index = min(range(3), key=least_loaded.__getitem__)
        least_loaded[index] += cost
    policies = (contiguous, round_robin, least_loaded)
    check("PC-E06 loads, total work, and completion times",
          (policies, [sum(loads) for loads in policies], [max(loads) for loads in policies]),
          (([17, 13, 3], [15, 10, 8], [10, 10, 13]), [33] * 3, [17, 15, 13]))


def check_aggregates():
    values = (7, -2, 5, 0, -4, 8, 1, 3)
    layer = values
    levels = []
    while len(layer) > 1:
        layer = tuple(left + right for left, right in zip(layer[::2], layer[1::2]))
        levels.append(layer)
    check("PC-E07 reduction layers, serial sum, work and span",
          (levels, sum(values), sum(map(len, levels)), len(levels)),
          ([(5, 5, 4, 4), (10, 8), (18,)], 18, 7, 3))

    values = (4, -1, 6, 2, -3, 5, 1, 8, 0)
    blocks = [tuple(accumulate(values[start:start + 3])) for start in range(0, len(values), 3)]
    totals = [block[-1] for block in blocks]
    offsets = list(accumulate([0] + totals[:-1]))
    result = [offset + local for offset, block in zip(offsets, blocks) for local in block]
    check("PC-E08 local scans, totals, offsets and global scan", (blocks, totals, offsets, result),
          ([(4, 3, 9), (2, -1, 4), (1, 9, 9)], [9, 4, 9], [0, 9, 13],
           [4, 3, 9, 11, 8, 13, 14, 22, 22]))
    assert result == list(accumulate(values))


def rendezvous(scripts):
    queues = [deque(actions) for actions in scripts]
    receives = [None, None]
    matches = 0
    while all(queues):
        sender = next((i for i in (0, 1)
                       if queues[i][0][0] == "send" and queues[1 - i][0][0] == "receive"), None)
        if sender is None:
            break
        _, payload = queues[sender].popleft()
        receiver = 1 - sender
        queues[receiver].popleft()
        receives[receiver] = payload
        matches += 1
    return tuple(receives), matches, not any(queues)


def check_communication():
    startup, per_byte = 6, Fraction(1, 4)
    each = startup + per_byte * 8
    small = 4 * each
    large = startup + per_byte * 32
    check("PC-E09 individual cost, separate cost, merged cost and saving",
          (each, small, large, small - large), (8, 32, 14, 18))

    scripts = [(("send", 3), ("receive", None)), (("send", 5), ("receive", None))]
    check("PC-E10 send-send receive values, matches and completion",
          rendezvous(scripts), ((None, None), 0, False))
    scripts[1] = tuple(reversed(scripts[1]))
    check("PC-E10 corrected receive values, matches and completion",
          rendezvous(scripts), ((5, 3), 2, True))

    before, after = (4, 7, 5), (6, 1, 3)
    release = max(before)
    waiting = tuple(release - elapsed for elapsed in before)
    finish = tuple(release + elapsed for elapsed in after)
    check("PC-E11 barrier release, wait times, total waiting, finish times and wall time",
          (release, waiting, sum(waiting), finish, max(finish)), (7, (3, 0, 2), 5, (13, 8, 10), 13))


def polynomial(index):
    return index * (index + 3)


def check_local_pool():
    items = list(range(24))
    sequential = [polynomial(i) for i in items]
    check("PC-E12 sequential terms, squares sum, index sum and output sum",
          (len(sequential), sum(i * i for i in items), sum(items), sum(sequential)),
          (24, 4324, 276, 5152))
    results = []
    for workers in (2, 4):
        with ProcessPoolExecutor(max_workers=workers) as executor:
            mapped = list(executor.map(polynomial, items, chunksize=3))
            repeated = list(executor.map(polynomial, items, chunksize=3))
        results.append((workers, mapped == repeated == sequential, sum(mapped)))
    check("PC-E12 real local process pools match sequential output", results,
          [(2, True, 5152), (4, True, 5152)])
    timings = (48, 30, 20)
    speedups = [Fraction(timings[0], elapsed) for elapsed in timings]
    efficiencies = [speedup / workers for speedup, workers in zip(speedups, (1, 2, 4))]
    check("PC-E12 illustrative speedups and efficiencies", (speedups, efficiencies),
          ([1, Fraction(8, 5), Fraction(12, 5)], [1, Fraction(4, 5), Fraction(3, 5)]))


def main():
    check_lesson()
    check_scheduling()
    check_shared_memory()
    check_aggregates()
    check_communication()
    check_local_pool()


if __name__ == "__main__":
    main()
