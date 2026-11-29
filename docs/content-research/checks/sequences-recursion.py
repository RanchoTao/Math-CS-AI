"""Recalculate the lesson and all 12 exercises using only the Python standard library."""

from fractions import Fraction
from itertools import accumulate, pairwise
from math import prod


def arithmetic(first, difference, length):
    return [first + difference * index for index in range(length)]


def geometric(first, ratio, length):
    terms = [Fraction(first)]
    for _ in range(1, length):
        terms.append(terms[-1] * ratio)
    return terms


def differences(terms):
    return [next_term - term for term, next_term in pairwise(terms)]


def ratios(terms):
    return [Fraction(next_term) / term for term, next_term in pairwise(terms)]


def first_larger(reference, comparison):
    for index, (reference_value, comparison_value) in enumerate(
        zip(reference, comparison, strict=True), 1
    ):
        if comparison_value > reference_value:
            return index
    return None


def show(label, result, expected):
    assert result == expected, (label, result, expected)
    print(f"{label}: {result}")


def lesson_checks():
    a = arithmetic(28, 7, 4)
    b = geometric(16, Fraction(3, 2), 4)
    pairs = list(zip(a, b, strict=True))
    show("example pairs", pairs, [(28, 16), (35, 24), (42, 36), (49, 54)])
    gaps = [y - x for x, y in pairs]
    show("example gaps and first strict crossover", (gaps, first_larger(a, b)), ([-12, -11, -6, 5], 4))
    paired_cases = 0
    for first in range(-3, 4):
        for difference in range(-3, 4):
            for length in range(1, 21):
                terms = arithmetic(first, difference, length)
                endpoint_sum = terms[0] + terms[-1]
                reversed_pairs = zip(terms, reversed(terms), strict=True)
                assert all(x + y == endpoint_sum for x, y in reversed_pairs)
                assert sum(terms) == Fraction(length * endpoint_sum, 2)
                paired_cases += 1
    show("derivation pair and sum cases", paired_cases, 980)
    misconceptions = (arithmetic(10, 4, 3)[-1], 1 + 2, 7 + 2, sum([4, 6, 8]))
    show("misconceptions: third term, two second terms, and total", misconceptions, (18, 3, 9, 18))


