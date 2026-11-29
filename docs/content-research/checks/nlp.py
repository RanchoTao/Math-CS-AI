"""Reproduce the NLP path probabilities, strict spans and held-out metrics."""

from fractions import Fraction as Q
from itertools import product
from math import log2, prod
from statistics import mean


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError(f'{label}: expected {expected!r}, got {actual!r}')
    print(f'{label}: {actual}')


def viterbi(initial, transitions, emissions, observed):
    states = sorted(initial)
    scores = {state: initial[state] * emissions[state][observed[0]] for state in states}
    columns = [scores]
    predecessors = []
    for token in observed[1:]:
        winners = {}
        next_scores = {}
        for target in states:
            before = max(states, key=lambda state: scores[state] * transitions[state][target])
            winners[target] = before
            next_scores[target] = scores[before] * transitions[before][target] * emissions[target][token]
        predecessors.append(winners)
        scores = next_scores
        columns.append(scores)
    best = max(states, key=scores.__getitem__)
    reverse_path = [best]
    for row in reversed(predecessors):
        reverse_path.append(row[reverse_path[-1]])
    return tuple(reversed(reverse_path)), scores[best], columns, predecessors


def path_probability(path, initial, transitions, emissions, observed):
    emissions_part = prod(emissions[state][token] for state, token in zip(path, observed, strict=True))
    transition_part = prod(transitions[earlier][later] for earlier, later in zip(path, path[1:]))
    return initial[path[0]] * emissions_part * transition_part


def character_spans(text, tokens):
    start = 0
    output = []
    for token in tokens:
        while start < len(text) and text[start].isspace():
            start += 1
        stop = start + len(token)
        if text[start:stop] != token:
            raise ValueError(f'unaligned token {token!r} at {start}')
        output.append((start, stop))
        start = stop
    if text[start:].strip():
        raise ValueError('unconsumed text')
    return output


def entity_spans(labels):
    output = set()
    start = None
    current = None
    for i, label in enumerate([*labels, 'O']):
        prefix, _, category = label.partition('-')
        if prefix == 'I':
            if start is None or category != current:
                raise ValueError(f'invalid continuation at {i}')
            continue
        if start is not None:
            output.add((start, i, current))
            start = None
            current = None
        if prefix == 'B' and category:
            start, current = i, category
        elif label != 'O':
            raise ValueError(f'invalid BIO label {label!r}')
    return output


def rates(tp, predicted, actual):
    precision = Q(tp, predicted) if predicted else Q(0)
    recall = Q(tp, actual) if actual else Q(0)
    score = 2 * precision * recall / (precision + recall) if precision + recall else Q(0)
    return precision, recall, score


def smoothed_counts(counts):
    denominator = sum(counts) + len(counts)
    return tuple(Q(count + 1, denominator) for count in counts)


