"""Check finite set operations and exact numerical examples for point-set topology."""

from fractions import Fraction
from itertools import combinations, product


def subsets(items):
    items = tuple(items)
    return [frozenset(subset) for size in range(len(items) + 1)
            for subset in combinations(items, size)]


def set_family(*members):
    return {frozenset(member) for member in members}


def describe(family):
    return sorted(("".join(sorted(s)) or "empty" for s in family), key=lambda s: (len(s), s))


def is_topology(points, opens):
    return (frozenset() in opens and points in opens
            and all((a | b) in opens and (a & b) in opens
                    for a, b in product(opens, repeat=2)))


def is_basis(points, basis):
    return frozenset().union(*basis) == points and all(
        any(x in c and c <= (a & b) for c in basis)
        for a, b in product(basis, repeat=2)
        for x in a & b
    )


def interior(subset, opens):
    return frozenset().union(*(u for u in opens if u <= subset))


def closure(subset, points, opens):
    return points - interior(points - subset, opens)


def preimage(function, target_subset):
    return frozenset(x for x, y in function.items() if y in target_subset)


def is_continuous(function, domain_opens, target_opens):
    return all(preimage(function, u) in domain_opens for u in target_opens)


def is_hausdorff(points, opens):
    return all(any(x in u and y in v and not (u & v)
                   for u, v in product(opens, repeat=2))
               for x, y in combinations(points, 2))


def is_connected(points, opens):
    return not any(u and u != points and points - u in opens for u in opens)


def quotient_opens(function, target_points, domain_opens):
    return {u for u in subsets(target_points) if preimage(function, u) in domain_opens}


def factor(function, quotient):
    result = {}
    for point, label in quotient.items():
        value = function[point]
        if label in result and result[label] != value:
            return None
        result[label] = value
    return result


def triangle(t):
    if 0 <= t <= 1:
        return (2*t, 0)
    if 1 < t <= 2:
        return (4 - 2*t, t - 1)
    if 2 < t <= 3:
        return (0, 3 - t)
    raise ValueError("Triangle parameter outside [0,3]")


def report(label, result):
    print(f"{label}: {result}")


