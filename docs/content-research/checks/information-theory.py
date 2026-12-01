"""Reproduce the finite information-theory examples using Python's standard library."""

from fractions import Fraction
from heapq import heapify, heappop, heappush
from itertools import count, product
from math import ceil, fsum, inf, isclose, log, log2


def entropy(probabilities, logarithm=log2):
    return -fsum(p * logarithm(p) for p in probabilities if p)


def divergence(source, model, logarithm=log2):
    terms = []
    for p, q in zip(source, model, strict=True):
        if not p:
            continue
        if not q:
            return inf
        terms.append(p * logarithm(p / q))
    return fsum(terms)


def cross_entropy(source, model, logarithm=log2):
    terms = []
    for p, q in zip(source, model, strict=True):
        if not p:
            continue
        if not q:
            return inf
        terms.append(-p * logarithm(q))
    return fsum(terms)


def joint_stats(joint):
    rows = tuple(map(sum, joint))
    columns = tuple(sum(column) for column in zip(*joint, strict=True))
    flat = tuple(value for row in joint for value in row)
    independent = tuple(row * column for row, column in product(rows, columns))
    conditional_y = fsum(weight * entropy(value / weight for value in row)
                         for weight, row in zip(rows, joint, strict=True) if weight)
    return rows, columns, entropy(flat), conditional_y, divergence(flat, independent)


def binary_entropy(p):
    return entropy((p, 1 - p))


def prefix_free(words):
    assert all(set(word) <= {"0", "1"} for word in words)
    return all(not other.startswith(word) for i, word in enumerate(words)
               for j, other in enumerate(words) if i != j)


def kraft(lengths):
    return sum(Fraction(1, 2 ** length) for length in lengths)


def mean_length(probabilities, lengths):
    return sum(p * length for p, length in zip(probabilities, lengths, strict=True))


def huffman(probabilities, alphabet):
    serial = count()
    queue = [(p, next(serial), symbol) for p, symbol in zip(probabilities, alphabet, strict=True) if p]
    heapify(queue)
    merges = []
    while len(queue) > 1:
        left_probability, _, left = heappop(queue)
        right_probability, _, right = heappop(queue)
        combined = left_probability + right_probability
        merges.append(combined)
        heappush(queue, (combined, next(serial), (left, right)))
    codes = {}

    def add_codes(node, code):
        if isinstance(node, str):
            codes[node] = code
        else:
            left, right = node
            add_codes(left, code + "0")
            add_codes(right, code + "1")

    add_codes(queue[0][2], "")
    return codes, merges


def encode(message, codes):
    return "".join(codes[symbol] for symbol in message)


def decode(bits, codes):
    inverse = {word: symbol for symbol, word in codes.items()}
    pending = ""
    result = []
    for bit in bits:
        if bit not in "01":
            raise ValueError("nonbinary bit stream")
        pending += bit
        if pending in inverse:
            result.append(inverse[pending])
            pending = ""
        elif not any(word.startswith(pending) for word in inverse):
            raise ValueError("bit stream has no matching prefix")
    if pending:
        raise ValueError("bit stream ended midway through a codeword")
    return tuple(result)


def check_code_gap(probabilities, codes):
    assert prefix_free(tuple(codes))
    lengths = tuple(map(len, codes))
    total_kraft = kraft(lengths)
    model = tuple(Fraction(1, 2 ** length) / total_kraft for length in lengths)
    lower_gap = float(mean_length(probabilities, lengths)) - entropy(probabilities)
    assert sum(model) == 1 and total_kraft <= 1
    assert isclose(lower_gap, divergence(probabilities, model) - log2(total_kraft), abs_tol=1e-12)
    return total_kraft, lower_gap


def check_lesson():
    probabilities = (Fraction(1, 2), Fraction(1, 3), Fraction(1, 6))
    words = ("0", "10", "11")
    assert mean_length(probabilities, (1, 2, 2)) == Fraction(3, 2)
    total_kraft, gap = check_code_gap(probabilities, words)
    assert total_kraft == 1
    measured_entropy = entropy(probabilities)
    assert isclose(measured_entropy, Fraction(2, 3) + log2(3) / 2)
    assert round(measured_entropy, 6) == 1.459148
    model = (Fraction(1, 2), Fraction(1, 4), Fraction(1, 4))
    assert isclose(divergence(probabilities, model), Fraction(5, 6) - log2(3) / 2)
    assert round(gap, 6) == 0.040852
    assert isclose(entropy(probabilities, log), measured_entropy * log(2))
    assert isclose(divergence(probabilities, model, log), gap * log(2))
    assert check_code_gap(model, words) == (1, 0)
    assert check_code_gap(probabilities, ("00", "01", "10"))[0] == Fraction(3, 4)
    print(f"lesson: K=1, L=3/2, H={measured_entropy:.6f}, gap={gap:.6f}; incomplete code also checked")


