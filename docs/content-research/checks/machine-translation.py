"""Recompute the machine-translation lesson and MT-E01–MT-E12 without dependencies."""

from collections import Counter
from fractions import Fraction as F
from math import exp, isclose, log, prod


EOS = "<eos>"


def check(label, value, expected):
    assert value == expected, (label, value, expected)
    print(f"{label}: {value}")


def check_close(label, value, expected):
    assert isclose(value, expected, rel_tol=0, abs_tol=1e-12), (label, value, expected)
    print(f"{label}: {value:.12f}")


def two_word_tree(initial, continuations):
    tree = {(): initial}
    for first, row in continuations.items():
        tree[first,] = row
        for second, _ in row:
            tree[first, second] = ((EOS, F(1)),)
    for row in tree.values():
        assert sum(probability for _, probability in row) == 1
    return tree


def beam(tree, width, max_steps):
    live, completed = [((), F(1))], []
    for _ in range(max_steps):
        candidates = [
            (prefix + (token,), probability * conditional)
            for prefix, probability in live
            for token, conditional in tree.get(prefix, ())
            if conditional > 0
        ]
        candidates.sort(key=lambda item: (-item[1], item[0]))
        live = []
        for prefix, probability in candidates[:width]:
            if prefix[-1] == EOS:
                completed.append((prefix, probability))
            else:
                live.append((prefix, probability))
        if not live:
            break
    return sorted(completed, key=lambda item: (-item[1], item[0]))


def enumerate_complete(tree, max_steps, prefix=(), probability=F(1)):
    if prefix and prefix[-1] == EOS:
        return [(prefix, probability)]
    if len(prefix) == max_steps:
        return []
    return [
        result
        for token, conditional in tree.get(prefix, ())
        if conditional > 0
        for result in enumerate_complete(tree, max_steps, prefix + (token,),
                                         probability * conditional)
    ]


def ngram_counts(tokens, order):
    return Counter(tuple(tokens[start:start + order]) for start in range(len(tokens) - order + 1))


def clipped_overlap(candidate, references, order):
    candidate_counts = ngram_counts(candidate, order)
    maximum_reference_counts = Counter()
    for reference in references:
        maximum_reference_counts |= ngram_counts(reference, order)
    clipped_counts = candidate_counts & maximum_reference_counts
    return sum(clipped_counts.values()), sum(candidate_counts.values())


def effective_reference_length(candidate, references):
    lengths = (len(reference) for reference in references)
    return min(lengths, key=lambda length: (abs(len(candidate) - length), length))


def corpus_bleu(token_pairs, orders=2):
    token_pairs = list(token_pairs)
    c = sum(len(candidate) for candidate, _ in token_pairs)
    r = sum(effective_reference_length(candidate, refs) for candidate, refs in token_pairs)
    precision = []
    for order in range(1, orders + 1):
        counts = [clipped_overlap(candidate, refs, order) for candidate, refs in token_pairs]
        clipped, total = (sum(column) for column in zip(*counts))
        precision.append(F(clipped, total))
    penalty = min(1.0, exp(1 - r / c))
    score = penalty * exp(sum(log(item) for item in precision) / orders) if all(precision) else 0
    return c, r, precision, penalty, score


def sentence_pair(candidate, reference):
    return candidate.split(), [reference.split()]


