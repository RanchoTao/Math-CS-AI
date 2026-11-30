"""Reproduce the lesson, exercises, and scoring project without external packages."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import exp, fsum, isclose, log, log2, log1p, prod


def apply_merge(symbols, pair):
    merged = []
    position = 0
    while position < len(symbols):
        if tuple(symbols[position:position + 2]) == pair:
            merged.append("".join(pair))
            position += 2
        else:
            merged.append(symbols[position])
            position += 1
    return merged


def counts_of_pairs(segments):
    return Counter(pair for segment in segments for pair in zip(segment, segment[1:]))


def probability_metrics(probabilities, mask):
    targets = [p for p, score in zip(probabilities, mask, strict=True) if score]
    if not targets or any(not 0 < p <= 1 for p in targets):
        raise ValueError("need valid probabilities on at least one scored position")
    return len(targets), prod(targets), -fsum(log(p) for p in targets)


def masked_nll(logits, labels, mask):
    losses = []
    for row, label, score in zip(logits, labels, mask, strict=True):
        if not score:
            continue
        if not 0 <= label < len(row):
            raise ValueError("scored label is outside the vocabulary")
        maximum = max(row)
        loss = maximum - row[label] + log(fsum(exp(value - maximum) for value in row))
        losses.append(loss)
    if not losses:
        raise ValueError("there are no scored targets")
    total = fsum(losses)
    return total, total / len(losses)


def permitted_keys(input_tokens, row):
    return tuple(j for j in range(row + 1) if input_tokens[j] != "PAD")


def masked_context(input_tokens, row):
    return tuple(input_tokens[j] for j in permitted_keys(input_tokens, row))


def bigram_table():
    return {
        "BOS": {"A": Fraction(3, 4), "B": Fraction(1, 4)},
        "A": {"A": Fraction(2, 3), "B": Fraction(1, 3)},
        "B": {"A": Fraction(1, 5), "B": Fraction(4, 5)},
    }


def check_lesson():
    raw = ["BOS", "P", "A", "B", "EOS", "PAD"]
    assert raw[:-1] == ["BOS", "P", "A", "B", "EOS"]
    assert raw[1:] == ["P", "A", "B", "EOS", "PAD"]
    probabilities = [Fraction(1, denominator) for denominator in (3, 2, 4, 2, 8)]
    mask = [label not in ("P", "PAD") for label in raw[1:]]
    assert mask == [False, True, True, True, False]
    count, probability, total = probability_metrics(probabilities, mask)
    assert count == 3 and probability == Fraction(1, 16)
    assert isclose(total, 4 * log(2)) and isclose(total / count, (4 / 3) * log(2))
    ppl = exp(total / count)
    assert isclose(ppl ** 3, 16) and round(ppl, 6) == 2.519842
    probabilities[-1] = Fraction(99, 100)
    assert probability_metrics(probabilities, mask) == (count, probability, total)
    print(f"lesson: mask {mask}; product {probability}; PPL={ppl:.6f}")


def check_exercises():
    segments = [list(word) for word in ("cab", "cab", "car", "bar")]
    pairs = counts_of_pairs(segments)
    assert pairs == {("c", "a"): 3, ("a", "b"): 2, ("a", "r"): 2, ("b", "a"): 1}
    first = pairs.most_common(1)[0][0]
    segments = [apply_merge(segment, first) for segment in segments]
    assert segments == [["ca", "b"], ["ca", "b"], ["ca", "r"], ["b", "a", "r"]]
    pairs = counts_of_pairs(segments)
    assert pairs == {("ca", "b"): 2, ("ca", "r"): 1, ("a", "r"): 1, ("b", "a"): 1}
    second = pairs.most_common(1)[0][0]
    encoded = apply_merge(list("cabca"), first)
    assert encoded == ["ca", "b", "ca"] and apply_merge(encoded, second) == ["cab", "ca"]
    print("LLM-E01: merges c+a, ca+b; cabca -> [cab, ca]")

    raw = ["BOS", "S", "A", "B", "EOS", "PAD"]
    probabilities = [Fraction(1, denominator) for denominator in (2, 4, 8, 2, 16)]
    for ignored, count, bits, target_ppl in (({"PAD"}, 4, 7, 3.363586), ({"S", "PAD"}, 3, 6, 4)):
        mask = [label not in ignored for label in raw[1:]]
        matched, joint, nll = probability_metrics(probabilities, mask)
        assert matched == count and joint == Fraction(1, 2 ** bits)
        assert isclose(nll, bits * log(2)) and round(exp(nll / count), 6) == target_ppl
    print("LLM-E02: (tokens, bits, PPL) = (4, 7, 3.363586) and (3, 6, 4)")

    raw = ["BOS", "Q", "A", "EOS", "PAD", "PAD"]
    inputs, labels = raw[:-1], raw[1:]
    assert labels == ["Q", "A", "EOS", "PAD", "PAD"]
    assert [label in ("A", "EOS") for label in labels] == [False, True, True, False, False]
    assert permitted_keys(inputs, 1) == (0, 1) and permitted_keys(inputs, 2) == (0, 1, 2)
    changed = ["BOS", "Q", "B", "END", "PAD"]
    assert masked_context(changed, 1) == masked_context(inputs, 1) == ("BOS", "Q")
    assert masked_context(changed, 2) != masked_context(inputs, 2)
    print("LLM-E03: answer rows read (0,1) and (0,1,2); changing future leaves row 1 context fixed")

    transitions = bigram_table()
    joints = {first + second: transitions["BOS"][first] * transitions[first][second]
              for first, second in product("AB", repeat=2)}
    assert list(joints.values()) == [Fraction(1, 2), Fraction(1, 4), Fraction(1, 20), Fraction(1, 5)]
    assert sum(joints.values()) == 1 and joints["AB"] + joints["BB"] == Fraction(9, 20)
    print("LLM-E04: AA 1/2, AB 1/4, BA 1/20, BB 1/5; marginal for second B 9/20")

    logits = [[1000, 1000], [-1001, -1000], [1000, 1002], [1, -1]]
    labels, mask = [0, 1, 0, 99], [True, True, True, False]
    total, average = masked_nll(logits, labels, mask)
    expected = log(2) + log1p(exp(-1)) + log1p(exp(2))
    assert isclose(total, expected, abs_tol=1e-12) and isclose(average, expected / 3, abs_tol=1e-12)
    assert round(total, 6) == 3.133337 and round(average, 6) == 1.044446
    changed = [[x + 10000 for x in row] for row in logits[:3]] + [[-1e10, 1e10]]
    assert masked_nll(changed, labels, mask) == (total, average)
    try:
        masked_nll(logits, labels, [False] * 4)
    except ValueError:
        pass
    else:
        raise AssertionError("empty score mask must be rejected")
    print(f"LLM-E05: total NLL={total:.6f}, mean={average:.6f}; shift and mask invariance verified")

    by_document = [[Fraction(1, 2)], [Fraction(1, 4)] * 3]
    document_bits = [-fsum(log2(p) for p in document) for document in by_document]
    document_ppl = [2 ** (bits / len(document)) for document, bits in zip(by_document, document_bits, strict=True)]
    assert document_bits == [1, 6] and document_ppl == [2, 4]
    assert sum(document_ppl) / 2 == 3
    corpus_ppl = 2 ** (sum(document_bits) / sum(map(len, by_document)))
    assert round(corpus_ppl, 6) == 3.363586
    raw_bits = -log2(Fraction(1, 16))
    assert 2 ** (raw_bits / 4) == 2 and 2 ** (raw_bits / 2) == 4 and raw_bits / 8 == 0.5
    print("LLM-E06: corpus PPL 3.363586 vs document-average 3; same 0.5 bits per byte with PPL 2 and 4")

    tokens = "ABC"
    prefix_prob = dict(zip(tokens, (Fraction(55, 100), Fraction(35, 100), Fraction(10, 100)), strict=True))
    conditional = {
        prefix: dict(zip(tokens, (Fraction(value, 100) for value in row), strict=True))
        for prefix, row in zip(tokens, ((40, 35, 25), (10, 80, 10), (10, 10, 80)), strict=True)
    }
    greedy_first = max(prefix_prob, key=prefix_prob.get)
    greedy_second = max(conditional[greedy_first], key=conditional[greedy_first].get)
    beam_prefixes = sorted(tokens, key=prefix_prob.get, reverse=True)[:2]
    all_joints = {a + b: prefix_prob[a] * conditional[a][b] for a, b in product(tokens, repeat=2)}
    beam_winner = max((a + b for a, b in product(beam_prefixes, tokens)), key=all_joints.get)
    assert greedy_first + greedy_second == "AA" and all_joints["AA"] == Fraction(22, 100)
    assert beam_winner == max(all_joints, key=all_joints.get) == "BB"
    assert all_joints["BB"] == Fraction(28, 100) and all_joints["CC"] == Fraction(8, 100)
    print("LLM-E07: greedy AA (0.22); beam width 2 and exhaustive BB (0.28)")

    logits = (log(4), log(2), 0)
    for temperature, exact, keep_exact, normalized_exact in (
        (1, (Fraction(4, 7), Fraction(2, 7), Fraction(1, 7)), [0, 1], (Fraction(2, 3), Fraction(1, 3), 0)),
        (0.5, (Fraction(16, 21), Fraction(4, 21), Fraction(1, 21)), [0], (1, 0, 0)),
    ):
        weights = tuple(exp(value / temperature) for value in logits)
        probabilities = tuple(weight / sum(weights) for weight in weights)
        assert all(isclose(p, q, abs_tol=1e-12) for p, q in zip(probabilities, exact, strict=True))
        order = sorted(range(len(probabilities)), key=lambda i: (-probabilities[i], i))
        retained = []
        accumulated = 0.0
        for i in order:
            retained.append(i)
            accumulated += probabilities[i]
            if accumulated >= 0.75:
                break
        normalized = tuple(p / accumulated if i in retained else 0 for i, p in enumerate(probabilities))
        assert retained == keep_exact
        assert all(isclose(p, q, abs_tol=1e-12) for p, q in zip(normalized, normalized_exact, strict=True))
    print("LLM-E08: T=1 retains A,B with (2/3,1/3,0); T=1/2 retains A only")

    def cache_size(length):
        layers, batch, heads, width, bytes_per_scalar = 4, 1, 4, 32, 2
        return 2 * layers * batch * heads * length * width * bytes_per_scalar

    assert cache_size(512) == 1_048_576 == 2 ** 20 and cache_size(513) - cache_size(512) == 2048
    print("LLM-E09: KV payload 1 MiB, 2048 bytes per added token")

    first = [1, 1, 0, 1, 0, 1, 1, 0]
    second = [1, 0, 1, 1, 0, 0, 1, 1]
    assert Fraction(sum(first), len(first)) == Fraction(sum(second), len(second)) == Fraction(5, 8)
    pairs = list(zip(first, second, strict=True))
    for outcome, expected_items in (((1, 0), [2, 6]), ((0, 1), [3, 8])):
        assert [i for i, pair in enumerate(pairs, start=1) if pair == outcome] == expected_items
    assert sum(a == b for a, b in pairs) == sum(a != b for a, b in pairs) == 4
    print("LLM-E10: both 5/8; A only items 2,6, B only 3,8; four changed")

    overlapping, other, overall = Fraction(46, 50), Fraction(28, 50), Fraction(46 + 28, 100)
    assert (overlapping, other, overall) == (Fraction(92, 100), Fraction(56, 100), Fraction(74, 100))
    assert overlapping - other == Fraction(36, 100)
    print("LLM-E11: overall 74%, suspicious 92%, other 56%; gap 36 percentage points")

    model_a = (6, 1)
    model_b = (2, 5)
    assert tuple(Fraction(value, 20) for value in model_a) == (Fraction(30, 100), Fraction(5, 100))
    assert tuple(Fraction(value, 20) for value in model_b) == (Fraction(10, 100), Fraction(25, 100))
    assert sum(model_a) == sum(model_b) == 7
    print("LLM-E12: error rates (30%,5%) vs (10%,25%); seven errors each")


def check_project():
    model = bigram_table()
    score_factors = []
    rows = []
    for prefix, completion in (("A", ("B",)), ("B", ("B", "A"))):
        raw = ["BOS", prefix, *completion, "PAD"]
        inputs, labels = raw[:-1], raw[1:]
        for index, label in enumerate(labels):
            context = masked_context(inputs, index)
            score = 1 <= index <= len(completion)
            target_probability = model[context[-1]][label] if score else None
            rows.append((context, label, score, target_probability))
            if score:
                score_factors.append(target_probability)
                changed_future = inputs[:index + 1] + ["PERTURBED"] * (len(inputs) - index - 1)
                assert model[masked_context(changed_future, index)[-1]] == model[context[-1]]
    assert score_factors == [Fraction(1, 3), Fraction(4, 5), Fraction(1, 5)]
    actual_nll = -fsum(log(p) for p in score_factors)
    assert prod(score_factors) == Fraction(4, 75)
    assert len(score_factors) == 3 and isclose(exp(actual_nll / 3), (75 / 4) ** (1 / 3))
    tail = [Fraction(1, 3), Fraction(4, 5), Fraction(1, 5), Fraction(1, 2)]
    mask = [True, True, True, False]
    first_pass = probability_metrics(tail, mask)
    tail[-1] = Fraction(1, 10)
    assert first_pass == probability_metrics(tail, mask)
    assert sum(score for _, _, score, _ in rows) == 3
    print(f"project: 3 scored targets, joint 4/75, PPL={exp(actual_nll / 3):.6f}; tail and causality checks passed")


if __name__ == "__main__":
    check_lesson()
    check_exercises()
    check_project()
    print("PASS: large-language-models")