def exercise_checks():
    original = [3 * n**2 - 2 for n in range(4)]
    shifted = [3 * (n - 1)**2 - 2 for n in range(1, 5)]
    assert original == shifted
    show("SR-E01 terms at both index origins", (original, shifted), ([-2, 1, 10, 25], [-2, 1, 10, 25]))

    recurrence = [7, -1]
    while len(recurrence) < 6:
        earlier, previous = recurrence[-2:]
        recurrence.append(previous + 2 * earlier)
    show("SR-E02 new terms and alternative third term", (recurrence[2:], 0 + 2 * recurrence[0]), ([13, 11, 37, 59], 14))

    step = Fraction(-5 - 15, 9 - 4)
    first = 15 - (4 - 1) * step
    a = arithmetic(first, step, 9)
    first_negative = next(index for index, term in enumerate(a, 1) if term < 0)
    e03 = (first, step, a[3], a[8], a[6], a[7], first_negative)
    show("SR-E03 first/difference/givens/last nonnegative/first negative", e03, (27, -4, 15, -5, 3, -1, 8))

    case_a = [9, 6, 3, 0, -3]
    case_b = [54, -18, 6, -2, Fraction(2, 3)]
    case_c = [2, 3, 5, 8]
    show("SR-E04 A differences and first two ratios", (differences(case_a), ratios(case_a[:3])), ([-3] * 4, [Fraction(2, 3), Fraction(1, 2)]))
    show("SR-E04 B first two differences and ratios", (differences(case_b[:3]), ratios(case_b)), ([-72, 24], [Fraction(-1, 3)] * 4))
    show("SR-E04 C differences and first two ratios", (differences(case_c), ratios(case_c[:3])), ([1, 2, 3], [Fraction(3, 2), Fraction(5, 3)]))

    ratio = Fraction(50, -20)
    terms = geometric(Fraction(-20) / ratio, ratio, 5)
    show("SR-E05 ratio and full prefix", (ratio, terms), (Fraction(-5, 2), [8, -20, 50, -125, Fraction(625, 2)]))

    seats = arithmetic(26, 3, 17)
    pair_values = [x + y for x, y in zip(seats, reversed(seats), strict=True)]
    show("SR-E06 last/paired sum/two lines/total", (seats[-1], set(pair_values), sum(pair_values), sum(seats)), (74, {100}, 1700, 850))

    r = Fraction(3, 4)
    geometric_terms = geometric(48, r, 5)
    total = sum(geometric_terms)
    assert total == 48 * (1 - r**5) / (1 - r)
    show("SR-E07 terms", geometric_terms, [48, 36, 27, Fraction(81, 4), Fraction(243, 16)])
    show("SR-E07 total and total with ratio one", (total, sum(geometric(48, 1, 5))), (Fraction(2343, 16), 240))

    u3, u4 = arithmetic(18, 6, 4)[2:]
    v3, v4 = geometric(18, Fraction(4, 3), 4)[2:]
    show("SR-E08 u initial/final/absolute/relative", (u3, u4, u4 - u3, Fraction(u4 - u3, u3)), (30, 36, 6, Fraction(1, 5)))
    show("SR-E08 v initial/final/absolute/relative", (v3, v4, v4 - v3, (v4 - v3) / v3), (32, Fraction(128, 3), Fraction(32, 3), Fraction(1, 3)))

    explicit = [3 * n**2 + 2 * n - 4 for n in range(1, 101)]
    increments = [6 * n - 1 for n in range(2, 101)]
    assert differences(explicit) == increments
    assert list(accumulate(increments, initial=1)) == explicit
    show("SR-E09 first/fifth and checked prefix length", (explicit[0], explicit[4], len(explicit)), (1, 81, 100))

    f = [3 * n + 1 for n in range(1, 6)]
    added = [prod(n - root for root in range(1, 5)) for n in range(1, 6)]
    g = [x + y for x, y in zip(f, added, strict=True)]
    show("SR-E10 both prefixes and difference", (f, g, added), ([4, 7, 10, 13, 16], [4, 7, 10, 13, 40], [0, 0, 0, 0, 24]))

    for middle in range(1, 21):
        for step in range(1 - middle, middle):
            triple = [middle - step, middle, middle + step]
            terms_ratio = ratios(triple)
            assert (terms_ratio[0] == terms_ratio[1]) == (step == 0)
    show("SR-E11 two-term common difference and ratio", (differences([3, 6]), ratios([3, 6])), ([3], [2]))

    a = arithmetic(35, 5, 5)
    b = geometric(20, Fraction(3, 2), 5)
    a_total, b_total = list(accumulate(a)), list(accumulate(b))
    assert a_total[-1] == Fraction(5 * (a[0] + a[-1]), 2)
    assert b_total[-1] == b[0] * (1 - Fraction(3, 2)**5) / (1 - Fraction(3, 2))
    show("SR-E12 A weekly and cumulative", (a, a_total), ([35, 40, 45, 50, 55], [35, 75, 120, 170, 225]))
    show("SR-E12 B weekly", b, [20, 30, 45, Fraction(135, 2), Fraction(405, 4)])
    show("SR-E12 B cumulative", b_total, [20, 50, 95, Fraction(325, 2), Fraction(1055, 4)])
    show("SR-E12 first strict crossovers", (first_larger(a, b), first_larger(a_total, b_total)), (4, 5))


if __name__ == "__main__":
    lesson_checks()
    exercise_checks()
    print("PASS: all 12 exercises and lesson reference checks")
