"""Verify the short binary code, finite-field example, and exact probabilities."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
import json
from pathlib import Path


CHECK_COLUMNS = ("110", "101", "011", "100", "010", "001")


def binary_words(length):
    return ("".join(bits) for bits in product("01", repeat=length))


def flip(word, *positions):
    bits = list(word)
    for i in positions:
        bits[i - 1] = str(1 - int(bits[i - 1]))
    return "".join(bits)


def distance(first, second):
    return sum(a != b for a, b in zip(first, second))


def visible_distance(codeword, received):
    return sum(value != symbol for value, symbol in zip(codeword, received) if symbol != "?")


def xor_words(*words):
    return "".join(str(sum(map(int, column)) % 2) for column in zip(*words))


def encode(message):
    a, b, c = map(int, message)
    return message + f"{a ^ b}{a ^ c}{b ^ c}"


def syndrome(word):
    total = "000"
    for bit, column in zip(word, CHECK_COLUMNS):
        if bit == "1":
            total = xor_words(total, column)
    return total


def decode_one(received):
    key = syndrome(received)
    if key == "000":
        return received
    if key in CHECK_COLUMNS:
        return flip(received, CHECK_COLUMNS.index(key) + 1)
    return None


def compatible(code, received, error_limit):
    return [word for word in code if visible_distance(word, received) <= error_limit]


def erasure_completions(received):
    positions = [i for i, bit in enumerate(received) if bit == "?"]
    for values in product("01", repeat=len(positions)):
        word = list(received)
        for i, value in zip(positions, values):
            word[i] = value
        word = "".join(word)
        if syndrome(word) == "000":
            yield word


def rs_word(a, b):
    return tuple((a + b * x) % 7 for x in range(5))


def check_page_numbering():
    root = Path(__file__).resolve().parents[3]
    page = json.loads((root / "content/pages/coding-theory.json").read_text(encoding="utf-8"))
    assert len(page["exercises"]) == 12
    for i, exercise in enumerate(page["exercises"], 1):
        question, answer, check = exercise["description"].splitlines()
        assert question.startswith(f"CT-E{i:02d}｜题目：")
        assert answer.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_page_numbering()
    short_code = tuple(encode(message) for message in binary_words(3))
    assert len(short_code) == 8 and all(syndrome(word) == "000" for word in short_code)
    assert min(distance(u, v) for u, v in combinations(short_code, 2)) == 3
    sent = encode("101")
    received = flip(sent, 5)
    assert (sent, received, syndrome(received), decode_one(received)) == ("101101", "101111", "010", sent)
    assert compatible(short_code, "1000?0", 1) == ["000000", "100110"]
    print("lesson: [6,3,3] code; 101101 -> 101111 -> 101101; mixed witness has two candidates")

    first, second = "01011", "11101"
    assert xor_words(first, second) == "10110"
    assert (first.count("1"), second.count("1"), distance(first, second)) == (3, 4, 3)
    print("CT-E01: weights 3 and 4; xor 10110; distance 3")

    assert encode("011") == "011110" and syndrome("011110") == "000"
    assert encode("100") == "100110" and encode("100").count("1") == 3
    assert len(set(CHECK_COLUMNS)) == 6 and "000" not in CHECK_COLUMNS
    print("CT-E02: encode 011 as 011110; one weight-three codeword proves sharpness")

    even = tuple(word for word in binary_words(4) if word.count("1") % 2 == 0)
    assert min(distance(u, v) for u, v in combinations(even, 2)) == 2
    assert flip("1001", 1, 2) == "0101" and {"1001", "0101"} <= set(even)
    assert {"0000", "0011"} <= set(compatible(even, "0001", 1))
    print("CT-E03: parity distance 2; two flips are undetected; distance-one tie exists")

    assert syndrome("000111") == "111"
    assert decode_one("000111") is None
    assert min(distance(word, "000111") for word in short_code) == 2
    print("CT-E04: syndrome 111 not assigned; nearest actual codeword is distance 2")

    double = flip("000000", 4, 5)
    assert double == "000110" and syndrome(double) == "110"
    assert decode_one(double) == "100110"
    print("CT-E05: two flips can cause a confident miscorrection to 100110")

    repeat = ("0" * 7, "1" * 7)
    for received in product("01?", repeat=7):
        if received.count("?") <= 2:
            assert len(compatible(repeat, received, 2)) <= 1
    assert compatible(repeat, "00???11", 2) == list(repeat)
    print("CT-E06: maximum two errors and two erasures are unique; a third erasure permits a tie")

    radius_volume = 1 + comb(6, 1)
    covered = {r for word in short_code for r in (word, *(flip(word, i) for i in range(1, 7)))}
    assert radius_volume == 7 and 64 // radius_volume == 9
    assert len(covered) == 56 and 64 - len(covered) == 8
    print("CT-E07: sphere size 7; at most 9 codewords; the chosen code covers 56/64 words")

    for word in short_code:
        for received in (word, *(flip(word, i) for i in range(1, 7))):
            assert decode_one(received) == word
    assert sum(decode_one(r) is None for r in binary_words(6)) == 8
    print("CT-E08: all 56 permitted inputs decode correctly; 8 of 64 possible words are rejected")

    all_rs = tuple(rs_word(a, b) for a, b in product(range(7), repeat=2))
    encoded = rs_word(3, 2)
    assert encoded == (3, 5, 0, 2, 4)
    assert len(set(all_rs)) == 49
    assert min(distance(u, v) for u, v in combinations(all_rs, 2)) == 4
    assert compatible(all_rs, (3, "?", 0, 6, 4), 1) == [encoded]
    assert ((0 - 3) * pow(2, -1, 7)) % 7 == 2
    print("CT-E09: RS word (3,5,0,2,4), distance 4, unique recovery from one error and one erasure")

    for i, j in combinations(range(5), 2):
        assert len({(r[i], r[j]) for r in all_rs}) == 7**2
    assert len(all_rs) == 7**(5 - 4 + 1) == 49
    print("CT-E10: each two-coordinate projection has 49 different pairs; Singleton bound is met")

    p = F(1, 10)
    success_by_weight = Counter()
    original = "000000"
    for observed in binary_words(6):
        if decode_one(observed) == original:
            success_by_weight[distance(original, observed)] += 1
    assert success_by_weight == {0: 1, 1: 6}
    success = sum(amount * p**w * (1 - p)**(6 - w) for w, amount in success_by_weight.items())
    assert success == F(177147, 200000) and (1 - p)**3 == F(729, 1000)
    print("CT-E11: exact block success 177147/200000 vs uncoded 729/1000; rates 1/2 vs 1")

    assert syndrome("001001") == "010"
    assert xor_words(CHECK_COLUMNS[0], CHECK_COLUMNS[3]) == "010"
    assert list(erasure_completions("?01?01")) == ["101101"]
    assert list(erasure_completions("?00??0")) == ["000000", "100110"]
    print("CT-E12: erased locations 1,4 are unique; locations 1,4,5 allow two completions")

    failures = Counter(
        "refused" if decode_one(noisy) is None else "wrong"
        for word in short_code
        for i, j in combinations(range(1, 7), 2)
        for noisy in (flip(word, i, j),)
    )
    assert failures == {"refused": 24, "wrong": 96}
    print("project: weight-two noise gives 96 miscorrections and 24 rejections out of 120 cases")


if __name__ == "__main__":
    main()
