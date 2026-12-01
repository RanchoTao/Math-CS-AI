"""Recompute all algorithmic-thinking examples from their original inputs."""

from itertools import combinations, product


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError(f'{label}: expected {expected!r}, got {actual!r}')
    print(f'{label}: {actual}')


def first_at_least(values, threshold):
    visited = []
    for index, value in enumerate(values):
        visited.append((index, value, value >= threshold))
        if value >= threshold:
            return index, visited
    return -1, visited


def greedy(coins, target):
    solution = []
    remaining = target
    while remaining:
        allowed = [coin for coin in coins if coin <= remaining]
        if not allowed:
            return None
        picked = max(allowed)
        solution.append(picked)
        remaining -= picked
    return solution


def tabulate(coins, target, initial=0):
    if target < 0 or any(coin <= 0 for coin in coins):
        raise ValueError('positive coin sizes and a nonnegative target are required')
    choices = sorted(set(coins))
    table = [initial] + [None] * target
    last_step = [None] * (target + 1)
    checks = 0
    legal = 0
    for t in range(1, target + 1):
        for coin in choices:
            checks += 1
            if coin > t:
                continue
            legal += 1
            prior = table[t - coin]
            if prior is None:
                continue
            candidate = prior + 1
            if table[t] is None or candidate < table[t]:
                table[t] = candidate
                last_step[t] = coin
    return table, last_step, checks, legal


def min_segments(coins, target):
    table, last_step, _, _ = tabulate(coins, target)
    if table[target] is None:
        return None
    used = []
    current = target
    while current:
        coin = last_step[current]
        used.append(coin)
        current -= coin
    return table[target], used


def all_counts(coins, target):
    return [
        sum(counts)
        for counts in product(*(range(target // coin + 1) for coin in coins))
        if sum(coin * count for coin, count in zip(coins, counts, strict=True)) == target
    ]


def main():
    coins = (1, 4, 5)
    table, _, test_count, legal_count = tabulate(coins, 8)
    choice = min_segments(coins, 8)
    direct = all_counts(coins, 8)
    check('Lesson | greedy, whole table, solution, independent feasible lengths',
          (greedy(coins, 8), table, choice, sorted(set(direct))),
          ([5, 1, 1, 1], [0, 1, 2, 3, 1, 1, 2, 3, 2], (2, [4, 4]), [2, 4, 5, 8]))
    last_candidates = [1 + table[8 - coin] for coin in coins]
    check('Lesson | candidates for last step at t=8', last_candidates, [4, 2, 4])

    check('AT-E01 | exact threshold, empty and unavailable cases',
          [first_at_least(values, 7)[0] for values in ([6, 7, 8], [], [1, 6])],
          [1, -1, -1])

    idx, seen = first_at_least([3, 5, 2, 7, 7], 7)
    check('AT-E02 | index, comparison trace and empty result', (idx, seen, first_at_least([], 7)),
          (3, [(0, 3, False), (1, 5, False), (2, 2, False), (3, 7, True)], (-1, [])))

    values = [-6, -2, -5]
    check('AT-E03 | wrong initial value, repaired scan',
          (max([0, *values]), max(values)), (0, -2))

    numbers = [-3, 0, 2, 9, -4]
    matches = [value for value in numbers if value % 3 == 0]
    check('AT-E04 | divisible values, count and input post-state',
          (matches, len(matches), numbers), ([-3, 0, 9], 3, [-3, 0, 2, 9, -4]))

    group = [2, 5, 1, 6]
    pairs = [(i, j) for i, j in combinations(range(len(group)), 2) if group[i] + group[j] == 7]
    check('AT-E05 | sorted candidate indices and first pair', (pairs, pairs[0]),
          ([(0, 1), (2, 3)], (0, 1)))

    small = (1, 2, 4)
    proof = all_counts(small, 7)
    check('AT-E06 | greedy solution and exhaustive minimum', (greedy(small, 7), min(proof)),
          ([4, 2, 1], 3))

    bad = (1, 6, 8)
    check('AT-E07 | greedy count and optimal result',
          (len(greedy(bad, 12)), min_segments(bad, 12), min(all_counts(bad, 12))),
          (5, (2, [6, 6]), 2))

    check('AT-E08 | unreachable entries and every table value up to 9',
          tabulate((2, 5), 9)[0], [0, None, 1, None, 2, 1, 3, 2, 4, 3])

    wrong = tabulate((2,), 4, initial=1)[0]
    corrected = tabulate((2,), 4)[0]
    check('AT-E09 | t=2 and t=4 with wrong and correct origins',
          ([wrong[2], wrong[4]], [corrected[2], corrected[4]]), ([2, 3], [1, 2]))

    check('AT-E10 | backtracked solution and unreachable response',
          (min_segments((1, 4, 5), 12), min_segments((2, 5), 3)),
          ((3, [4, 4, 4]), None))

    per_coin_checks = [sum(coin <= target for target in range(1, 9)) for coin in (1, 4, 5)]
    check('AT-E11 | evaluated branches, allowed branches, by denomination',
          (test_count, legal_count, per_coin_checks), (24, 17, [8, 5, 4]))

    tests = [((2, 5), 0), ((2, 5), 3), ((1, 4, 5), 8), ((1, 2, 4), 7)]
    results = []
    for denominations, target in tests:
        solution = min_segments(denominations, target)
        first_choice = greedy(denominations, target)
        results.append((solution[0] if solution is not None else None,
                        len(first_choice) if first_choice is not None else None))
    check('AT-E12 | (optimal, greedy) on four boundary fixtures', results,
          [(0, 0), (None, None), (2, 4), (3, 3)])

    comparisons = 0
    for denominations in ((1, 4, 5), (2, 5), (1, 2, 4)):
        for length in range(13):
            candidate = min_segments(denominations, length)
            brute = min(all_counts(denominations, length), default=None)
            if candidate is None:
                assert brute is None
            else:
                assert candidate[0] == brute == len(candidate[1])
                assert sum(candidate[1]) == length
                assert all(coin in denominations for coin in candidate[1])
            comparisons += 1
    check('Project | independent candidate enumeration comparisons', comparisons, 39)
    print('PASS: lesson, all 12 exercises and the exhaustive comparison project')


if __name__ == '__main__':
    main()