def main():
    assert [triangle(t) for t in range(4)] == [(0, 0), (2, 0), (0, 1), (0, 0)]
    assert (2*1, 0) == (4 - 2*1, 1 - 1)
    assert (4 - 2*2, 2 - 1) == (0, 3 - 2)
    midpoints = [triangle(Fraction(t, 2)) for t in (1, 3, 5)]
    assert midpoints == [(1, 0), (1, Fraction(1, 2)), (0, Fraction(1, 2))]
    sample = [Fraction(t, 28) for t in range(85)]
    assert len({triangle(t) for t in sample}) == len(sample) - 1
    report("Lesson", f"vertices=(0,0),(2,0),(0,1),(0,0); midpoint images={midpoints}")

    x = frozenset("abc")
    t1 = set_family("", "a", "ab", "abc")
    t2 = set_family("", "ab", "bc", "abc")
    assert is_topology(x, t1) and not is_topology(x, t2)
    assert frozenset("ab") & frozenset("bc") == frozenset("b")
    assert frozenset("b") not in t2
    report("PT-E01", "tau1 is a topology; tau2 missing intersection {b}")

    basis = set_family("a", "b", "ab", "bc")
    assert is_basis(x, basis)
    generated = {frozenset().union(*collection) for collection in subsets(basis)}
    assert generated == set_family("", "a", "b", "ab", "bc", "abc")
    assert is_topology(x, generated)
    a = frozenset("b")
    inner, outer = interior(a, generated), closure(a, x, generated)
    assert inner == frozenset("b") and outer == frozenset("bc")
    assert outer - inner == frozenset("c")
    report("PT-E02", f"6 opens={describe(generated)}; interior=b, closure=bc, boundary=c")

    y = frozenset("ac")
    subspace = {y & u for u in t1}
    assert subspace == set_family("", "a", "ac") and y not in t1
    assert closure(frozenset("a"), x, t1) == x
    assert closure(frozenset("a"), y, subspace) == y
    report("PT-E03", f"subspace opens={describe(subspace)}; closures=abc and ac")

    low, high = -2, 4
    decoded = (Fraction(low + 2, 3), Fraction(high + 2, 3))
    assert decoded == (0, 2)
    for t in map(lambda n: Fraction(n, 13), range(-60, 60)):
        image = 3*t - 2
        assert (low < image < high) == (decoded[0] < t < decoded[1])
        assert (image + 2)/3 == t
    report("PT-E04", f"preimage interval endpoints={decoded}; inverse composition verified")

    x = frozenset("012")
    discrete = set(subsets(x))
    target = set_family("", "0", "01", "012")
    identity = {p: p for p in x}
    assert is_continuous(identity, discrete, target)
    assert not is_continuous(identity, target, discrete)
    assert preimage(identity, frozenset("2")) not in target
    assert {u for u in target if "2" in u} == {x}
    assert not is_hausdorff(x, target)
    for family in subsets(discrete):
        if frozenset().union(*family) == x:
            subcover = {next(u for u in family if p in u) for p in x}
            assert len(subcover) <= 3 and frozenset().union(*subcover) == x
    report("PT-E05", "forward continuous, inverse fails at {2}; compact three-point source")

    indices = [1, 3, 6]
    missed = Fraction(1, 2*(max(indices) + 2))
    assert missed == Fraction(1, 16)
    assert all(0 < missed <= Fraction(1, n + 2) for n in indices)
    for point in (Fraction(1), Fraction(1, 16), Fraction(3, 190)):
        n = (1/point).__floor__() + 1
        assert Fraction(1, n + 2) < point <= 1
    report("PT-E06", f"sets with indices {indices} miss {missed}")

    sequence = [triangle(3 - Fraction(1, n)) for n in (2, 4, 8, 16)]
    assert sequence == [(0, Fraction(1, n)) for n in (2, 4, 8, 16)]
    assert all(y > 0 for _, y in sequence)
    assert triangle(0) == (0, 0) and triangle(Fraction(1, 2)) == (1, 0)
    for n in (2, 4, 8):
        right_endpoint = 3 - Fraction(1, n)
        later_point = 3 - Fraction(1, 2*n)
        assert right_endpoint < later_point < 3
    report("PT-E07", f"vertical-edge points excluded from image neighborhood={sequence}")

    assert -2 <= -1 < 0 < 2 <= 3
    segment = lambda t: -1 + 3*t
    assert segment(Fraction(0)) == -1 and segment(Fraction(1)) == 2
    assert segment(Fraction(1, 3)) == 0
    assert all(-2 <= segment(Fraction(n, 11)) <= 3 for n in range(12))
    report("PT-E08", "linear path from -1 to 2 crosses missing point 0 at t=1/3")

    x, y = frozenset("ab"), frozenset("01")
    x_opens, y_opens = set_family("", "a", "ab"), set(subsets(y))
    rectangles = {frozenset(product(u, v)) for u, v in product(x_opens, y_opens)}
    product_opens = {frozenset().union(*rects) for rects in subsets(rectangles)}
    slices = {frozenset({(p, "0") for p in left} | {(p, "1") for p in right})
              for left, right in product(x_opens, repeat=2)}
    assert slices == product_opens and len(product_opens) == 9
    assert frozenset({("a", "0"), ("a", "1"), ("b", "1")}) in product_opens
    assert frozenset({("a", "0"), ("b", "1")}) not in product_opens
    report("PT-E09", "9 opens; U is open and D is not open")

    for n in range(-31, 32):
        z = Fraction(n, 8)
        rectangular = -2 < z < 3 and 1 < abs(z) < 2
        split_intervals = -2 < z < -1 or 1 < z < 2
        assert rectangular == split_intervals
    report("PT-E10", "rectangle preimage=(-2,-1) union (1,2)")

    domain = frozenset("abcd")
    labels = frozenset("PQR")
    opens = set_family("", "a", "ab", "abc", "abcd")
    q = {"a": "P", "c": "P", "b": "Q", "d": "R"}
    q_opens = quotient_opens(q, labels, opens)
    assert is_topology(domain, opens) and is_topology(labels, q_opens)
    assert q_opens == set_family("", "PQ", "PQR")
    assert frozenset("a") in opens and frozenset("P") not in q_opens
    assert preimage(q, frozenset("P")) == frozenset("ac")
    assert is_continuous(q, opens, q_opens)
    report("PT-E11", f"quotient opens={describe(q_opens)}; q(a) is not an open singleton")

    target_open = set_family("", "1", "01")
    values = {"a": "1", "b": "1", "c": "1", "d": "0"}
    g = factor(values, q)
    assert g == {"P": "1", "Q": "1", "R": "0"} and is_continuous(g, q_opens, target_open)
    edit_b = factor({**values, "b": "0"}, q)
    assert edit_b == {"P": "1", "Q": "0", "R": "0"}
    assert not is_continuous(edit_b, q_opens, target_open)
    assert factor({**values, "c": "0"}, q) is None
    report("PT-E12", "original: factors continuously; b edit: not continuous; c edit: no factor")

    alternative = {"a": "P", "b": "P", "c": "Q", "d": "R"}
    next_opens = quotient_opens(alternative, labels, opens)
    assert next_opens == set_family("", "P", "PQ", "PQR")
    assert {labels - u for u in q_opens} == set_family("", "R", "PQR")
    assert {labels - u for u in next_opens} == set_family("", "R", "QR", "PQR")
    assert all(is_connected(labels, space) and not is_hausdorff(labels, space)
               for space in (q_opens, next_opens))
    report("Project", f"alternative opens={describe(next_opens)}; both connected and non-Hausdorff")


if __name__ == "__main__":
    main()
