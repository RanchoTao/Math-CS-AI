"""Check the speech/audio example and exercises using synthetic data and Python."""

from cmath import exp
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, groupby, product
from math import cos, isclose, log, pi, prod, sqrt

BLANK = "_"


def check(label, value, expected):
    assert value == expected, (label, value, expected)
    print(f"{label}: {value}")


def collapse(path):
    return "".join(label for label, _ in groupby(path) if label != BLANK)


def forward(frames, target):
    if not target:
        return [[prod(frame[BLANK] for frame in frames[:t+1])] for t in range(len(frames))]
    states = BLANK + BLANK.join(target) + BLANK
    previous = [Q(1)] + [Q(0)] * (len(states) - 1)
    table = []
    for frame in frames:
        current = []
        for i, label in enumerate(states):
            mass = previous[i]
            if i > 0:
                mass += previous[i - 1]
            if i >= 2 and label != BLANK and label != states[i - 2]:
                mass += previous[i - 2]
            current.append(frame[label] * mass)
        table.append(current)
        previous = current
    return table


def path_weights(frames):
    for path in product(*frames):
        yield "".join(path), prod(frame[label] for label, frame in zip(path, frames, strict=True))


def edit_distance(reference, hypothesis):
    previous = list(range(len(hypothesis) + 1))
    for i, left in enumerate(reference, 1):
        current = [i]
        for j, right in enumerate(hypothesis, 1):
            current.append(min(previous[j] + 1, current[-1] + 1,
                               previous[j - 1] + (left != right)))
        previous = current
    return previous[-1]


def evaluate_labels(truth, scores, cutoff):
    counts = [0, 0, 0]
    for labels, row in zip(truth, scores, strict=True):
        predicted = {label for label, score in row.items() if score >= cutoff}
        counts[0] += len(labels & predicted)
        counts[1] += len(predicted - labels)
        counts[2] += len(labels - predicted)
    tp, fp, fn = counts
    return (tp, fp, fn), Q(2 * tp, 2 * tp + fp + fn)


def groups_overlap(splits):
    groups = [{item[:-1] for item in split} for split in splits]
    return tuple(tuple(sorted(left & right)) for left, right in combinations(groups, 2))


