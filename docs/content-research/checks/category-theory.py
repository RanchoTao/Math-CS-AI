"""Verify finite examples and exercises for Category Theory."""
from itertools import product
from math import gcd, lcm


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(label, actual, flush=True)


def inverse_image(function, subset):
    return {x for x, y in function.items() if y in subset}


def compose_permutations(f, g):
    return tuple(f[i - 1] for i in g)


def inverse_permutation(f):
    return tuple(f.index(i) + 1 for i in range(1, len(f) + 1))


def main():
    a = ("a", "b", "c")
    f = dict(enumerate(("a", "b", "c", "a")))
    g = dict(zip("pqr", (2, 0, 1)))
    identity = {x: x for x in a}
    select = {"b", "c"}
    f_image = inverse_image(f, select)
    first = inverse_image(g, f_image)
    second = inverse_image({x: f[z] for x, z in g.items()}, select)
    check("Example", (f_image, first, second, inverse_image(identity, select)),
          ({1, 2}, {"p", "r"}, {"p", "r"}, {"b", "c"}))

    carrier = range(3)
    add = lambda x, y: (x + y) % 3
    triples = sum(add(add(x,y),z) == add(x,add(y,z)) for x,y,z in product(carrier, repeat=3))
    unit = all(add(x, 0) == x == add(0, x) for x in carrier)
    check("CT-E01", (add(2, 2), triples, unit), (1, 27, True))

    objects = (1, 2, 3, 6)
    arrows = [(x, y) for x, y in product(objects, repeat=2) if y % x == 0]
    forward = all((x, 6) in arrows for x in objects)
    backward = all((6, x) in arrows for x in objects)
    check("CT-E02 (arrow count, forward and backward natural-transformation counts)",
          (len(arrows), int(forward), int(backward)), (9, 1, 0))
    g, h = (2, 1, 3), (1, 3, 2)
    gh = compose_permutations(g, h)
    check("CT-E03 (gh, inverse of gh, product of the two inverses)",
          (gh, inverse_permutation(gh), compose_permutations(inverse_permutation(g), inverse_permutation(h))),
          ((2, 3, 1), (3, 1, 2), (2, 3, 1)))

    k, h = (0, 1, 1), (0, 2)
    check("CT-E04", (len(list(product(range(2), repeat=3))), len(list(product(range(2), repeat=2))),
                     tuple(k[x] for x in h)), (8, 4, (0, 1)))
    pairs = tuple(product(carrier, repeat=2))
    delta = lambda x: (x, x)
    projection = lambda pair: pair[0]
    check("CT-E05", ([projection(delta(x)) for x in carrier], len(pairs),
                     len({delta(projection(pair)) for pair in pairs})), ([0, 1, 2], 9, 3))
    functions = list(product(("a", "b"), repeat=2))
    f = {"a": 2, "b": 5}
    check("CT-E06", (len(functions), tuple(f[x] for x in ("b", "a"))), (4, (5, 2)))
    check("CT-E07", (sum(1 for _ in product(range(3), repeat=2)), sum(1 for _ in product(range(2), repeat=3))),
          (9, 8))

    meet, join = gcd(6, 10), lcm(6, 10)
    for x in range(1, 121):
        assert (6 % x == 0 and 10 % x == 0) == (meet % x == 0)
        assert (x % 6 == 0 and x % 10 == 0) == (x % join == 0)
    check("CT-E08 (meet, join, finite illustration length)", (meet, join, x), (2, 30, 120))

    maps = list(product(range(5), repeat=2))
    assigned = {"a": 2, "b": 3}
    evaluate = lambda letters: sum(assigned[c] for c in letters) % 5
    check("CT-E09", (evaluate("abbaa"), evaluate(""), len(maps)), (2, 0, 25))
    word = "aba"
    lifted = [(c,) for c in word]
    flattened = "".join(c for part in lifted for c in part)
    check("CT-E10", (flattened, sum([4]) % 5), ("aba", 4))

    functions_seen = points_seen = 0
    for n, m in product(range(4), repeat=2):
        for f in product(range(m), repeat=n):
            functions_seen += 1
            for x in range(n):
                points_seen += 1
                assert tuple(f[i] for i in delta(x)) == delta(f[x])
    swap = (1, 0)
    check("CT-E11 (functions, applications, naturality failure)",
          (functions_seen, points_seen, tuple(swap[i] for i in (0, 0)), (swap[0], 0)),
          (60, 142, (1, 1), (1, 0)))

    left = (0, 2, 3)
    right = tuple(max(x for x, v in enumerate(left) if v <= y) for y in range(4))
    adj = sum((v <= y) == (x <= right[y]) for (x, v), y in product(enumerate(left), range(4)))
    unit = all(x <= right[y] for x, y in enumerate(left))
    counit = all(left[x] <= y for y, x in enumerate(right))
    check("CT-E12", (right, adj, unit, counit), ((0, 0, 1, 2), 12, True, True))


if __name__ == "__main__":
    main()
