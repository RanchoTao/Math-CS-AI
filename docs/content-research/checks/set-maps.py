"""Check each exercise and lesson reference using finite sets and arrow tables."""

from collections import Counter
from itertools import combinations, product


def report(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def subsets(elements):
    return [set(part) for size in range(len(elements) + 1) for part in combinations(elements, size)]


def all_maps(domain, codomain):
    for outputs in product(codomain, repeat=len(domain)):
        yield dict(zip(domain, outputs, strict=True))


def properties(mapping, codomain):
    outputs = list(mapping.values())
    attained = set(outputs)
    assert attained <= set(codomain)
    return len(outputs) == len(attained), attained == set(codomain)


def relation_properties(domain, pairs):
    reflexive = all((x, x) in pairs for x in domain)
    symmetric = all((y, x) in pairs for x, y in pairs)
    transitive = all((x, z) in pairs for x, y, z in product(domain, repeat=3)
                     if (x, y) in pairs and (y, z) in pairs)
    return reflexive, symmetric, transitive


def class_of(domain, pairs, representative):
    return frozenset(x for x in domain if (x, representative) in pairs)


def is_map(domain, codomain, pairs):
    if not pairs <= set(product(domain, codomain)):
        return False
    first_occurrences = Counter(x for x, _ in pairs)
    return all(first_occurrences[x] == 1 for x in domain)


def lesson_checks():
    count = 0
    for domain_size, codomain_size in product(range(4), repeat=2):
        domain, codomain = range(domain_size), range(codomain_size)
        for f in all_maps(domain, codomain):
            inverses = []
            for g in all_maps(codomain, domain):
                if all(g[f[a]] == a for a in domain) and all(f[g[b]] == b for b in codomain):
                    inverses.append(g)
            injective, surjective = properties(f, codomain)
            assert len(inverses) == int(injective and surjective)
            count += 1
    report("lesson inverse existence and uniqueness cases", count, 60)

    labels = ("r1", "r2", "s1", "t1", "t2", "t3")
    pairs = {(x, y) for x, y in product(labels, repeat=2) if x[0] == y[0]}
    assert all(relation_properties(labels, pairs))
    q = {x: class_of(labels, pairs, x) for x in labels}
    classes = set(q.values())
    h = {group: next(iter(group))[0] for group in classes}
    assert all(all(x[0] == first for x in group) for group, first in h.items())
    inverse = {first: group for group, first in h.items()}
    assert all(inverse[h[group]] == group for group in classes)
    assert all(h[inverse[first]] == first for first in "rst")
    report("example three classes", sorted(sorted(group) for group in classes), [["r1", "r2"], ["s1"], ["t1", "t2", "t3"]])
    report("example q and h properties", (properties(q, classes), properties(h, "rst")), ((False, True), (True, True)))
    report("example inverse of t", sorted(inverse["t"]), ["t1", "t2", "t3"])

    report("misconceptions empty-set sizes", (len(set()), len({frozenset()})), (0, 1))
    singleton = {"a": "b"}
    report("misconception same arrow two codomains", (properties(singleton, "b"), properties(singleton, "bc")), ((True, True), (True, False)))
    sharing = {"a": "r", "b": "r"}
    report("misconception non-invertible map preimage", sorted(x for x in sharing if sharing[x] == "r"), ["a", "b"])
    report("misconception same class with two representatives", q["r1"] == q["r2"], True)


def set_and_relation_exercises():
    universe, a, b = set(range(1, 10)), {1, 3, 5, 7}, {3, 4, 7, 8}
    result = tuple(map(sorted, (a | b, a & b, a - b, universe - (a | b))))
    report("SM-E01 union/intersection/difference/complement", result, ([1, 3, 4, 5, 7, 8], [3, 7], [1, 5], [2, 6, 9]))

    universe, a, b = set("abcde"), set("ac"), set("bcd")
    result = tuple(map(sorted, (a | b, universe - a, universe - b, universe - (a | b), (universe - a) & (universe - b))))
    report("SM-E02 example", result, (list("abcd"), list("bde"), list("ae"), ["e"], ["e"]))
    all_subsets = subsets("abcde")
    count = 0
    for left, right in product(all_subsets, repeat=2):
        assert universe - (left | right) == (universe - left) & (universe - right)
        count += 1
    report("SM-E02 finite identity checks", count, 1024)

    a, b = (0, 1), "rst"
    relations = ({(0, "r"), (0, "t"), (1, "s")}, {(0, "r")}, {(0, "s"), (1, "s")})
    result = (len(set(product(a, b))), [is_map(a, b, relation) for relation in relations], sorted({y for _, y in relations[-1]}))
    report("SM-E03 product size/valid arrows/range", result, (6, [False, False, True], ["s"]))

    domain = "abc"
    relation = {(x, x) for x in domain} | {("a", "b"), ("b", "a"), ("b", "c"), ("c", "b")}
    report("SM-E04 reflexive/symmetric/transitive", relation_properties(domain, relation), (True, True, False))
    missing = set(product(domain, repeat=2)) - relation
    assert all(not all(relation_properties(domain, relation | {pair})) for pair in missing)
    completed = relation | missing
    report("SM-E04 required pairs/completed size/properties", (sorted(missing), len(completed), relation_properties(domain, completed)), ([("a", "c"), ("c", "a")], 9, (True, True, True)))

    domain = range(8)
    pairs = {(x, y) for x, y in product(domain, repeat=2) if x % 3 == y % 3}
    q = {x: class_of(domain, pairs, x) for x in domain}
    quotient = set(q.values())
    report("SM-E05 class of four/quotient/injective-surjective", (sorted(q[4]), sorted(map(sorted, quotient)), properties(q, quotient)), ([1, 4, 7], [[0, 3, 6], [1, 4, 7], [2, 5]], (False, True)))
    report("SM-E06 classes of zero and six", (sorted(q[0]), sorted(q[6])), ([0, 3, 6], [0, 3, 6]))

    small = tuple(range(3))
    equivalent = 0
    for relation in subsets(list(product(small, repeat=2))):
        if all(relation_properties(small, relation)):
            classes = {x: class_of(small, relation, x) for x in small}
            for x, y in product(small, repeat=2):
                assert (classes[x] == classes[y]) == ((x, y) in relation)
                assert not (classes[x] & classes[y]) or classes[x] == classes[y]
            equivalent += 1
    report("SM-E06 equivalence relations checked on three elements", equivalent, 5)


def function_exercises():
    f = {"a": 2, "b": 4, "c": 6}
    target_one, target_two = {2, 4, 6}, {0, 2, 4, 6}
    result = (properties(f, target_one), properties(f, target_two), dict((y, x) for x, y in f.items()))
    report("SM-E07 properties and first inverse", result, ((True, True), (True, False), {2: "a", 4: "b", 6: "c"}))

    f = {1: "u", 2: "v", 3: "v", 4: "w"}
    image = sorted({f[x] for x in (1, 3)})
    preimage = sorted(x for x, y in f.items() if y in "vw")
    empty_preimage = [x for x, y in f.items() if y in set()]
    report("SM-E08 image/preimage/empty preimage/properties", (image, preimage, empty_preimage, properties(f, "uvw")), (["u", "v"], [2, 3, 4], [], (False, True)))

    f, g = dict(enumerate("qrp")), {"p": "α", "q": "β", "r": "α"}
    composite = {x: g[y] for x, y in f.items()}
    report("SM-E09 outputs/properties/reversed compatibility", (list(composite.values()), properties(composite, "αβ"), set(g.values()) <= set(f)), (["β", "α", "α"], (False, True), False))

    h = {-2: "黄", 0: "赤", 3: "蓝", 5: "绿"}
    inverse = {y: x for x, y in h.items()}
    assert all(inverse[h[x]] == x for x in h)
    assert all(h[inverse[y]] == y for y in inverse)
    report("SM-E10 inverse and two round trips", (inverse, (h[3], inverse[h[3]]), (inverse["绿"], h[inverse["绿"]])), ({"黄": -2, "赤": 0, "蓝": 3, "绿": 5}, ("蓝", 3), (5, "绿")))

    f, left, right = {"a": "p", "b": "p", "c": "q"}, set("ac"), set("bc")
    image_of_intersection = {f[x] for x in left & right}
    intersection_of_images = {f[x] for x in left} & {f[x] for x in right}
    report("SM-E11 strict inclusion counterexample", (sorted(image_of_intersection), sorted(intersection_of_images)), (["q"], ["p", "q"]))
    count = 0
    for codomain in ("pq", "pqr"):
        for f in all_maps("abc", codomain):
            for left, right in product(subsets("abc"), repeat=2):
                lhs = {f[x] for x in left & right}
                rhs = {f[x] for x in left} & {f[x] for x in right}
                assert lhs <= rhs
                if properties(f, codomain)[0]:
                    assert lhs == rhs
                count += 1
    report("SM-E11 finite map-and-subset checks", count, 2240)

    actual = []
    for domain, codomain in (((), ()), ((), "r"), ("p", ())):
        maps = list(all_maps(domain, codomain))
        actual.append((len(maps), [properties(f, codomain) for f in maps]))
    report("SM-E12 function counts and properties", actual, [(1, [(True, True)]), (1, [(True, False)]), (0, [])])


if __name__ == "__main__":
    lesson_checks()
    set_and_relation_exercises()
    function_exercises()
    print("PASS: lesson and all 12 exercise checks")
