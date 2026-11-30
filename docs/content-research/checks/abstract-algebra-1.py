"""Recompute the concrete group, action, and Sylow examples in abstract-algebra-1.json."""

from itertools import combinations, permutations
import json
from pathlib import Path


def identity(n):
    return tuple(range(1, n + 1))


def from_cycles(n, *cycles):
    result = list(identity(n))
    for cycle in cycles:
        for a, b in zip(cycle, cycle[1:] + cycle[:1]):
            result[a - 1] = b
    return tuple(result)


def compose(left, right):
    return tuple(left[value - 1] for value in right)


def inverse(perm):
    return tuple(perm.index(i) + 1 for i in identity(len(perm)))


def conjugate(g, h):
    return compose(compose(g, h), inverse(g))


def perm_order(perm):
    unit = identity(len(perm))
    element = perm
    order = 1
    while element != unit:
        element = compose(element, perm)
        order += 1
    return order


def generated_group(*generators):
    unit = identity(len(generators[0]))
    group = {unit}
    waiting = [unit]
    while waiting:
        current = waiting.pop()
        for generator in generators:
            candidate = compose(current, generator)
            if candidate not in group:
                group.add(candidate)
                waiting.append(candidate)
    return frozenset(group)


def left_coset(g, subgroup):
    return frozenset(compose(g, h) for h in subgroup)


def additive_coset(g, subgroup, modulus):
    return frozenset((g + h) % modulus for h in subgroup)


def matrix(t):
    return ((1, t), (0, 1))


def matrix_product(left, right):
    return tuple(tuple(sum(a * b for a, b in zip(row, col))
                       for col in zip(*right)) for row in left)


def sylow_candidates(group_order, p):
    remaining = group_order
    while remaining % p == 0:
        remaining //= p
    return [n for n in range(1, remaining + 1) if remaining % n == 0 and n % p == 1]


def act_on_partition(perm, partition):
    return frozenset(frozenset(perm[i - 1] for i in block) for block in partition)


