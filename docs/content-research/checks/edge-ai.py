"""Recompute edge-AI examples on the CPU with exact unit conversions."""
from fractions import Fraction as F
from math import ceil


def record(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def quantize(value, scale, zero):
    raw = round(value / scale) + zero
    clipped = max(-128, min(127, raw))
    return raw, clipped, scale * (clipped - zero)


def latency(local, cloud, payloads, bandwidth, fixed):
    return {
        "local": sum(local),
        **{f"split{index}": sum(local[:index]) + fixed + payload / bandwidth + sum(cloud[index:])
           for index, payload in enumerate(payloads)},
    }


def scores(labels, predicted):
    pairs = list(zip(labels, predicted))
    accuracy = F(sum(a == b for a, b in pairs), len(pairs))
    recalls = {c: F(sum(a == b == c for a, b in pairs), labels.count(c)) for c in sorted(set(labels))}
    return accuracy, recalls


local = [8, 12, 18]
cloud = [2, 3, 4]
payloads = [80, 16, 6]
fixed = 4
example = latency(local, cloud, payloads, F(2), fixed)
record("example latency by cut", example, {"local": 38, "split0": 53, "split1": 27, "split2": 31})
record("example minimum", min(example, key=example.get), "split1")

flash, package = 64, 56
buffers = [12, 16, 8, 6]
record("EA-E01 flash margin, RAM usage and excess", (flash - package, sum(buffers), sum(buffers) - 40), (8, 42, 2))

lives = [(0, 3, 20), (1, 2, 12), (2, 4, 16), (3, 4, 8)]
events = sorted({instant for start, stop, _ in lives for instant in (start, stop)})
active = {instant: sum(size for start, stop, size in lives if start <= instant < stop)
          for instant in events[:-1]}
peak_slot = max(active, key=active.get)
record("EA-E02 active buffers, peak slot and peak with persistent bytes", (active, peak_slot, active[peak_slot] + 8), ({0: 20, 1: 32, 2: 36, 3: 24}, 2, 44))
q = [quantize(value, F(1, 4), -3) for value in (F(-1), F("0.76"), F(40))]
record("EA-E03 integer and dequantized values", [(clipped, value) for _, clipped, value in q], [(-7, -1), (0, F(3, 4)), (127, F(65, 2))])

input_ints, weight_ints = [1, 4, -2], [3, -2, 4]
input_zero, weight_zero = -1, 0
centred = [value - input_zero for value in input_ints]
products = [value * (weight - weight_zero) for value, weight in zip(centred, weight_ints)]
accumulator_scale = F(1, 8) * F(1, 4)
total = sum(products)
record("EA-E04 centred values, integer products, scale, raw and biased outputs", (centred, products, total, accumulator_scale, total * accumulator_scale, total + 12, (total + 12) * accumulator_scale), ([2, 5, -1], [6, -10, -4], -8, F(1, 32), F(-1, 4), 4, F(1, 8)))

for scale, expected in [(F(1, 10), ([-200, -20, 30, 300], 2, F(1, 10), F(3, 100))), (F(1, 4), ([-80, -8, 12, 120], 0, F(1, 4), F(12, 100)))]:
    batch = [quantize(F(value), scale, 0) for value in (-20, -2, 3, 30)]
    query = F(13, 100)
    _, _, approx = quantize(query, scale, 0)
    record(f"EA-E05 scale={scale}: raw integers, clipping count, dequantization, error", ([row[0] for row in batch], sum(raw != q for raw, q, _ in batch), approx, abs(approx - query)), expected)

stages = [9, 6, 13, 2]
record("EA-E06 end-to-end, excluded time, deadline met", (sum(stages), sum(stages) - stages[2], sum(stages) <= 30), (30, 17, True))
durations, powers = [20, 10, 8, 5], list(map(F, ["0.01", "0.08", "0.45", "0.60"]))
energies = [duration * power for duration, power in zip(durations, powers)]
record("EA-E07 phase energies, total energy and total milliseconds", (energies, sum(energies), sum(durations)), ([F(1, 5), F(4, 5), F(18, 5), 3], F(38, 5), 43))
average_power = sum(energies) / sum(durations)
assert round(average_power, 5) == F("0.17674")
print("EA-E07 average watts:", float(average_power))

for bandwidth, expected in [(F(1, 2), ("local", 38)), (F(4, 5), ("split2", F(71, 2))), (F(2), ("split1", 27))]:
    possibilities = latency(local, cloud, payloads, bandwidth, fixed)
    selected = min(possibilities, key=possibilities.get)
    record(f"EA-E08 B={bandwidth}, choice and latency", (selected, possibilities[selected]), expected)
base1 = local[0] + fixed + sum(cloud[1:])
base2 = sum(local[:2]) + fixed + cloud[-1]
tie = F(payloads[1] - payloads[2], base2 - base1)
possibilities = latency(local, cloud, payloads, tie, fixed)
assert possibilities["split1"] == possibilities["split2"]
record("EA-E08 equal-latency bandwidth", tie, F(10, 9))

samples = [8] * 18 + [20, 48]
index = ceil(F(95, 100) * len(samples))
record("EA-E09 nearest rank, p95, max, missed share", (index, sorted(samples)[index - 1], max(samples), F(sum(v > 25 for v in samples), len(samples))), (19, 20, 48, F(1, 20)))
network_timeout, deadline = 8, 45
local_latency = sum(local)
record("EA-E10 worst response, deadline, longest network wait", (local_latency + network_timeout, local_latency + network_timeout <= deadline, deadline - local_latency), (46, False, 7))

labels = list("AAABBB")
record("EA-E11 float metrics", scores(labels, list("AAABBA")), (F(5, 6), {"A": 1, "B": F(2, 3)}))
record("EA-E11 int8 metrics", scores(labels, list("ABABAA")), (F(1, 2), {"A": F(2, 3), "B": F(1, 3)}))

options = {"A": (F("0.90"), 29, 7, 44), "B": (F("0.87"), 21, 4, 36), "C": (F("0.89"), 25, 6, 40)}
for offset, expected in [(0, ["C"]), (3, [])]:
    temperatures = {name: (accuracy, timing + offset, energy, ram)
                    for name, (accuracy, timing, energy, ram) in options.items()}
    feasible = [name for name, (accuracy, timing, _, ram) in temperatures.items()
                if accuracy >= F("0.88") and timing <= 26 and ram <= 42]
    record(f"EA-E12 feasible at delay offset {offset} ms", feasible, expected)
    print(f"EA-E12 actual timings at offset {offset} ms:", {key: value[1] for key, value in temperatures.items()})