def main():
    initial = {'A': Q(3, 5), 'B': Q(2, 5)}
    transitions = {'A': {'A': Q(1, 5), 'B': Q(4, 5)}, 'B': {'A': Q(1, 2), 'B': Q(1, 2)}}
    emissions = {'A': {'x': Q(3, 4), 'y': Q(1, 4)}, 'B': {'x': Q(1, 4), 'y': Q(3, 4)}}
    observed = ('x', 'y', 'x')
    best, score, columns, predecessors = viterbi(initial, transitions, emissions, observed)
    final_scores = {candidate: path_probability(candidate, initial, transitions, emissions, observed)
                    for candidate in product(initial, repeat=len(observed))}
    check('Lesson | best path, score and exact score columns',
          (best, score, [tuple(column.values()) for column in columns]),
          (('A', 'B', 'A'), Q(81, 800), [(Q(9, 20), Q(1, 10)), (Q(9, 400), Q(27, 100)),
                                      (Q(81, 800), Q(27, 800))]))
    check('Lesson | global enumeration winner', max(final_scores, key=final_scores.__getitem__), best)
    assert sum(final_scores.values()) > score
    print('Lesson | all eight path scores:', final_scores)
    for length in range(1, 5):
        for observations in product('xy', repeat=length):
            path, value, _, _ = viterbi(initial, transitions, emissions, observations)
            brute_max = max(path_probability(other, initial, transitions, emissions, observations)
                            for other in product(initial, repeat=length))
            assert value == brute_max == path_probability(path, initial, transitions, emissions, observations)

    string = '青线站 7号'
    tokens = ['青线', '站', '7', '号']
    spans = character_spans(string, tokens)
    check('NLP-E01 | character spans and round-trip tokens',
          (spans, [string[a:b] for a, b in spans]), ([(0, 2), (2, 3), (4, 5), (5, 6)], tokens))

    after_a = smoothed_counts((1, 2, 0))
    after_b = smoothed_counts((0, 0, 2))
    check('NLP-E02 | smoothed rows and joint continuation',
          (after_a, after_b, after_a[1]*after_b[2]),
          ((Q(2, 6), Q(3, 6), Q(1, 6)), (Q(1, 5), Q(1, 5), Q(3, 5)), Q(3, 10)))

    probabilities = [Q(1, 4), Q(1, 2), Q(1, 8)]
    nll = [-log2(probability) for probability in probabilities]
    bits = mean(nll)
    check('NLP-E03 | joint probability, token losses, mean bits, perplexity',
          (prod(probabilities), nll, bits, 2**bits), (Q(1, 64), [2, 1, 3], 2, 4))

    likelihoods = [{'A': Q(3, 4), 'B': Q(1, 4)}, {'A': Q(1, 4), 'B': Q(3, 4)}]
    scores = [Q(1, 2)*prod(item[word] for word in 'ABA') for item in likelihoods]
    check('NLP-E04 | unnormalized and posterior class scores',
          (scores, [score/sum(scores) for score in scores]),
          ([Q(9, 128), Q(3, 128)], [Q(3, 4), Q(1, 4)]))

    harder = {'A': {'A': Q(1, 2), 'B': Q(1, 2)}, 'B': {'A': Q(1, 20), 'B': Q(19, 20)}}
    uniform = {state: {'x': Q(1, 2), 'y': Q(1, 2)} for state in initial}
    path_scores = [path_probability(path, initial, harder, uniform, 'xy')
                   for path in product(initial, repeat=2)]
    winner, winner_score, _, _ = viterbi(initial, harder, uniform, 'xy')
    check('NLP-E05 | path scores for AA, AB, BA, BB and actual winner',
          (path_scores, winner, winner_score), ([Q(3, 40), Q(3, 40), Q(1, 200), Q(19, 200)],
                                               ('B', 'B'), Q(19, 200)))

    one_step = viterbi(initial, transitions, emissions, 'x')
    check('NLP-E06 | predecessors of A/B, single-step winner and its predecessors',
          ([tuple(row.values()) for row in predecessors], one_step[0], one_step[3]),
          ([('A', 'A'), ('B', 'B')], ('A',), []))

    gold_spans = entity_spans(['B-LOC', 'I-LOC', 'I-LOC', 'O', 'B-ORG', 'I-ORG'])
    predicted_spans = entity_spans(['B-LOC', 'I-LOC', 'O', 'O', 'B-ORG', 'I-ORG'])
    metrics = rates(len(gold_spans & predicted_spans), len(predicted_spans), len(gold_spans))
    check('NLP-E07 | gold, predicted spans and strict metrics',
          (sorted(gold_spans), sorted(predicted_spans), metrics),
          ([(0, 3, 'LOC'), (4, 6, 'ORG')], [(0, 2, 'LOC'), (4, 6, 'ORG')], (Q(1, 2),)*3))
    try:
        entity_spans(['I-ORG'])
    except ValueError:
        print('NLP-E07 | malformed leading continuation rejected')
    else:
        raise AssertionError('invalid BIO was accepted')

    gold = 'SNSNNNNN'
    predicted = 'SSNNNNNN'
    counts = []
    for label in ('S', 'N'):
        tp = sum(a == b == label for a, b in zip(gold, predicted))
        counts.append((tp, predicted.count(label), gold.count(label)))
    f1s = [rates(*row)[2] for row in counts]
    accuracy = Q(sum(a == b for a, b in zip(gold, predicted)), len(gold))
    check('NLP-E08 | accuracy, class F1s and macro F1', (accuracy, f1s, mean(f1s)),
          (Q(3, 4), [Q(1, 2), Q(5, 6)], Q(2, 3)))

    stop = {'A': Q(9, 20), 'B': Q(9, 10)}
    complete = {state: initial[state]*stop[state] for state in initial}
    check('NLP-E09 | allowed finished sequence scores and winner',
          (complete, max(complete, key=complete.__getitem__)),
          ({'A': Q(27, 100), 'B': Q(9, 25)}, 'B'))

    groups = {'R1': 'g1', 'R2': 'g1', 'R3': 'g2', 'R4': 'g3', 'R5': 'g3'}
    original_training_groups = {groups[row] for row in ('R1', 'R3')}
    leaked = [row for row in ('R2', 'R4', 'R5') if groups[row] in original_training_groups]
    new_train = [row for row, group in groups.items() if group in original_training_groups]
    new_test = [row for row, group in groups.items() if group not in original_training_groups]
    assert {groups[row] for row in new_train}.isdisjoint(groups[row] for row in new_test)
    check('NLP-E10 | leaked rows and new group-disjoint split',
          (leaked, new_train, new_test), (['R2'], ['R1', 'R2', 'R3'], ['R4', 'R5']))

    reference = '青舟 今天 抵港'
    candidates = ['青舟 今日 抵港', '青舟 明日 抵港']
    alias = {'今日': '今天'}
    results = []
    for candidate in candidates:
        retrieved = [alias.get(token, token) for token in candidate.split()]
        field_rate = Q(sum(a == b for a, b in zip(reference.split(), retrieved)), len(retrieved))
        results.append((candidate == reference, field_rate))
    check('NLP-E11 | raw exact-match and normalized field scores', results,
          [(False, Q(1)), (False, Q(2, 3))])

    sizes = (40, 10)
    slice_scores = []
    for successes in [(36, 2), (34, 6)]:
        by_slice = tuple(Q(count, total) for count, total in zip(successes, sizes))
        slice_scores.append((Q(sum(successes), sum(sizes)), by_slice, mean(by_slice)))
    check('NLP-E12 | micro rates, individual slices, equal-slice rates', slice_scores,
          [(Q(19, 25), (Q(9, 10), Q(1, 5)), Q(11, 20)),
           (Q(4, 5), (Q(17, 20), Q(3, 5)), Q(29, 40))])
    print('PASS: worked example, 30 bounded HMM sequence checks, and all 12 exercises')


if __name__ == '__main__':
    main()