def main():
    a_probs = [Q(3, 4), Q(1, 4), Q(1, 2), Q(3, 4)]
    frames = [{BLANK: 1-p, "a": p} for p in a_probs]
    table = forward(frames, "aa")
    scaled = [tuple(v * den for v in row) for row, den in zip(table, (4, 16, 32, 128), strict=True)]
    check("Example forward numerators", scaled,
          [(1, 3, 0, 0, 0), (3, 4, 9, 0, 0), (3, 7, 13, 9, 0), (3, 30, 20, 66, 9)])
    paths = list(path_weights(frames))
    matches = {path: weight * 128 for path, weight in paths if collapse(path) == "aa"}
    probability = sum(table[-1][-2:])
    check("Example matches and final probability",
          (len(paths), matches, probability, sum(matches.values()) / 128),
          (16, {"_a_a": 3, "a__a": 27, "a_a_": 9, "a_aa": 27, "aa_a": 9},
           Q(75, 128), Q(75, 128)))
    loss = -log(float(probability))
    assert isclose(loss, log(128 / 75), rel_tol=1e-14)
    print(f"Example negative log likelihood: {loss:.12f}")

    frames3 = [{BLANK: Q(1, 6), "a": Q(1, 3), "b": Q(1, 2)}] * 6
    masses = defaultdict(Q)
    for path, weight in path_weights(frames3):
        masses[collapse(path)] += weight
    targets = ["".join(symbols) for n in range(7) for symbols in product("ab", repeat=n)]
    for label in targets:
        last = forward(frames3, label)[-1]
        assert sum(last[-2:]) == masses[label]
    check("Derivation exact cross-check of six-frame vocabulary, targets, and mass",
          (3**6, len(targets), sum(masses.values())), (729, 127, 1))

    n, fs, length, hop = 16_000, 16_000, 400, 160
    starts = list(range(0, n-length+1, hop))
    check("SA-E01 length and hop in ms, frames, last start and uncovered samples",
          (Q(length*1000, fs), Q(hop*1000, fs), len(starts), starts[-1], n-(starts[-1]+length)),
          (25, 10, 98, 15520, 80))

    f_low, f_high, fs = 1000, 7000, 8000
    slow = [cos(2*pi*f_low*i/fs) for i in range(32)]
    fast = [cos(2*pi*f_high*i/fs) for i in range(32)]
    assert all(isclose(a, b, abs_tol=1e-12) for a, b in zip(slow, fast, strict=True))
    first_five = (1, sqrt(2)/2, 0, -sqrt(2)/2, -1)
    assert all(isclose(a, b, abs_tol=1e-12) for a, b in zip(slow[:5], first_five, strict=True))
    print("SA-E02 shared samples (0 to 4):", tuple(round(x, 12) for x in slow[:5]))

    frame = (2, 0, -2, 0)
    spectrum = [sum(x * exp(-2j*pi*k*i/len(frame)) for i, x in enumerate(frame))
                for k in range(len(frame))]
    assert max(abs(x.imag) for x in spectrum) < 1e-12
    check("SA-E03 DFT (integer grid)", tuple(round(x.real) for x in spectrum), (0, 4, 0, 4))
    power = tuple(round(abs(x)**2, 12) for x in spectrum[:3])
    filters = ((Q(1, 2), 1, Q(1, 8)), (1, Q(1, 4), Q(1, 2)))
    energies = tuple(sum(Q(x)*b for x, b in zip(power, row, strict=True)) for row in filters)
    check("SA-E03 one-sided power, bands and zero-frame floors",
          (power, energies, tuple(max(Q(1, 16), 0) for _ in filters)),
          ((0, 16, 0), (16, 4), (Q(1, 16), Q(1, 16))))
    print("SA-E03 log bands and zero floor:", tuple(log(x) for x in (*energies, Q(1, 16))))

    check("SA-E04 folding ordinary, all-blank, and repeated labels",
          (collapse("aa_abb_b"), collapse("__"), collapse("a_a")), ("aabb", "", "aa"))
    shortest = next(n for n in range(1, 9)
                    if any(collapse(x) == "aaabb" for x in product("_ab", repeat=n)))
    check("SA-E05 shortest length and explicit path",
          (shortest, len("a_a_ab_b"), collapse("a_a_ab_b")), (8, 8, "aaabb"))

    frames2 = [{BLANK: Q(3, 5), "a": Q(2, 5)}] * 2
    scores = defaultdict(Q)
    for path, weight in path_weights(frames2):
        scores[collapse(path)] += weight
    greedy = "".join(max(p, key=p.get) for p in frames2)
    check("SA-E06 greedy path, output probabilities and sum",
          (greedy, dict(scores), sum(scores.values())), ("__", {"": Q(9, 25), "a": Q(16, 25)}, 1))

    ref = ["早上", "我", "乘车", "去", "学校"]
    hyp = ["早上", "坐车", "去", "新", "学校"]
    operations = list(zip(["早上", "我", "乘车", "去", None, "学校"],
                          ["早上", None, "坐车", "去", "新", "学校"], strict=True))
    assert [a for a, _ in operations if a is not None] == ref
    assert [b for _, b in operations if b is not None] == hyp
    sdi = (sum(a is not None and b is not None and a != b for a, b in operations),
           sum(b is None for a, b in operations),
           sum(a is None for a, b in operations))
    distance = edit_distance(ref, hyp)
    check("SA-E07 distance, S/D/I and WER",
          (distance, sdi, Q(distance, len(ref))), (3, (1, 1, 1), Q(3, 5)))

    counts = ((9, 90), (2, 10))
    rates = tuple(Q(edits, words) for edits, words in counts)
    check("SA-E08 grouped WER, word-weighted and equally weighted",
          (rates, Q(sum(x[0] for x in counts), sum(x[1] for x in counts)),
           sum(rates)/len(rates)), ((Q(1, 10), Q(1, 5)), Q(11, 100), Q(3, 20)))

    samples = 140 * 240
    duration = Q(samples, 24000)
    check("SA-E09 samples, duration, and real-time factor",
          (samples, duration, Q("0.56")/duration), (33600, Q(7, 5), Q(2, 5)))

    a = (4, 2, 4, 3, 5, 4)
    b = (4, 3, 3, 4, 4, 5)
    paired = tuple(y-x for x, y in zip(a, b, strict=True))
    check("SA-E10 MOS, paired differences and paired mean",
          (Q(sum(a), len(a)), Q(sum(b), len(b)), paired, Q(sum(paired), len(paired))),
          (Q(11, 3), Q(23, 6), (0, 1, -1, 1, -1, 1), Q(1, 6)))

    truth = ({"bell", "door"}, {"bell"}, set())
    scores = [{"bell": Q(bell), "door": Q(door)}
              for bell, door in ((".70", ".60"), (".80", ".55"), (".51", ".20"))]
    result = tuple(evaluate_labels(truth, scores, Q(t)) for t in (".50", ".60", ".75"))
    check("SA-E11 threshold confusion counts and micro-F1", result,
          (((3, 2, 0), Q(3, 4)), ((3, 0, 0), 1), ((1, 0, 2), Q(1, 2))))

    splits = (["R1a", "R1b", "R2a", "R3a"], ["R2b", "R4a"], ["R1c", "R4b", "R5a"])
    all_segments = {item for split in splits for item in split}
    by_group = [sorted(item for item in all_segments if item[:-1] in groups)
                for groups in ({"R1", "R2", "R3"}, {"R4"}, {"R5"})]
    check("SA-E12 before overlap, after counts and after overlap",
          (groups_overlap(splits), tuple(map(len, by_group)), groups_overlap(by_group)),
          ((("R2",), ("R1",), ("R4",)), (6, 2, 1), ((), (), ())))


if __name__ == "__main__":
    main()