def main():
    fixture = two_word_tree(
        (("mist", F(3, 5)), ("fog", F(2, 5))),
        {"mist": (("fades", F(11, 20)), ("stays", F(9, 20))),
         "fog": (("lifts", F(9, 10)), ("rests", F(1, 10)))},
    )
    exhaustive = dict(enumerate_complete(fixture, 3))
    check("lesson exhaustive leaves", exhaustive,
          {("mist", "fades", EOS): F(33, 100), ("mist", "stays", EOS): F(27, 100),
           ("fog", "lifts", EOS): F(36, 100), ("fog", "rests", EOS): F(4, 100)})
    check("lesson sum of leaf probabilities", sum(exhaustive.values()), 1)
    check("lesson greedy, beam-2 and exhaustive best",
          (beam(fixture, 1, 3)[0], beam(fixture, 2, 3)[0], max(exhaustive.values())),
          ((("mist", "fades", EOS), F(33, 100)), (("fog", "lifts", EOS), F(36, 100)), F(36, 100)))

    probabilities = (F(4, 5), F(3, 4), F(9, 10))
    sequence_probability = prod(probabilities)
    check("MT-E01 gold sequence probability", sequence_probability, F(27, 50))
    check_close("MT-E01 total NLL", -log(sequence_probability), 0.616186139423817)
    check_close("MT-E01 mean NLL", -log(sequence_probability) / 3, 0.205395379807939)

    rows = ((F(1, 2), F(3, 4), F(1, 100)), (F(4, 5), F(1, 2), F(1, 4)))
    masks = ((True, True, False), (True, True, True))
    included = [probability for row, mask in zip(rows, masks)
                for probability, keep in zip(row, mask) if keep]
    altered = ((F(1, 2), F(3, 4), F(9, 10)), rows[1])
    included_after_pad_change = [probability for row, mask in zip(altered, masks)
                                 for probability, keep in zip(row, mask) if keep]
    check("MT-E02 valid count, product, pad invariance",
          (len(included), prod(included), included == included_after_pad_change), (5, F(3, 80), True))
    masked_nll = -sum(log(probability) for probability in included)
    check_close("MT-E02 total NLL", masked_nll, 3.283414346005772)
    check_close("MT-E02 mean NLL", masked_nll / len(included), 0.6566828692011544)

    values = (2, 5, 8, 50)
    attention_rows = ((F(3, 4), F(1, 4), 0, 0), (0, F(1, 3), F(2, 3), 0))
    contexts = [sum(weight * value for weight, value in zip(row, values))
                for row in attention_rows]
    maximum_locations = [row.index(max(row)) + 1 for row in attention_rows]
    check("MT-E03 normalization, contexts, strongest source locations",
          ([sum(row) for row in attention_rows], contexts, maximum_locations),
          ([1, 1], [F(11, 4), 7], [1, 3]))

    early = {(): (("pale", F(3, 4)), ("calm", F(1, 4))),
             ("pale",): ((EOS, F(1, 5)), ("light", F(4, 5))),
             ("calm",): ((EOS, F(1)),), ("pale", "light"): ((EOS, F(1)),)}
    completed = dict(enumerate_complete(early, 3))
    check("MT-E04 complete candidate probabilities", completed,
          {("pale", EOS): F(3, 20), ("pale", "light", EOS): F(3, 5),
           ("calm", EOS): F(1, 4)})
    upper = dict(early[()])["pale"]
    first_finished = completed["calm", EOS]
    check("MT-E04 bound, premature stop, sum and optimum", (upper, first_finished >= upper,
          sum(completed.values()), max(completed.values())), (F(3, 4), False, 1, F(3, 5)))

    probability_a, probability_b = F(1, 5), F(1, 8)
    score_a, score_b = log(probability_a) / 2, log(probability_b) / 3
    check("MT-E05 raw and normalized ranking", (probability_a > probability_b, score_b > score_a),
          (True, True))
    check_close("MT-E05 normalized A", score_a, -0.8047189562170501)
    check_close("MT-E05 normalized B", score_b, -0.6931471805599453)
    extension_start = F(1, 4)
    extension_end = extension_start * 1 * 1
    check("MT-E05 extension raw and normalized change",
          (extension_end == extension_start, log(extension_end) / 3 > log(extension_start)),
          (True, True))

    colors = two_word_tree(
        (("red", F(11, 20)), ("gray", F(9, 20))),
        {"red": (("dawn", F(6, 11)), ("rain", F(5, 11))),
         "gray": (("dawn", F(1, 9)), ("sky", F(8, 9)))},
    )
    entire = dict(enumerate_complete(colors, 3))
    check("MT-E06 exhaustive translation leaves", entire,
          {("red", "dawn", EOS): F(6, 20), ("red", "rain", EOS): F(5, 20),
           ("gray", "dawn", EOS): F(1, 20), ("gray", "sky", EOS): F(8, 20)})
    one, two = beam(colors, 1, 3)[0], beam(colors, 2, 3)[0]
    assert all(path[-1] == EOS and path.count(EOS) == 1 for path, _ in (one, two))
    check("MT-E06 beam winners", (one, two),
          ((("red", "dawn", EOS), F(3, 10)), (("gray", "sky", EOS), F(2, 5))))

    candidate = "blue blue blue kite".split()
    references = ["blue kite rises".split(), "blue blue kite slowly drifts".split()]
    check("MT-E07 clipped count pairs and effective length",
          ([clipped_overlap(candidate, references, order) for order in (1, 2)],
           effective_reference_length(candidate, references)), ([(3, 4), (2, 3)], 3))

    c, r, precision, penalty, bleu = corpus_bleu([sentence_pair(
        "we carry red box", "we carry the red box"
    )])
    check("MT-E08 candidate/reference lengths and precision", (c, r, precision), (4, 5, [1, F(2, 3)]))
    check_close("MT-E08 brevity penalty", penalty, 0.7788007830714049)
    check_close("MT-E08 BLEU-2 score", bleu, 0.6358881766016378)

    token_pairs = [sentence_pair("warm day", "warm day"),
                   sentence_pair("small owl under roof", "small bird under the roof")]
    c, r, precision, _, bleu = corpus_bleu(token_pairs)
    sentence_scores = [corpus_bleu([pair])[-1] for pair in token_pairs]
    check("MT-E09 lengths, precisions, sentence scores and average",
          (c, r, precision, sentence_scores, sum(sentence_scores) / 2),
          (6, 7, [F(5, 6), F(1, 4)], [1, 0], F(1, 2)))
    check_close("MT-E09 corpus score", bleu, 0.386364279365393)

    reference = "she did not mail the blue parcel on tuesday"
    candidates = ("she did mail the blue parcel on tuesday",
                  "on tuesday she did not send the blue package")
    observed = [clipped_overlap(candidate.split(), [reference.split()], 1)
                for candidate in candidates]
    check("MT-E10 unigram count pairs and negation present",
          (observed, ["not" in candidate.split() for candidate in candidates]),
          ([(8, 8), (7, 9)], [False, True]))

    short_count, long_count = 6, 4
    rates = [(F(short, short_count), F(long, long_count),
              F(short + long, short_count + long_count)) for short, long in ((5, 2), (4, 4))]
    check("MT-E11 stratified and overall rates, difference",
          (rates, rates[1][2] - rates[0][2]),
          ([(F(5, 6), F(1, 2), F(7, 10)), (F(2, 3), 1, F(4, 5))], F(1, 10)))

    old_train, old_test = ("a1", "b1", "c1"), ("a3", "b2")
    group = {item: value for value, pieces in (("A", ("a1", "a2", "a3")),
             ("B", ("b1", "b2")), ("C", ("c1",))) for item in pieces}
    old_train_sources = {group[item] for item in old_train}
    leaked = sum(group[item] in old_train_sources for item in old_test)
    grouped_parts = [tuple(item for item, owner in group.items() if owner == source)
                     for source in ("A", "B", "C")]
    source_sets = [{group[item] for item in part} for part in grouped_parts]
    assert not (source_sets[0] & source_sets[1] or source_sets[0] & source_sets[2]
                or source_sets[1] & source_sets[2])
    check("MT-E12 leaked samples, old test size, grouped split counts",
          (leaked, len(old_test), list(map(len, grouped_parts))), (2, 2, [3, 2, 1]))


if __name__ == "__main__":
    main()
