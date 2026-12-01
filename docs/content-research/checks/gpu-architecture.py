"""Verify the original GPU Architecture exercises with synthetic resource models."""

from collections import defaultdict, deque
from fractions import Fraction
from itertools import permutations, product
from math import gcd


def show(label, value):
    print(f"{label}: {value}")


def ceil_div(n, d):
    return (n + d - 1) // d


def segments(addresses, word_bytes=4, segment_bytes=32):
    """Model one instruction; count every segment touched by at least one byte."""
    return {byte // segment_bytes for address in addresses for byte in range(address, address + word_bytes)}


def strided_addresses(base, stride, lanes):
    return [base + stride * lane for lane in lanes]


def bank_loads(word_indices, bank_count=32):
    by_bank = defaultdict(set)
    for word in word_indices:
        by_bank[word % bank_count].add(word)
    return {bank: len(words) for bank, words in by_bank.items()}


def issue_trace(warps, load_latency):
    issue = []
    pending = deque()
    cycle = 0
    next_load = 0
    while next_load < warps or pending:
        if next_load < warps:
            issue.append(("load", next_load))
            pending.append((cycle + load_latency, next_load))
            next_load += 1
        elif pending[0][0] <= cycle:
            _, warp = pending.popleft()
            issue.append(("add", warp))
        else:
            issue.append(None)
        cycle += 1
    return issue


def launch_shape(threads, warp_width):
    allocated = ceil_div(threads, warp_width) * warp_width
    return allocated // warp_width, allocated, allocated - threads


for count, base, stride in product((1, 3, 16, 32), range(0, 96, 4), range(4, 68, 4)):
    first_segment = base // 32
    last_segment = (base + (count - 1) * stride) // 32
    expected = last_segment - first_segment + 1 if stride <= 32 else count
    assert len(segments(strided_addresses(base, stride, range(count)))) == expected

main = []
for stride in (4, 12):
    addresses = strided_addresses(12, stride, range(32))
    touched = segments(addresses)
    traffic = len(touched) * 32
    main.append((addresses[-1], min(touched), max(touched), len(touched), traffic, Fraction(4 * len(set(addresses)), traffic)))
assert main == [(136, 0, 4, 5, 160, Fraction(4, 5)), (384, 0, 12, 13, 416, Fraction(4, 13))]
show("worked last address, first/last segments, total segments, bytes, efficiency", main)

block = [(x, y) for y in range(5) for x in range(10)]
index = block.index((7, 3))
warp_id, lane = divmod(index, 32)
count, slots, tail = launch_shape(len(block), 32)
assert (index, warp_id, lane, count, slots - 32 - tail) == (37, 1, 5, 2, 18)
show("GA-E01 linear id, warp, lane, total warps, valid lanes in final warp", (index, warp_id, lane, count, 32 - tail))

shape = [launch_shape(96, width) for width in (32, 64)]
assert shape == [(3, 96, 0), (2, 128, 32)]
show("GA-E02 warps or waves, resident lane slots, inactive tail", shape)

predicates = [lane % 4 == 0 for lane in range(32)]
executed = sum(3 if condition else 5 for condition in predicates)
issued = 3 + 5
efficiency = Fraction(executed, 32 * issued)
assert (sum(predicates), len(predicates) - sum(predicates), issued, executed, efficiency) == (8, 24, 8, 144, Fraction(9, 16))
show("GA-E03 per-path lanes, issued warp instructions, useful lane instructions, fraction", (sum(predicates), len(predicates) - sum(predicates), issued, executed, efficiency))

stats = []
for count in (1, 3, 4):
    trace = issue_trace(count, load_latency=4)
    load_at = {}
    for cycle, operation in enumerate(trace):
        if operation is None:
            continue
        name, warp = operation
        if name == "load":
            load_at[warp] = cycle
        else:
            assert cycle == load_at[warp] + 4
    loads = [cycle for cycle, operation in enumerate(trace) if operation and operation[0] == "load"]
    adds = [cycle for cycle, operation in enumerate(trace) if operation and operation[0] == "add"]
    bubbles = [cycle for cycle, operation in enumerate(trace) if operation is None]
    stats.append((loads, adds, bubbles, Fraction(len(loads) + len(adds), len(trace))))
assert stats == [([0], [4], [1, 2, 3], Fraction(2, 5)), ([0, 1, 2], [4, 5, 6], [3], Fraction(6, 7)), ([0, 1, 2, 3], [4, 5, 6, 7], [], 1)]
show("GA-E04 load slots, add slots, bubbles, utilization", stats)

addresses = [28, 32, 60, 64, 60]
touched = sorted(segments(addresses))
charged = 32 * len(touched)
useful = len({byte for start in addresses for byte in range(start, start + 4)})
assert (touched, charged, useful, Fraction(useful, charged)) == ([0, 1, 2], 96, 16, Fraction(1, 6))
show("GA-E05 segments, charged bytes, unique bytes, efficiency", (touched, charged, useful, Fraction(useful, charged)))

stats = []
for first, second in ((20, 148), (0, 128)):
    a, b = [segments(strided_addresses(offset, 4, range(32))) for offset in (first, second)]
    stats.append((sorted(a), sorted(b), len(a) + len(b), len(a | b)))
assert stats == [(list(range(5)), list(range(4, 9)), 10, 9), (list(range(4)), list(range(4, 8)), 8, 8)]
show("GA-E06 per-warp segment sets, requests, and cross-request unique segments", stats)

for stride in range(1, 65):
    banks = bank_loads([stride * lane for lane in range(32)])
    conflict = gcd(stride, 32)
    assert len(banks) == 32 // conflict
    assert set(banks.values()) == {conflict}
stats = [(32 // gcd(s, 32), gcd(s, 32)) for s in (3, 6, 16)]
assert stats == [(32, 1), (16, 2), (2, 16)]
show("GA-E07 for strides 3,6,16: distinct banks and words per bank", stats)

loads = bank_loads([5, 5, 37, 69, 6])
broadcast = bank_loads([5] * 5)
assert loads == {5: 3, 6: 1} and broadcast == {5: 1}
show("GA-E08 loads and minimum rounds before, after broadcast",
     (loads, max(loads.values()), broadcast, max(broadcast.values())))

block_threads, warp_width = 128, 32
warps_per_block = ceil_div(block_threads, warp_width)
max_warps = 48
registers_per_block = block_threads * 48
assert warps_per_block == 4 and registers_per_block == 6144
stats = []
for shared_per_block in (10, 6):
    limits = 1536 // block_threads, max_warps // warps_per_block, 12, 49152 // registers_per_block, 48 // shared_per_block
    resident = min(limits) * warps_per_block
    stats.append((limits, resident, Fraction(resident, max_warps)))
assert stats == [((12, 12, 12, 8, 4), 16, Fraction(1, 3)), ((12, 12, 12, 8, 8), 32, Fraction(2, 3))]
show("GA-E09 block limits, resident warps and occupancy", stats)

raw_per_warp = 33 * 32
rounded_per_warp = ceil_div(raw_per_warp, 256) * 256
assert (raw_per_warp, rounded_per_warp) == (1056, 1280)
stats = []
for registers_per_warp in (rounded_per_warp, raw_per_warp):
    per_block = 2 * registers_per_warp
    blocks = min(16, 48 // 2, 32768 // per_block)
    stats.append((per_block, blocks, 2 * blocks, Fraction(2 * blocks, 48)))
assert stats == [(2560, 12, 24, Fraction(1, 2)), (2112, 15, 30, Fraction(5, 8))]
show("GA-E10 registers per block, resident blocks, warps, occupancy", stats)

stats = []
for mask in (range(32), range(16), range(0, 32, 2)):
    a, b = [len(segments(strided_addresses(0, stride, mask))) for stride in (4, 36)]
    stats.append((len(mask), a, b, Fraction(b, a)))
assert stats == [(32, 4, 32, 8), (16, 2, 16, 8), (16, 4, 16, 4)]
show("GA-E11 active lanes, segment counts per layout, traffic ratio", stats)

outcomes = {}
for order in permutations(("write", "read")):
    shared = 0
    for operation in order:
        if operation == "write":
            shared = 7
        else:
            observed = shared + 1
    outcomes[order] = observed
assert outcomes == {("write", "read"): 8, ("read", "write"): 1}
assert outcomes[("write", "read")] == 8
show("GA-E12 allowed serial traces and observed output", outcomes)
