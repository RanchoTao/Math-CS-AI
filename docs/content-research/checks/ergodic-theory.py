"""Recalculate the finite dynamics, event probabilities and entropy exercises."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import isclose, log2


def record(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def orbit(start, transform, count):
    values = []
    for _ in range(count):
        values.append(start)
        start = transform(start)
    return values


def cycle(start, transform):
    values = [start]
    item = transform(start)
    while item != start:
        values.append(item)
        item = transform(item)
    return values


def mean(values):
    return F(sum(values), len(values))


def entropy(values):
    return -sum(float(p) * log2(float(p)) for p in values if p)


def block_masses(state_count, assignment, transform, times):
    masses = defaultdict(F)
    for state in range(state_count):
        word = tuple(assignment(i) for i in orbit(state, transform, times))
        masses[word] += F(1, state_count)
    return dict(masses)


def probability_word(word, p):
    ones = word.count(1)
    return p**ones * (1 - p)**(len(word) - ones)


add_two = lambda x: (x + 2) % 6
example_orbits = [orbit(start, add_two, 8) for start in (0, 1)]
long_means = [mean(cycle(start, add_two)) for start in (0, 1)]
record("example two records, partial means, cycle means, space mean", (example_orbits, list(map(mean, example_orbits)), long_means, mean(list(range(6)))), ([[0, 2, 4, 0, 2, 4, 0, 2], [1, 3, 5, 1, 3, 5, 1, 3]], [F(7, 4), F(11, 4)], [2, 3], F(5, 2)))

probabilities = [F(1, 2), F(1, 4), F(1, 4)]
preimage_0 = next(i for i in range(3) if (i + 1) % 3 == 0)
preserving = [F(1, 3)] * 3
assert all(preserving[i] == preserving[(i + 1) % 3] for i in range(3))
record("ET-E01 preimage, unequal masses and invariant weights", (preimage_0, probabilities[preimage_0], probabilities[0], preserving), (2, F(1, 4), F(1, 2), [F(1, 3)] * 3))

left, right = F(3, 8), F(5, 8)
branches = [((left + shift) / 2, (right + shift) / 2) for shift in range(2)]
record("ET-E02 preimage intervals, lengths, total", (branches, [b - a for a, b in branches], sum(b - a for a, b in branches)), ([(F(3, 16), F(5, 16)), (F(11, 16), F(13, 16))], [F(1, 8), F(1, 8)], F(1, 4)))
cycle12 = cycle(4, lambda x: (x + 5) % 12)
record("ET-E03 seventh iterate and period", (cycle12[7], len(cycle12)), (3, 12))

invariant = []
for count in range(11):
    for subset in combinations(range(10), count):
        if {(x + 4) % 10 for x in subset} == set(subset):
            invariant.append(subset)
record("ET-E04 invariant sets and masses", (invariant, [F(len(s), 10) for s in invariant]), ([(), (0, 2, 4, 6, 8), (1, 3, 5, 7, 9), tuple(range(10))], [0, F(1, 2), F(1, 2), 1]))
partial = orbit(4, add_two, 7)
record("ET-E05 record, finite average, orbit limit, spatial mean", (partial, mean(partial), mean(cycle(4, add_two)), mean(list(range(6)))), ([4, 0, 2, 4, 0, 2, 4], F(16, 7), 2, F(5, 2)))

rotated = cycle(F(1, 16), lambda x: (x + F(3, 8)) % 1)
hits = [x for x in rotated if x < F(1, 4)]
components = [(F(k, 8), F(k, 8) + F(1, 16)) for k in range(8)]
assert {(a + F(3, 8)) % 1 for a, _ in components} == {a for a, _ in components}
record("ET-E06 period, sorted visits, frequency, invariant measure", (len(rotated), sorted(hits), F(len(hits), len(rotated)), sum(b - a for a, b in components)), (8, [F(1, 16), F(3, 16)], F(1, 4), F(1, 2)))

returns = []
for start in (1, 5):
    history = orbit(start, lambda x: (x + 3) % 8, 9)
    first = next(i for i, x in enumerate(history[1:], 1) if x in {1, 5})
    returns.append((history[1:5], first, history[first], history[8]))
record("ET-E07 positive orbit traces and first returns", returns, [([4, 7, 2, 5], 4, 5, 1), ([0, 3, 6, 1], 4, 1, 5)])
intersections = [F(int((0 + n) % 2 == 0), 2) for n in range(1, 5)]
record("ET-E08 parity correlations and mixing target", (intersections, F(1, 2)**2), ([0, F(1, 2), 0, F(1, 2)], F(1, 4)))

event = lambda block, start: block[start:start + 2] == (1, 0)
p = F(1, 4)
words = list(product((0, 1), repeat=5))
event_mass = sum(probability_word(word, p) for word in words if event(word, 0))
intersect_3 = sum(probability_word(word, p) for word in words if event(word, 0) and event(word, 3))
intersect_1 = sum(probability_word(word, p) for word in words if event(word, 0) and event(word, 1))
record("ET-E09 event and joint probabilities", (event_mass, intersect_3, intersect_1), (F(3, 16), F(9, 256), 0))

partition = [F(1, 2), F(1, 4), F(1, 4)]
joint = [a * b * c for a, b, c in product(partition, repeat=3)]
record("ET-E10 single, triple and normalized entropy", (entropy(partition), entropy(joint), entropy(joint) / 3), (1.5, 4.5, 1.5))
for size in (1, 2, 4, 16):
    parity = block_masses(6, lambda x: x % 2, add_two, size)
    fine = block_masses(6, lambda x: x, add_two, size)
    record(f"ET-E11 block sizes at n={size}", (len(parity), len(fine)), (2, 6))
    assert entropy(parity.values()) == 1
    assert isclose(entropy(fine.values()), log2(6))
    print(f"ET-E11 entropies at n={size}:", entropy(parity.values()), entropy(fine.values()))

iid3 = {word: probability_word(word, p) for word in product((0, 1), repeat=3)}
constant3 = {(0, 0, 0): 1 - p, (1, 1, 1): p}
assert sum(iid3.values()) == sum(constant3.values()) == 1
single = entropy([p, 1 - p])
iid_entropy = entropy(iid3.values())
constant_entropy = entropy(constant3.values())
assert isclose(iid_entropy, 3 * single)
assert isclose(constant_entropy, single)
record("ET-E12 rounded single, independent block, repeated block entropies", (round(single, 6), round(iid_entropy, 6), round(constant_entropy, 6)), (0.811278, 2.433834, 0.811278))
print("ET-E12 3-block probabilities (iid, constant):", iid3, constant3)
