"""Recompute the lesson and CR-E01–CR-E12 for the page's synthetic models."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def repeat_cases(size, draws):
    samples = product(range(size), repeat=draws)
    duplicates = sum(len(set(sample)) < draws for sample in samples)
    total = size**draws
    return duplicates, total - duplicates, total


def pair_bound(size, draws):
    return min(F(1), F(comb(draws, 2), size))


def exact_repeat_probability(size, draws):
    if draws > size:
        return F(1)
    return 1 - prod(F(size - index, size) for index in range(draws))


def pair_fields(first, second):
    return bytes((first, second))


def allocate(source_id, count):
    if not 0 <= source_id < 4 or not 0 <= count <= 8:
        raise ValueError("synthetic field capacity exceeded")
    return [8 * source_id + local for local in range(count)]


def accepts_session(identity_valid, transcript_bound, key_confirmed):
    return identity_valid and transcript_bound and key_confirmed


def main():
    repeated, distinct, total = repeat_cases(10, 4)
    fraction = F(repeated, total)
    assert fraction == exact_repeat_probability(10, 4)
    check("lesson repeats, distinct, total, exact, pair bound",
          (repeated, distinct, total, fraction, pair_bound(10, 4)),
          (4960, 5040, 10000, F(62, 125), F(3, 5)))

    always_zero = F(sum(guess == 0 for guess in (0, 1)), 2)
    empirical = F(46, 80)
    check("CR-E01 baseline, empirical accuracy, absolute deviation",
          (always_zero, empirical, abs(empirical - F(1, 2))),
          (F(1, 2), F(23, 40), F(3, 40)))
    first_experiment, second_experiment = F(1, 4), F(3, 4)
    balanced_guess = ((1 - first_experiment) + second_experiment) / 2
    assert abs(balanced_guess - F(1, 2)) == abs(second_experiment - first_experiment) / 2

    additions = {message: [(message + mask) % 4 for mask in range(4)]
                 for message in (1, 3)}
    for message, ciphertexts in additions.items():
        assert Counter(ciphertexts) == dict.fromkeys(range(4), 1)
        assert all((ciphertext - mask) % 4 == message
                   for mask, ciphertext in enumerate(ciphertexts))
    check("CR-E02 output sequences and per-symbol probability",
          (additions, F(Counter(additions[1])[0], 4)),
          ({1: [1, 2, 3, 0], 3: [3, 0, 1, 2]}, F(1, 4)))

    headers = {(version, category): pair_fields(version, category)
               for version, category in product((1, 2), (10, 20, 30))}
    check("CR-E03 headers, unique encodings, widths, round trip",
          (len(headers), len(set(headers.values())), {len(value) for value in headers.values()},
           all(tuple(value) == fields for fields, value in headers.items())),
          (6, 6, {2}, True))

    repeated, distinct, total = repeat_cases(6, 3)
    check("CR-E04 repeated, distinct, total, probability and bound",
          (repeated, distinct, total, F(repeated, total), pair_bound(6, 3)),
          (96, 120, 216, F(4, 9), F(1, 2)))

    q = 129
    budget = F(1, 2**12)
    candidates = (24, 25, 26)
    passing = [bits for bits in candidates if pair_bound(2**bits, q) <= budget]
    min_bits = next(bits for bits in range(40) if pair_bound(2**bits, q) <= budget)
    check("CR-E05 pairs, threshold, 2^25, 2^26, passing and minimum",
          (comb(q, 2), comb(q, 2) / budget, 2**25, 2**26, passing, min_bits),
          (8256, 33816576, 33554432, 67108864, [26], 26))

    allocations = [allocate(source_id, count) for source_id, count in enumerate((6, 8, 7))]
    flattened = [identifier for group in allocations for identifier in group]
    check("CR-E06 ranges and distinct total",
          ([(min(group), max(group)) for group in allocations], len(set(flattened))),
          ([(0, 5), (8, 15), (16, 22)], 21))
    try:
        allocate(1, 9)
    except ValueError:
        exhausted = True
    else:
        exhausted = False
    check("CR-E06 counter exhausted", exhausted, True)
    new_range = allocate(3, 1)
    check("CR-E06 extension unused source ID",
          (new_range, len(set(flattened + new_range))), ([24], 22))

    p, g, a, b = 29, 2, 5, 9
    public_a, public_b = pow(g, a, p), pow(g, b, p)
    check("CR-E07 public values, shared results, combined exponent",
          (public_a, public_b, pow(public_b, a, p), pow(public_a, b, p), pow(g, a * b, p)),
          (3, 19, 21, 21, 21))

    contexts = {(session, purpose): pair_fields(session, purpose)
                for session, purpose in product((1, 2), (1, 2, 3))}
    client_send = server_receive = contexts[1, 1]
    server_send = contexts[1, 2]
    check("CR-E08 contexts, direction agreement and direction separation",
          (len(set(contexts.values())), client_send == server_receive,
           client_send != server_send, tuple(client_send)), (6, True, True, (1, 1)))

    states = list(product((False, True), repeat=3))
    accepted = [state for state in states if accepts_session(*state)]
    check("CR-E09 input states, accepted rows, stopped rows",
          (len(states), accepted, len(states) - len(accepted)), (8, [(True, True, True)], 7))
    assert all(not accepts_session(*state) for state in states if sum(state) == 2)

    component_bounds = [F(1, 2**exponent) for exponent in (21, 22, 24)]
    merged = sum(component_bounds)
    required = F(1, 2**20)
    check("CR-E10 union bound, budget, within budget",
          (merged, required, merged <= required), (F(13, 2**24), F(16, 2**24), True))

    teams = range(1, 7)
    tag_assignments = {team: f"placeholder-tag-{team}" for team in teams}
    signature_assignments = dict.fromkeys(teams, "placeholder-signature")
    check("CR-E11 unique tags, unique signatures, verifiers",
          (len(set(tag_assignments.values())), len(set(signature_assignments.values())),
           len(signature_assignments)), (6, 1, 6))

    actual = []
    for length in (2, 3, 4):
        repeated, _, total = repeat_cases(8, length)
        probability = F(repeated, total)
        distinct_samples = list(combinations(range(8), length))
        no_replacement = F(sum(len(set(row)) != length for row in distinct_samples),
                           len(distinct_samples))
        assert probability == exact_repeat_probability(8, length)
        actual.append((probability, pair_bound(8, length), no_replacement))
    check("CR-E12 exact, bound, no replacement by number of draws", actual,
          [(F(1, 8), F(1, 8), 0), (F(11, 32), F(3, 8), 0), (F(151, 256), F(3, 4), 0)])


if __name__ == "__main__":
    main()