def check_exercises():
    probabilities = tuple(Fraction(1, denominator) for denominator in (2, 8, 8, 8, 16, 16)) + (0,)
    assert sum(probabilities) == 1
    assert [-log2(p) for p in probabilities if p] == [1, 3, 3, 3, 4, 4]
    assert entropy(probabilities) == entropy(probabilities[:-1]) == Fraction(17, 8)
    assert isclose(entropy(probabilities, log), Fraction(17, 8) * log(2))
    print("IT-E01: self-information 1,3,3,3,4,4; H=17/8 bits, (17/8) ln 2 nats")

    p = (Fraction(1, 2), Fraction(1, 2), 0)
    q = (Fraction(1, 2), 0, Fraction(1, 2))
    r = (Fraction(1, 2), Fraction(1, 4), Fraction(1, 4))
    assert (divergence(p, q), divergence(p, r), divergence(r, p), divergence(p, p)) == (inf, 0.5, inf, 0)
    assert cross_entropy(p, q) == inf and cross_entropy(p, r) == 1.5
    print("IT-E02: KL values infinity, 1/2, infinity, 0")

    high, low = Fraction(5, 12), Fraction(1, 12)
    rows, columns, joint_entropy, conditional_y, info = joint_stats(((high, low), (low, high)))
    assert rows == columns == (Fraction(1, 2), Fraction(1, 2))
    assert isclose(conditional_y, binary_entropy(Fraction(1, 6)))
    exact_info = Fraction(5, 6) * log2(Fraction(5, 3)) + Fraction(1, 6) * log2(Fraction(1, 3))
    assert isclose(info, 1 - conditional_y) and isclose(info, 2 - joint_entropy) and isclose(info, exact_info)
    print(f"IT-E03: conditional entropy {conditional_y:.6f} and I={info:.6f} by both routes")

    p = (Fraction(1, 4), Fraction(1, 2), Fraction(1, 4))
    x = (-2, 0, 2)
    weighted_x = sum(weight * value for weight, value in zip(p, x, strict=True))
    weighted_y = sum(weight * value ** 2 for weight, value in zip(p, x, strict=True))
    weighted_xy = sum(weight * value ** 3 for weight, value in zip(p, x, strict=True))
    assert weighted_x == weighted_xy == 0 and weighted_xy - weighted_x * weighted_y == 0
    joint = tuple((mass, 0) if value == 0 else (0, mass) for value, mass in zip(x, p, strict=True))
    _, columns, _, conditional_y, info = joint_stats(joint)
    assert columns == (Fraction(1, 2), Fraction(1, 2)) and conditional_y == 0 and info == 1
    print("IT-E04: covariance 0, mutual information 1 bit")

    joint = ((Fraction(1, 2), 0), (Fraction(1, 8), Fraction(3, 8)), (0, 0))
    rows, _, h, conditional_y, _ = joint_stats(joint)
    assert entropy(rows) == 1 and isclose(conditional_y, binary_entropy(Fraction(1, 4)) / 2)
    assert isclose(h, entropy(rows) + conditional_y)
    assert isclose(h, Fraction(1, 2) + Fraction(3, 8) + Fraction(3, 8) * log2(Fraction(8, 3)))
    print(f"IT-E05: H(X)=1, conditional {conditional_y:.6f}, joint {h:.6f}; zero row skipped")

    half = Fraction(1, 2)
    for distortion, expected in ((0, 1), (Fraction(1, 5), Fraction(13, 5) - log2(5)), (half, 0)):
        joint = ((half * (1 - distortion), half * distortion), (half * distortion, half * (1 - distortion)))
        _, _, _, _, info = joint_stats(joint)
        assert joint[0][1] + joint[1][0] == distortion
        assert isclose(info, expected, abs_tol=1e-12)
        for e0, e1 in product((Fraction(i, 20) for i in range(21)), repeat=2):
            if (e0 + e1) / 2 <= distortion:
                trial = ((half * (1 - e0), half * e0), (half * e1, half * (1 - e1)))
                assert joint_stats(trial)[4] >= info - 1e-12
    assert round(Fraction(13, 5) - log2(5), 6) == 0.278072
    print("IT-E06: R(0)=1, R(1/5)=0.278072, R(1/2)=0; finite grid cross-check passed")

    codes_a = dict(zip("ABC", ("0", "01", "10"), strict=True))
    codes_b = dict(zip("ABC", ("0", "10", "11"), strict=True))
    assert kraft(map(len, codes_a.values())) == kraft(map(len, codes_b.values())) == 1
    assert not prefix_free(tuple(codes_a.values())) and prefix_free(tuple(codes_b.values()))
    assert encode("BA", codes_a) == encode("AC", codes_a) == "010"
    assert decode("01011", codes_b) == tuple("ABC")
    print("IT-E07: both K=1; ambiguous BA/AC vs correct ABC decode")

    p = tuple(Fraction(weight, 16) for weight in (7, 5, 3, 1))
    codes, merges = huffman(p, "ABCD")
    lengths = tuple(len(codes[s]) for s in "ABCD")
    assert merges == [Fraction(4, 16), Fraction(9, 16), 1] and lengths == (1, 2, 3, 3)
    assert mean_length(p, lengths) == Fraction(29, 16)
    assert mean_length(p, tuple(map(len, ("0", "10", "110", "111")))) == Fraction(29, 16)
    rounded_lengths = tuple(ceil(-log2(weight)) for weight in p)
    assert rounded_lengths == (2, 2, 3, 4) and kraft(rounded_lengths) == Fraction(11, 16)
    assert mean_length(p, rounded_lengths) == Fraction(37, 16)
    print("IT-E08: Huffman L=29/16 vs rounded L=37/16, rounded K=11/16")

    p = (Fraction(7, 8), Fraction(1, 8))
    pairs = tuple(a * b for a, b in product(p, repeat=2))
    assert pairs == tuple(Fraction(weight, 64) for weight in (49, 7, 7, 1))
    pair_alphabet = ("00", "01", "10", "11")
    codes, merges = huffman(pairs, pair_alphabet)
    assert sorted(map(len, codes.values())) == [1, 2, 3, 3]
    assert merges == [Fraction(8, 64), Fraction(15, 64), 1]
    per_pair = mean_length(pairs, tuple(len(codes[s]) for s in pair_alphabet))
    assert per_pair == Fraction(87, 64) and per_pair / 2 == Fraction(87, 128)
    assert isclose(entropy(pairs), 2 * entropy(p)) and entropy(p) < per_pair / 2 < 1
    print("IT-E09: pair L=87/64 and source-symbol L=87/128")

    xy = ((Fraction(1, 4), Fraction(1, 4), 0, 0), (0, 0, Fraction(1, 4), Fraction(1, 4)))
    xz = tuple((row[0] + row[2], row[1] + row[3]) for row in xy)
    assert joint_stats(xy)[4] == 1 and joint_stats(xz)[4] == 0
    print("IT-E10: I(X;Y)=1 bit, I(X;Z)=0 bits")

    p = (Fraction(3, 4), Fraction(1, 4))
    q = (Fraction(1, 2), Fraction(1, 2))
    assert cross_entropy(p, q) == 1 and cross_entropy(p, p) == binary_entropy(Fraction(1, 4))
    assert isclose(divergence(p, q), 1 - entropy(p)) and divergence(p, p) == 0
    assert isclose(cross_entropy(p, q, log), log(2))
    print("IT-E11: cross-entropy 1 bit or ln 2 nats; correctly specified model has zero KL")

    epsilon = Fraction(1, 8)
    capacity = Fraction(7, 8) * log2(7) - 2
    for weight in (Fraction(i, 32) for i in range(33)):
        joint = ((weight * (1 - epsilon), weight * epsilon),
                 ((1 - weight) * epsilon, (1 - weight) * (1 - epsilon)))
        _, _, _, conditional_y, info = joint_stats(joint)
        assert isclose(conditional_y, binary_entropy(epsilon)) and info <= capacity + 1e-12
        if weight == half:
            assert isclose(info, capacity)
        if weight in (0, 1):
            assert info == 0
    assert round(capacity, 6) == 0.456436
    print("IT-E12: BSC capacity 0.456436 bits/use at uniform input; constant input 0")


def check_project():
    alphabet = "ABCD"
    for p, expected_length in (([Fraction(1, 4)] * 4, 2),
                               (tuple(Fraction(w, 16) for w in (7, 5, 3, 1)), Fraction(29, 16))):
        codes, _ = huffman(p, alphabet)
        ordered_words = tuple(codes[symbol] for symbol in alphabet)
        total_kraft, gap = check_code_gap(p, ordered_words)
        assert total_kraft == 1 and mean_length(p, tuple(map(len, ordered_words))) == expected_length
        num_cases = 0
        for length in range(5):
            for message in product(alphabet, repeat=length):
                assert decode(encode(message, codes), codes) == message
                num_cases += 1
        assert num_cases == 341
        try:
            encode("E", codes)
        except KeyError:
            pass
        else:
            raise AssertionError("unknown symbol must fail")
        try:
            decode(max(codes.values(), key=len)[:-1], codes)
        except ValueError:
            pass
        else:
            raise AssertionError("partial codeword must fail")
        print(f"project: L={expected_length}, K={total_kraft}, H={entropy(p):.6f}, gap={gap:.6f}, {num_cases} round trips")


if __name__ == "__main__":
    check_lesson()
    check_exercises()
    check_project()
    print("PASS: information-theory")
