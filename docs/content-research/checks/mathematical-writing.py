"""Check the arithmetic and explicit fixtures in the mathematical-writing page."""

from itertools import product
import json
from pathlib import Path


def divides(divisor, value):
    return value % divisor == 0


def witness(divisor, value):
    quotient, remainder = divmod(value, divisor)
    assert remainder == 0
    return quotient


def covered_chains():
    for b, k, ell in product(range(-4, 5), repeat=3):
        for d in range(1, 6):
            yield b + d * k, b, b - d * ell, d, k, ell


def check_article_shape():
    root = Path(__file__).resolve().parents[3]
    article = json.loads(
        (root / "content/pages/mathematical-writing.json").read_text(encoding="utf-8")
    )
    assert len(article["exercises"]) == 12
    for number, exercise in enumerate(article["exercises"], 1):
        question, solution, check = exercise["description"].splitlines()
        assert question.startswith(f"MW-E{number:02d}｜题目：")
        assert solution.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_article_shape()

    for a, b, c, d, k, ell in covered_chains():
        assert a - b == d * k and b - c == d * ell
        assert 2 * a + b - 3 * c == d * (2 * k + 3 * ell)
    a, b, c, d = -3, 9, 5, 4
    k, ell = witness(d, a - b), witness(d, b - c)
    q = 2 * k + 3 * ell
    assert (k, ell, q, 2 * a + b - 3 * c) == (-3, 1, -3, -12)
    print("lesson: k=-3, ell=1, q=-3, expression=-12; distinct witnesses")

    a, b, c, e, d = 12, 2, -1, 4, 5
    k, ell = witness(d, a - b), witness(d, c - e)
    total = (a + c) - (b + e)
    assert (a - b, c - e) == (10, -5)
    assert (k, ell, k + ell, total) == (2, -1, 1, 5)
    assert total == d * (k + ell)
    print("MW-E01: k=2, ell=-1, sum witness=1, difference=5")

    inputs = [-6, 0, 8]
    assert [n + 2 for n in inputs] == [-4, 2, 10]
    even_integers = range(-12, 13, 2)
    assert all(n + 2 > n and (n + 2) % 2 == 0 for n in even_integers)
    assert all(not m > m for m in even_integers)
    print("MW-E02: witnesses -4, 2, 10; every fixed candidate fails at n=m")

    k, ell = witness(6, 84), witness(6, -18)
    assert (k, ell, 84 - 18, k + ell) == (14, -3, 66, 11)
    assert 84 - 18 == 6 * (k + ell)
    print("MW-E03: witnesses 14 and -3; sum is 66 with witness 11")

    roots = [x for x in range(-10, 11) if x * x == 25]
    assert roots == [-5, 5] and [x for x in roots if x > 0] == [5]
    assert all((x * x == 25) == (abs(x) == 5) for x in range(-10, 11))
    print("MW-E04: roots -5 and 5; positive root 5")

    for k in range(-12, 13):
        n = 3 * k + 2
        assert n * n == 3 * (3 * k * k + 4 * k + 1) + 1
    k, n = -2, -4
    assert (3 * k * k + 4 * k + 1, n * n) == (5, 16)
    assert divmod(n * n, 3) == (5, 1)
    print("MW-E05: at n=-4, k=-2, square 16, quotient 5, remainder 1")

    for n in range(-12, 13):
        solutions = [
            (u, v)
            for u, v in product(range(-15, 16), repeat=2)
            if u + v == n and u - v == 2
        ]
        expected = [] if n % 2 else [((n + 2) // 2, (n - 2) // 2)]
        assert solutions == expected
    assert ((-8 + 2) // 2, (-8 - 2) // 2) == (-3, -5)
    print("MW-E06: even N has one pair, odd N none; N=-8 gives (-3,-5)")

    for k, c in product(range(-7, 8), repeat=2):
        assert (2 * k) ** 2 + 8 * c == 4 * (k * k + 2 * c)
    a, b, c = 7, 1, -2
    k = witness(2, a - b)
    assert (a - b, (a - b) ** 2, 8 * c) == (6, 36, -16)
    assert (k, k * k, (a - b) ** 2 + 8 * c, k * k + 2 * c) == (3, 9, 20, 5)
    print("MW-E07: lemma witness 9; final value 20, witness 5")

    for n in range(-12, 13):
        k, r = divmod(n, 2)
        q = k * (n + 3) if r == 0 else n * (k + 2)
        assert r in (0, 1) and n * (n + 3) == 2 * q
    assert [n * (n + 3) for n in [-5, -4]] == [10, 4]
    print("MW-E08: residues 0 and 1 exhaust cases; products 10 and 4")

    for t in range(-12, 13):
        n = 3 * t + 1
        assert n * (n + 2) == 3 * n * (t + 1)
    assert [n * (n + 2) for n in [-2, 4, 3]] == [0, 24, 15]
    assert witness(3, 3 * (3 + 2)) == 5 and 3 % 3 != 1
    print("MW-E09: products 0 and 24; converse counterexample n=3, product 15")

    for n, pair in ((1, (0, 0)), (4, (15, 3))):
        assert (n * n - 1, n - 1) == pair
        assert divides(3, n * n - 1) and divides(3, n - 1)
    n = 2
    assert (n * n - 1, n - 1) == (3, 1)
    assert divides(3, n * n - 1) and not divides(3, n - 1)
    print("MW-E10: n=1,4 are consistent; n=2 refutes the statement")

    for k in range(-12, 13):
        n = 5 * k + 3
        assert n * n + 1 == 5 * (5 * k * k + 6 * k + 2)
    n, k = -7, -2
    assert (n * n + 1, 5 * k * k + 6 * k + 2) == (50, 10)
    print("MW-E11: at n=-7, k=-2, n²+1=50 with witness 10")

    for u, v in product(range(-8, 9), repeat=2):
        x, y = 4 * u, 4 * v
        assert x + y == 4 * (u + v) and x * y == 16 * u * v
    x, y = -8, 12
    assert (x + y, witness(4, x + y), x * y, witness(16, x * y)) == (4, 1, -96, -6)
    print("MW-E12: sum 4 with witness 1; product -96 with witness -6")

    for u, v in product(range(-8, 9), repeat=2):
        x, y = 6 * u, 6 * v
        assert divides(12, x + 3 * y) == ((u + v) % 2 == 0)
    assert (18 + 3 * -6, 3 - 1) == (0, 2)
    assert (12 + 3 * -6, 2 - 1) == (-6, 1)
    print("project: true/true for (18,-6), false/false for (12,-6)")


if __name__ == "__main__":
    main()
