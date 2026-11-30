"""Check the exact counts, generating functions, and designs in combinatorics.json."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json
from math import comb
from pathlib import Path


def weak_compositions(total, length):
    if total < 0:
        return 0
    return comb(total + length - 1, length - 1)


def bounded_counts(total, caps):
    contributions = []
    for subset_size in range(len(caps) + 1):
        layer = 0
        for subset in combinations(range(len(caps)), subset_size):
            shifted = total - sum(caps[j] + 1 for j in subset)
            layer += weak_compositions(shifted, len(caps))
        contributions.append(layer)
    value = sum((-1) ** i * count for i, count in enumerate(contributions))
    return value, contributions


def bounded_coefficients(caps):
    coefficients = [1]
    for cap in caps:
        updated = [0] * (len(coefficients) + cap)
        for i, coefficient in enumerate(coefficients):
            for j in range(cap + 1):
                updated[i + j] += coefficient
        coefficients = updated
    return coefficients


def block_profile(points, blocks):
    points = sorted(points)
    single = {point: 0 for point in points}
    pair = {p: 0 for p in combinations(points, 2)}
    for block in blocks:
        for point in block:
            single[point] += 1
        for p in combinations(sorted(block), 2):
            pair[p] += 1
    return single, pair


def affine_blocks():
    all_x = range(3)
    blocks = [frozenset((c, y) for y in all_x) for c in all_x]
    for slope, intercept in product(all_x, repeat=2):
        blocks.append(frozenset((x, (slope * x + intercept) % 3) for x in all_x))
    return blocks


def check_article_shape():
    root = Path(__file__).resolve().parents[3]
    page = json.loads((root / "content/pages/combinatorics.json").read_text(encoding="utf-8"))
    assert len(page["exercises"]) == 12
    for i, item in enumerate(page["exercises"], 1):
        question, answer, check = item["description"].splitlines()
        assert question.startswith(f"CM-E{i:02d}｜题目：")
        assert answer.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_article_shape()
    caps = (2, 2, 3, 6)
    assert bounded_counts(7, caps) == (35, [120, 91, 6, 0, 0])
    assert [weak_compositions(7 - cap - 1, 4) for cap in caps] == [35, 35, 20, 1]
    pair_terms = [weak_compositions(7 - a - b - 2, 4) for a, b in combinations(caps, 2)]
    assert pair_terms == [4, 1, 0, 1, 0, 0]
    assert bounded_coefficients(caps)[7] == 35
    alternatives = list(product(*(range(cap + 1) for cap in caps)))
    assert sum(sum(picks) == 7 for picks in alternatives) == 35
    assert sum(1 <= a + b + c <= 7 for a, b, c in product(range(3), range(3), range(4))) == 35
    print("lesson: inclusion-exclusion 120-91+6=35; enumeration and convolution agree")

    picks = [(a, b, c) for a, b, c in product(range(8), repeat=3)
             if a >= 1 and b >= 2 and a + b + c == 7]
    assert len(picks) == weak_compositions(4, 3) == 15
    print("CM-E01: shifted total 4, binomial(6,2)=15")

    picks = [(a, b, c) for a, b, c in product(range(3), (0, 2, 4), (0, 3))
             if a + b + c == 5]
    assert set(picks) == {(1, 4, 0), (2, 0, 3), (0, 2, 3)}
    print("CM-E02: coefficient x^5 = 3 with the three specified choices")

    contributions = [comb(3, j) * (4 - j) ** 5 for j in range(4)]
    assert contributions == [1024, 729, 96, 1]
    assert sum((-1) ** j * a for j, a in enumerate(contributions)) == 390
    assert sum({0, 1, 2} <= set(word) for word in product(range(4), repeat=5)) == 390
    for violations in range(4):
        assert sum((-1) ** j * comb(violations, j)
                   for j in range(violations + 1)) == int(violations == 0)
    print("CM-E03: alternating sum 1024-729+96-1=390")

    caps = (1, 3, 4)
    assert bounded_counts(5, caps) == (7, [21, 14, 0, 0])
    assert [weak_compositions(5 - cap - 1, 3) for cap in caps] == [10, 3, 1]
    assert [sum(a + b + c == 5 for b, c in product(range(4), range(5)))
            for a in range(2)] == [3, 4]
    assert bounded_counts(-1, caps)[0] == bounded_counts(9, caps)[0] == 0
    print("CM-E04: 21-10-3-1=7; direct split 3+4; out of range 0")

    values = [1, 2]
    for _ in range(2, 7):
        values.append(2 * values[-1] + values[-2])
    assert values == [1, 2, 5, 12, 29, 70, 169]
    product_terms = [
        value - (2 * values[i - 1] if i >= 1 else 0) - (values[i - 2] if i >= 2 else 0)
        for i, value in enumerate(values)
    ]
    assert product_terms == [1, 0, 0, 0, 0, 0, 0]
    by_large_tiles = [comb(6 - k, k) * 2 ** (6 - 2 * k) for k in range(4)]
    assert by_large_tiles == [64, 80, 24, 1] and sum(by_large_tiles) == 169
    print("CM-E05: a_0..a_6=1,2,5,12,29,70,169; direct split 64+80+24+1")

    terms = [comb(4, j) * comb(6, 4 - j) for j in range(5)]
    assert terms == [15, 80, 90, 24, 1] and sum(terms) == comb(10, 4) == 210
    print("CM-E06: convolution 15+80+90+24+1=210")

    for n in range(2, 11):
        assert sum(j * (j - 1) * comb(n, j) for j in range(n + 1)) == n * (n - 1) * 2 ** (n - 2)
    n = 6
    assert [j * (j - 1) * comb(n, j) for j in range(2, n + 1)] == [30, 120, 180, 120, 30]
    assert n * (n - 1) * 2 ** (n - 2) == 480
    print("CM-E07: five contributions 30,120,180,120,30; total 480")

    v, k, pair_count = 10, 4, 2
    r = Fraction(pair_count * (v - 1), k - 1)
    b = v * r / k
    assert (r, b, b * comb(k, 2)) == (6, 15, 90)
    assert pair_count * comb(v, 2) == 90
    assert Fraction((9 - 1), 4 - 1) == Fraction(8, 3)
    print("CM-E08: r=6,b=15,pair incidences=90; rejected candidate r=8/3")

    v, k = 16, 6
    r = Fraction(v - 1, k - 1)
    b = v * r / k
    assert (r, b, b * comb(k, 2), comb(v, 2)) == (3, 8, 120, 120)
    assert (k * (r - 1), b - 1) == (12, 7)
    assert k * (r - 1) > b - 1
    print("CM-E09: integral r=3,b=8, but block intersection requires 12<=7")

    points = list(product(range(3), repeat=2))
    blocks = affine_blocks()
    assert len(points) == 9 and len(set(blocks)) == len(blocks) == 12
    assert all(len(block) == 3 for block in blocks)
    single, pairs = block_profile(points, blocks)
    assert set(single.values()) == {4} and set(pairs.values()) == {1}
    sample = [block for block in blocks if {(2, 1), (0, 2)} <= block]
    assert sample == [frozenset({(2, 1), (0, 2), (1, 0)})]
    vertical = [block for block in blocks if {(1, 0), (1, 2)} <= block]
    assert vertical == [frozenset({(1, 0), (1, 2), (1, 1)})]
    print("CM-E10: 12 distinct blocks, r=4, every pair once; third points (1,0) and (1,1)")

    points7 = list(range(7))
    cyclic = [frozenset((shift + i) % 7 for i in range(3)) for shift in points7]
    single7, pairs7 = block_profile(points7, cyclic)
    assert len(set(cyclic)) == 7 and set(single7.values()) == {3}
    for (a, b), count in pairs7.items():
        distance = min((b - a) % 7, (a - b) % 7)
        assert count == 3 - distance
    assert Counter(pairs7.values()) == {0: 7, 1: 7, 2: 7}
    assert sum(pairs7.values()) == 21 and pairs7[(0, 1)] == 2 and pairs7[(0, 3)] == 0
    print("CM-E11: pair multiplicities 0,1,2 each occur 7 times, total 21")

    caps = (0, 2, 1, 3)
    coefficients = bounded_coefficients(caps)
    hist = Counter(sum(picks) for picks in product(*(range(cap + 1) for cap in caps)))
    assert coefficients == [hist[n] for n in range(sum(caps) + 1)] == [1, 3, 5, 6, 5, 3, 1]
    assert sum(coefficients) == 24 and hist[5] == 3 and hist[7] == 0
    print("CM-E12: coefficients 1,3,5,6,5,3,1; total 24; x^7 coefficient 0")

    removed = frozenset((x, 0) for x in range(3))
    survivors = [block for block in blocks if block != removed]
    single, pairs = block_profile(points, survivors)
    assert len(survivors) == 11
    assert Counter(single.values()) == {3: 3, 4: 6}
    assert Counter(pairs.values()) == {0: 3, 1: 33}
    assert {p for p, count in pairs.items() if count == 0} == set(combinations(sorted(removed), 2))
    print("project: remove y=0; block count 11, exactly 3 missing pairs and 33 retained pairs")


if __name__ == "__main__":
    main()