def check_article_shape():
    root = Path(__file__).resolve().parents[3]
    page = json.loads((root / "content/pages/abstract-algebra-1.json").read_text(encoding="utf-8"))
    assert len(page["exercises"]) == 12
    for i, item in enumerate(page["exercises"], 1):
        question, answer, check = item["description"].splitlines()
        assert question.startswith(f"AA1-E{i:02d}｜题目：")
        assert answer.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_article_shape()
    s4 = list(permutations(identity(4)))
    point = (1, 3)
    images = [(g[point[0] - 1], g[point[1] - 1]) for g in s4]
    stabilizer = [g for g, image in zip(s4, images) if image == point]
    assert set(stabilizer) == {identity(4), from_cycles(4, (2, 4))}
    assert len(s4) == 24 and set(images) == set(permutations(identity(4), 2))
    assert all(images.count(pair) == 2 for pair in set(images))
    assert conjugate(from_cycles(4, (1, 2)), from_cycles(4, (2, 4))) == from_cycles(4, (1, 4))
    print("lesson: |S4|=24, stabilizer order 2, ordered-pair orbit size 12")

    assert matrix_product(matrix(-3), matrix(5)) == matrix(2)
    result = matrix(0)
    for _ in range(4):
        result = matrix_product(result, matrix(2))
    assert result == matrix(8)
    assert matrix_product(matrix(5), matrix(-5)) == matrix(0)
    print("AA1-E01: A_-3 A_5=A_2, A_2^4=A_8, A_5 inverse=A_-5")

    residues = {(k * 12) % 18 for k in range(18)}
    assert residues == {0, 6, 12}
    assert [(k * 12) % 18 for k in (1, 2, 3)] == [12, 6, 0]
    assert [k for k in range(18) if (6 * k) % 18 == 0] == [0, 3, 6, 9, 12, 15]
    print("AA1-E02: order 3 and subgroup {0,6,12}; 6x=0 has six solutions")

    sigma, tau = from_cycles(4, (1, 3, 4)), from_cycles(4, (1, 2), (3, 4))
    assert compose(sigma, tau) == from_cycles(4, (1, 2, 3))
    assert compose(tau, sigma) == from_cycles(4, (1, 4, 2))
    assert inverse(sigma) == from_cycles(4, (1, 4, 3))
    print("AA1-E03: sigma tau=(123), tau sigma=(142), sigma inverse=(143)")

    s3 = list(permutations(identity(3)))
    s, t, u = from_cycles(3, (1, 2)), from_cycles(3, (2, 3)), from_cycles(3, (1, 3))
    h = {identity(3), s}
    first, second, third = [left_coset(g, h) for g in (identity(3), t, u)]
    assert (first, second, third) == (
        frozenset(h), frozenset({t, from_cycles(3, (1, 3, 2))}),
        frozenset({u, from_cycles(3, (1, 2, 3))}),
    )
    assert {left_coset(g, h) for g in s3} == {first, second, third}
    right = {compose(k, t) for k in h}
    assert right == {t, from_cycles(3, (1, 2, 3))} and right != second
    print("AA1-E04: three left cosets; (23)H differs from H(23)")

    f = lambda x: (2 * x) % 8
    assert all(f(x + 12) == f(x) for x in range(12))
    assert all(f((x + y) % 12) == (f(x) + f(y)) % 8 for x in range(12) for y in range(12))
    kernel = {x for x in range(12) if f(x) == 0}
    assert kernel == {0, 4, 8} and {f(x) for x in range(12)} == {0, 2, 4, 6}
    assert len({additive_coset(x, kernel, 12) for x in range(12)}) == 4 and f(7) == 6
    print("AA1-E05: kernel {0,4,8}, image {0,2,4,6}, four quotient classes")

    subgroup = {0, 5, 10}
    assert additive_coset(3, subgroup, 15) == additive_coset(13, subgroup, 15)
    assert additive_coset(8, subgroup, 15) == additive_coset(3, subgroup, 15)
    assert additive_coset(3 + 8, subgroup, 15) == additive_coset(13 + 3, subgroup, 15)
    assert additive_coset(11, subgroup, 15) == {1, 6, 11}
    assert len({additive_coset(x, subgroup, 15) for x in range(15)}) == 5
    print("AA1-E06: both sums give {1,6,11}; quotient order 5")

    transposition = from_cycles(4, (1, 4))
    conjugates = {conjugate(g, transposition) for g in s4}
    fixed = {g for g in s4 if conjugate(g, transposition) == transposition}
    assert conjugates == {from_cycles(4, pair) for pair in combinations(identity(4), 2)}
    assert fixed == {identity(4), from_cycles(4, (1, 4)),
                     from_cycles(4, (2, 3)), from_cycles(4, (1, 4), (2, 3))}
    assert len(conjugates) * len(fixed) == 24
    print("AA1-E07: six conjugate transpositions; centralizer order 4")

    translate = lambda a, x: (a + x) % 3
    for x in range(3):
        assert translate(0, x) == x
        assert {translate(a, x) for a in range(6)} == {0, 1, 2}
        assert {a for a in range(6) if translate(a, x) == x} == {0, 3}
        for a in range(6):
            assert translate(a + 6, x) == translate(a, x)
            for b in range(6):
                assert translate((a + b) % 6, x) == translate(a, translate(b, x))
    assert translate(5, 2) == 1
    print("AA1-E08: all orbits size 3, stabilizers {0,3}; 5 sends 2 to 1")

    assert sylow_candidates(153, 3) == [1]
    assert sylow_candidates(153, 17) == [1]
    print("AA1-E09: order 153 gives n_3=n_17=1")

    assert sylow_candidates(992, 31) == [1, 32]
    assert sylow_candidates(992, 2) == [1, 31]
    occupied = 32 * (31 - 1)
    assert occupied == 960 and 992 - occupied == 32
    print("AA1-E10: n_31=1 or 32; if 32 then the 32 remaining elements give the unique Sylow 2")

    s5 = list(permutations(identity(5)))
    elements_order5 = [g for g in s5 if perm_order(g) == 5]
    assert len(s5) == 120 and len(elements_order5) == 24
    assert len({generated_group(g) for g in elements_order5}) == 6
    sylow2 = set()
    vertices = set(identity(5))
    for fixed in vertices:
        others = vertices - {fixed}
        first_vertex = min(others)
        for partner in sorted(others - {first_vertex}):
            pair = frozenset({first_vertex, partner})
            pairing = frozenset({pair, frozenset(others - pair)})
            stabilizer = frozenset(g for g in s5 if g[fixed - 1] == fixed
                                   and act_on_partition(g, pairing) == pairing)
            assert len(stabilizer) == 8
            assert {i for i in vertices if all(g[i - 1] == i for g in stabilizer)} == {fixed}
            sylow2.add(stabilizer)
    assert len(sylow2) == 15 and sylow_candidates(120, 2) == [1, 3, 5, 15]
    print("AA1-E11: S5 has 6 Sylow 5 groups and 15 Sylow 2 groups")

    cosets = [first, second, third]
    rho = {
        g: tuple(cosets.index(frozenset(compose(g, k) for k in coset)) + 1 for coset in cosets)
        for g in s3
    }
    assert rho[s] == (1, 3, 2) and rho[t] == (2, 1, 3)
    assert set(rho.values()) == set(s3)
    for a in s3:
        for b in s3:
            assert rho[compose(a, b)] == compose(rho[a], rho[b])
    assert {g for g in s3 if rho[g] == identity(3)} == {identity(3)}
    print("AA1-E12: (12) acts as (BC), (23) as (AB); image 6, kernel trivial")

    subset = {1, 3}
    orbit = {tuple(sorted(g[i - 1] for i in subset)) for g in s4}
    fixed = {g for g in s4 if {g[i - 1] for i in subset} == subset}
    assert len(orbit) == 6 and len(fixed) == 4 and len(orbit) * len(fixed) == len(s4)
    assert from_cycles(4, (1, 3)) in fixed and from_cycles(4, (1, 3)) not in stabilizer
    print("project: unordered pair orbit 6, stabilizer 4, swap (13) fixes only the subset")


if __name__ == "__main__":
    main()
