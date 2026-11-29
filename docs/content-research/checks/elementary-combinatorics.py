"""Enumerate finite outcomes for the lesson and each of the twelve exercises."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial, perm


def report(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def lesson():
    cases = 0
    for size in range(8):
        for length in range(size + 1):
            ordered = Counter(frozenset(items) for items in permutations(range(size), length))
            assert set(ordered.values()) == {factorial(length)}
            assert len(ordered) == comb(size, length)
            assert sum(ordered.values()) == perm(size, length)
            cases += 1
    report("derivation size/length cases", cases, 36)

    teams = list(combinations(range(7), 4))
    bad = [team for team in teams if 0 in team and 1 in team]
    neither = [team for team in teams if 0 not in team and 1 not in team]
    one = [team for team in teams if len(set(team) & {0, 1}) == 1]
    report("example total/bad/neither/one/compliant", (len(teams), len(bad), len(neither), len(one), len(neither) + len(one)), (35, 10, 5, 20, 25))

    order_and_unorder = (len(list(combinations(range(6), 2))), len(list(permutations(range(6), 2))))
    first, second = set(range(4)), {2, 3, 4}
    report("misconceptions unordered/ordered/union/box sizes", (*order_and_unorder, len(first | second), [4, 1, 1]), (15, 30, 5, [4, 1, 1]))


def early_counting():
    bookmarks = [f"bookmark-{index}" for index in range(4)]
    postcards = [f"postcard-{index}" for index in range(3)]
    colors = ("blue", "green")
    single_item = set(product(bookmarks + postcards, colors))
    one_of_each = set(product(bookmarks, postcards, colors))
    report("CB-E01 one item / one of each", (len(single_item), len(one_of_each)), (14, 24))

    tags = [tag for tag in product("ABCD", repeat=3) if tag[0] in "AB"]
    nonrepeating = [tag for tag in tags if len(set(tag)) == 3]
    report("CB-E02 with / without repetition", (len(tags), len(nonrepeating)), (32, 12))

    roles = list(permutations(range(8), 3))
    teams = Counter(frozenset(assignment) for assignment in roles)
    report("CB-E03 assignments / teams / orders per team", (len(roles), len(teams), set(teams.values())), (336, 56, {6}))

    visible = Counter(tuple(card[0] for card in row) for row in permutations(("A1", "A2", "B1", "B2", "C")))
    report("CB-E04 temporary orders / visible sequences / repetition", (sum(visible.values()), len(visible), set(visible.values())), (120, 30, {4}))
    report("CB-E04 choice of A and B slots", comb(5, 2) * comb(3, 2), 30)

    occurrences = Counter(row.count("X") for row in product("XABCD", repeat=4))
    report("CB-E05 counts for zero through four Xs", [occurrences[k] for k in range(5)], [256, 256, 96, 16, 1])
    report("CB-E05 total / at least one", (sum(occurrences.values()), sum(occurrences[k] for k in range(1, 5))), (625, 369))

    counts = Counter(len(set(items) & {1, 2}) for items in combinations(range(1, 7), 3))
    report("CB-E06 none / exactly one / both / at least one", (counts[0], counts[1], counts[2], counts[1] + counts[2]), (4, 12, 4, 16))
    assert sum(counts.values()) == 20


def overlap_and_thresholds():
    four = {number for number in range(1, 73) if number % 4 == 0}
    six = {number for number in range(1, 73) if number % 6 == 0}
    report("CB-E07 |A|/|B|/intersection/union/exactly one", (len(four), len(six), len(four & six), len(four | six), len(four ^ six)), (18, 12, 6, 24, 18))

    # Enumerate individuals in one consistent realization of the overlapping group sizes.
    memberships = [""] * 12 + ["A"] * 9 + ["B"] * 9 + ["C"] * 8
    memberships += ["AB"] * 4 + ["AC"] * 3 + ["BC"] * 2 + ["ABC"] * 2
    groups = [set(index for index, membership in enumerate(memberships) if letter in membership) for letter in "ABC"]
    a, b, c = groups
    report("CB-E08 input cardinalities", (len(memberships), len(a), len(b), len(c), len(a & b), len(a & c), len(b & c), len(a & b & c)), (49, 18, 17, 15, 6, 5, 4, 2))
    sizes = Counter(map(len, memberships))
    report("CB-E08 at least one / neither / exactly two", (len(a | b | c), sizes[0], sizes[2]), (37, 12, 9))

    bounded_by_three = {sum(fill) for fill in product(range(4), repeat=5)}
    bounded_by_four = {sum(fill) for fill in product(range(5), repeat=5)}
    report("CB-E09 maxima when capped at three / four", (max(bounded_by_three), max(bounded_by_four)), (15, 20))
    assert 19 not in bounded_by_three and 19 in bounded_by_four
    assert sum([4, 4, 4, 4, 3]) == 19
    assert 20 in bounded_by_four and 21 not in bounded_by_four
    report("CB-E09 exact guaranteed occupancy / threshold for five", (4, max(bounded_by_four) + 1), (4, 21))

    capacities = Counter(number % 5 for number in range(14))
    capped = {sum(fill) for fill in product(range(3), repeat=5)}
    report("CB-E10 no-three maximum and witness classes", (max(capped), [capacities[i] for i in range(5)]), (10, [3, 3, 3, 3, 2]))
    assert 14 not in capped


def two_methods():
    roster = range(7)
    team_first = {(team, liaison) for team in combinations(roster, 3) for liaison in team}
    liaison_first = set()
    for liaison in roster:
        others = [member for member in roster if member != liaison]
        for team in combinations(others, 2):
            liaison_first.add((tuple(sorted((*team, liaison))), liaison))
    assert team_first == liaison_first
    report("CB-E11 teams / remaining pairs / marked teams", (comb(7, 3), comb(6, 2), len(team_first)), (35, 15, 105))

    all_tags = set(permutations("ABCDEF", 4))
    missing_a = {tag for tag in all_tags if "A" not in tag}
    missing_b = {tag for tag in all_tags if "B" not in tag}
    chosen_then_arranged = {
        tag for pair in combinations("CDEF", 2) for tag in permutations(("A", "B", *pair))
    }
    allowed = all_tags - missing_a - missing_b
    assert chosen_then_arranged == allowed
    counts = (len(all_tags), len(missing_a), len(missing_b), len(missing_a & missing_b), len(allowed))
    report("CB-E12 total / missing A / missing B / missing both / valid", counts, (360, 120, 120, 24, 144))


if __name__ == "__main__":
    lesson()
    early_counting()
    overlap_and_thresholds()
    two_methods()
    print("PASS: lesson and all 12 exercise checks")
