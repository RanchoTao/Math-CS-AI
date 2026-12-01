"""Recompute streaming sketches, frequency moments, and finite-space examples."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, comb, e, exp, log


MAPS = (dict(zip('abcd', (0, 1, 0, 2))), dict(zip('abcd', (1, 1, 2, 0))))


def sketch(updates, hashes=MAPS, width=3):
    rows = [[0]*width for _ in hashes]
    for key, value in updates:
        for h, row in zip(hashes, rows):
            row[h[key]] += value
    return rows


def query(rows, key, hashes=MAPS):
    return min(row[h[key]] for row, h in zip(rows, hashes))


def occurrences(stream):
    return [(key, 1) for key in stream]


def misra_gries(stream, capacity):
    counters = Counter()
    decreases = 0
    for key in stream:
        if key in counters or len(counters) < capacity:
            counters[key] += 1
        else:
            counters = Counter({k: v-1 for k, v in counters.items() if v > 1})
            decreases += 1
    assert len(counters) <= capacity
    return counters, decreases


def label(num, *items):
    print(f'STR-E{num:02d}', *items)


def main():
    stream = 'abacdabd'
    summary = sketch(occurrences(stream))
    estimated = tuple(query(summary, key) for key in 'abcd')
    truth = tuple(Counter(stream)[key] for key in 'abcd')
    assert truth == (3, 2, 1, 2) and summary == [[4, 2, 2], [2, 5, 1]]
    assert estimated == (4, 2, 1, 2)
    print('Example', truth, summary, estimated)

    states, counts = [], Counter()
    for key, delta in [('t', 3), ('u', 2), ('t', -1), ('v', 4), ('u', -2)]:
        counts[key] += delta
        states.append(tuple(counts[key] for key in 'tuv'))
        assert min(states[-1]) >= 0
    result = states[-1]
    moments = sum(x != 0 for x in result), sum(result), sum(x*x for x in result)
    assert result == (2, 0, 4) and moments == (2, 6, 20)
    label(1, states, moments)

    stream = 'abcaadbaca'
    true_counts = Counter(stream)
    candidates, decreases = misra_gries(stream, 2)
    assert candidates == {'a': 3, 'c': 1} and true_counts == {'a': 5, 'b': 2, 'c': 2, 'd': 1}
    assert decreases == 2 and all(0 <= n-candidates[k] <= decreases for k, n in true_counts.items())
    label(2, dict(candidates), dict(true_counts), decreases)

    repeat = 'abcdefgh'*4
    seven, d7 = misra_gries(repeat, 7)
    eight, d8 = misra_gries(repeat, 8)
    assert not seven and d7 == 4 and len(eight) == 8 and not d8
    assert min(k for k in range(1, 32) if 32//(k+1) < 4) == 8
    for k in range(1, 8):
        sample = ('abcdefgh'[:k+1])*4 + 'z'*(32-4*(k+1))
        summary, _ = misra_gries(sample, k)
        assert len(sample) == 32 and sample.count('a') == 4 and 'a' not in summary
    label(3, dict(seven), d7, dict(eight), 8)

    width, depth = ceil(e/0.1), ceil(log(1/0.01))
    count_bits = (1_000_000).bit_length()
    assert 2**(count_bits-1) < 1_000_001 <= 2**count_bits
    assert (width, depth, width*depth, count_bits, width*depth*count_bits) == (28, 5, 140, 20, 2800)
    label(4, width, depth, width*depth, count_bits, width*depth*count_bits)

    queries, delta = 100, F(1, 20)
    bound_key = delta/queries
    depth = ceil(log(1/bound_key))
    union = queries*exp(-depth)
    assert bound_key == F(1, 2000) and depth == 8
    assert round(union, 6) == 0.033546 and union <= delta < queries*exp(-(depth-1))
    label(5, bound_key, depth, union)

    a, b = [sketch(occurrences(part)) for part in ('aac', 'abbd')]
    merged = [[x+y for x, y in zip(p, q)] for p, q in zip(a, b)]
    assert a == [[3, 0, 0], [0, 2, 1]] and b == [[1, 2, 1], [1, 3, 0]]
    assert merged == [[4, 2, 1], [1, 5, 1]] == sketch(occurrences('aacabbd'))
    values = query(a, 'a'), query(b, 'a'), query(merged, 'a')
    assert values == (2, 1, 4) and sum(values[:2]) != values[-1]
    label(6, a, b, merged, values)

    colliders = (dict(a=0, b=0), dict(a=1, b=1))
    counts = sketch([('a', 3), ('b', -2)], colliders, 2)
    approx = query(counts, 'a', colliders)
    assert counts == [[1, 0], [0, 1]] and approx == 1 < 3
    label(7, counts, approx)

    freq = (2, 1, 1)
    squares = [sum(a*s for a, s in zip(freq, signs))**2 for signs in product((-1, 1), repeat=3)]
    multiplicities = Counter(squares)
    mean = F(sum(squares), len(squares))
    second = F(sum(x*x for x in squares), len(squares))
    variance = second-mean**2
    assert multiplicities == {0: 2, 4: 4, 16: 2}
    assert (mean, second, variance) == (6, 72, 36)
    assert variance == 2*(sum(x*x for x in freq)**2-sum(x**4 for x in freq))
    label(8, sorted(multiplicities.items()), mean, second, variance)

    replication = 16
    group_var = variance/replication
    bound = group_var/3**2
    median_bound = sum(comb(3, k)*bound**k*(1-bound)**(3-k) for k in (2, 3))
    assert group_var == F(9, 4) and bound == F(1, 4) and median_bound == F(5, 32)
    label(9, replication*3, group_var, bound, median_bound)

    p = 1-F(3, 4)**5
    mean = sum(F((-1)**k*comb(5, k), k+1) for k in range(6))
    assert p == F(781, 1024) and mean == F(1, 6)
    label(10, p, mean, 'inverse mean diverges owing to the positive limiting density')

    prefixes = [set(p) for p in combinations(range(8), 4)]
    for a, b in combinations(prefixes, 2):
        witness = min(a-b)
        assert len(a | {witness}) == 4 and len(b | {witness}) == 5
    assert len(prefixes) == 70 and (len(prefixes)-1).bit_length() == 7
    label(11, len(prefixes), (len(prefixes)-1).bit_length(), 'append witnesses checked for all pairs')

    known, estimate = (50, 30, 15, 5), (51, 32, 23, 8)
    expected = {i for i, x in enumerate(known) if x >= 20}
    actual = {i for i, x in enumerate(estimate) if x >= 20}
    tp, fp, fn = len(expected & actual), len(actual-expected), len(expected-actual)
    accuracy = F(tp, tp+fp), F(tp, tp+fn)
    assert (tp, fp, fn) == (2, 1, 0) and accuracy == (F(2, 3), 1)
    label(12, sorted(expected), sorted(actual), tp, fp, fn, accuracy)


if __name__ == '__main__':
    main()
