"""Check the inference worked example and exercises with Python 3."""
from fractions import Fraction as F
from math import ceil, exp, log, prod


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def stored_bytes(layers, heads, dimension, elem_bytes):
    return 2 * prod((layers, heads, dimension, elem_bytes))


def block_counts(lengths, block):
    return tuple((length + block - 1) // block for length in lengths)


def dynamic_batches(arrivals, max_batch, max_delay):
    waiting = []
    executions = []
    server_free = 0
    now = 0
    i = 0
    while waiting or i < len(arrivals):
        while i < len(arrivals) and arrivals[i] <= now:
            waiting.append(arrivals[i])
            i += 1
        if now >= server_free and waiting:
            if len(waiting) >= max_batch or now - waiting[0] >= max_delay:
                batch = waiting[:max_batch]
                del waiting[:max_batch]
                server_free = now + 3 + len(batch)
                executions.append((now, server_free, batch))
        now += 1
    return executions


def generate(requests, capacity, continuous):
    waiting = list(requests)
    active = {}
    emitted = {name: [] for name, _, _ in requests}
    activity = []
    tick = 0
    while waiting or active:
        if continuous or not active:
            while waiting and len(active) < capacity and waiting[0][1] <= tick:
                name, _, count = waiting.pop(0)
                active[name] = count
        activity.append(tuple(active))
        for name in tuple(active):
            emitted[name].append(tick + 1)
            active[name] -= 1
            if active[name] == 0:
                del active[name]
        tick += 1
    return activity, emitted


def nearest_rank(samples, p):
    return sorted(samples)[ceil(len(samples)*p) - 1]


def attention(query, keys, values):
    weights = [exp(query * k) for k in keys]
    return sum(a*b for a, b in zip(weights, values)) / sum(weights)


def main():
    one = stored_bytes(12, 4, 64, 2)
    lengths = (17, 29, 33)
    blocks = block_counts(lengths, 16)
    live = one * sum(lengths) // 1024
    allocated = one * sum(blocks) * 16 // 1024
    reserved = one * 64 * len(lengths) // 1024
    show("example bytes per position, blocks, live/allocated/waste/fixed KiB",
         (one, blocks, sum(blocks), live, allocated, allocated-live, reserved, reserved-allocated),
         (12288, (2, 2, 3), 7, 948, 1344, 396, 2304, 960))

    times = [sum((3, 5, 12, 2)), 30, 38, 54]
    itl = [b-a for a, b in zip(times, times[1:])]
    show("IS-E01 TTFT, ITLs, mean ITL, full latency",
         (times[0], itl, F(sum(itl), len(itl)), times[-1]), (22, [8, 8, 16], F(32,3), 54))

    stages = dynamic_batches([0, 2, 4, 9, 10], 3, 5)
    show("IS-E02 execution intervals and arrival groups", stages, [(4,10,[0,2,4]), (14,19,[9,10])])
    show("IS-E02 queue times and full latencies",
         ([s-a for s, _, group in stages for a in group],
          [e-a for _, e, group in stages for a in group]), ([4,2,0,5,4], [10,8,6,10,9]))

    rate = F(8*1000, 40)
    show("IS-E03 service rate, utilizations, backlog lower bound",
         (rate, 150/rate, 210/rate, (210-rate)*5), (200, F(3,4), F(21,20), 50))

    samples = [3, 4, 5, 5, 6, 7, 7, 8, 9, 40]
    quantiles = tuple(nearest_rank(samples, p) for p in (F(1,2), F(9,10), F(99,100)))
    show("IS-E04 percentiles, average, fraction within 10 ms",
         (quantiles, F(sum(samples), len(samples)), F(sum(x<=10 for x in samples), len(samples))),
         ((6,9,40), F(47,5), F(9,10)))

    exact, wrong = (stored_bytes(24, h, 128, 2) for h in (8, 32))
    show("IS-E05 actual bytes/token, KiB/token, 2048-token MiB, mistaken size and ratio",
         (exact, exact//1024, exact*2048//1024**2, wrong//1024, wrong*2048//1024**2, F(wrong,exact)),
         (98304, 96, 192, 384, 768, 4))

    fragmentation = []
    lengths = (16, 17, 31, 32, 33)
    for b in (16, 8):
        blocks = block_counts(lengths, b)
        capacity = sum(blocks) * b
        fragmentation.append((blocks, sum(blocks), capacity, capacity - sum(lengths)))
    show("IS-E06 live positions and block/capacity/waste tables",
         (sum(lengths), fragmentation), (129, [((1,2,2,2,3), 10, 160,31), ((2,3,4,4,5),18,144,15)]))

    old = (15, 30, 31)
    current = block_counts((*old, 17), 16)
    reserved = block_counts(tuple(n+8 for n in old) + (17+20,), 16)
    show("IS-E07 current and reserved blocks, headroom decisions",
         (current, sum(current), reserved, sum(reserved), sum(current)<=10, sum(reserved)<=10),
         ((1,2,2,2), 7, (2,3,3,3), 11, True, False))

    req = [("A",0,3), ("B",1,1), ("C",2,2)]
    for label, toggle, expected in (
        ("continuous", True, ([("A",), ("A","B"), ("A","C"), ("C",)], (1,2,3), (3,2,4), (1,1,1))),
        ("fixed", False, ([("A",), ("A",), ("A",), ("B","C"), ("C",)], (1,4,4), (3,4,5), (1,3,2))),
    ):
        activity, emitted = generate(req, 2, toggle)
        show("IS-E08 " + label + " batches, first, last, TTFT",
             (activity, tuple(v[0] for v in emitted.values()), tuple(v[-1] for v in emitted.values()),
              tuple(emitted[name][0]-arrival for name,arrival,_ in req)), expected)

    arrivals, workers, queue_cap, service = 8, 2, 4, 6
    accepted = min(arrivals, workers + queue_cap)
    finish = [(i//workers + 1)*service for i in range(accepted)]
    good = sum(t<=12 for t in finish)
    show("IS-E09 completions, rejected, all/accepted on-time",
         (finish, arrivals-accepted, F(good,arrivals), F(good,accepted)),
         ([6,6,12,12,18,18], 2, F(1,2), F(2,3)))

    pool = (8-3-1)*1024
    fits, remaining = divmod(pool, 192)
    show("IS-E10 pool, count, use, remainder, next required MiB",
         (pool, fits, fits*192, remaining, (fits+1)*192), (4096,21,4032,64,4224))

    for label, success, on_time, tail, expected in (
        ("A",970,965,28,(97,F(193,2),F(193,200),28)),
        ("B",990,890,62,(99,89,F(89,100),62)),
    ):
        # Construct a latency multiset that meets the fictional aggregates.
        observed = [min(tail, 40)]*on_time + [max(tail, 41)]*(success-on_time)
        assert sum(t <= 40 for t in observed) == on_time
        show("IS-E11 " + label + " rates, success-sample P99",
             (F(success,10), F(on_time,10), F(on_time,1000), nearest_rank(observed,F(99,100))),
             expected)

    q, keys, values = log(2), [0,1,2], [2,4,8]
    k_cache, v_cache = [], []
    outputs = []
    for index, (k,v) in enumerate(zip(keys, values), start=1):
        k_cache.append(k)
        v_cache.append(v)
        result = attention(q,k_cache,v_cache)
        direct = attention(q,keys[:index],values[:index])
        exact = F(sum(2**key*value for key,value in zip(keys[:index],values[:index])),
                  sum(2**key for key in keys[:index]))
        assert abs(result - direct) < 1e-12
        assert abs(result - exact) < 1e-12
        outputs.append(exact)
    show("IS-E12 causal outputs, cached vs recomputed", outputs, [2,F(10,3),6])


if __name__ == "__main__":
    main()
