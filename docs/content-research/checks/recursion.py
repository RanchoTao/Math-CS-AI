"""Run the recursion lesson, twelve exercises, and project using the standard library."""

from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from itertools import product


def count_negative(values, lo, hi, trace=None, depth=1):
    length = hi - lo
    if trace is not None:
        trace.append((lo, hi, depth))
    if length == 0:
        return 0
    if length == 1:
        return int(values[lo] < 0)
    middle = (lo + hi) // 2
    return (
        count_negative(values, lo, middle, trace, depth + 1)
        + count_negative(values, middle, hi, trace, depth + 1)
    )


def count_negative_with_gap(values, lo, hi):
    if hi == lo:
        return 0
    if hi - lo == 1:
        return int(values[lo] < 0)
    middle = (lo + hi) // 2
    return count_negative_with_gap(values, lo, middle) + count_negative_with_gap(values, middle + 1, hi)


def hops(n):
    if n < 0:
        raise ValueError("input must be nonnegative")
    if n <= 1:
        return n
    return 1 + hops(n - 2)


def odd_prefix(values, count):
    if count == 0:
        return 0
    return odd_prefix(values, count - 1) + int(values[count - 1] % 2 != 0)


def leaf_stats(tree):
    if type(tree) is int:
        return 1, tree
    count, total = 0, 0
    for child in tree:
        child_count, child_total = leaf_stats(child)
        count += child_count
        total += child_total
    return count, total


def decorate(n):
    if n == 0:
        print("stop")
        return
    print(10 * n)
    decorate(n - 1)
    print(10 * n + 1)


def min_max(values):
    if not values:
        return None

    def visit(lo, hi):
        if hi - lo == 1:
            return values[lo], values[lo]
        middle = (lo + hi) // 2
        left_min, left_max = visit(lo, middle)
        right_min, right_max = visit(middle, hi)
        return min(left_min, right_min), max(left_max, right_max)

    return visit(0, len(values))


def positive_stats(tree):
    if type(tree) is int:
        return (1, tree, 0) if tree > 0 else (0, 0, 0)
    count, total, maximum_child_depth = 0, 0, 0
    for child in tree:
        child_count, child_total, child_depth = positive_stats(child)
        count += child_count
        total += child_total
        maximum_child_depth = max(maximum_child_depth, child_depth)
    return count, total, 1 + maximum_child_depth


def loop_stats(tree):
    pending = [(tree, 0)]
    count, total, maximum_depth = 0, 0, 0
    while pending:
        item, level = pending.pop()
        if type(item) is int:
            maximum_depth = max(maximum_depth, level)
            if item > 0:
                count += 1
                total += item
        else:
            maximum_depth = max(maximum_depth, level + 1)
            for child in item:
                pending.append((child, level + 1))
    return count, total, maximum_depth


def check_lesson():
    values = [4, -3, 0, -2, 5]
    trace = []
    result = count_negative(values, 0, 5, trace)
    assert trace == [(0, 5, 1), (0, 2, 2), (0, 1, 3), (1, 2, 3), (2, 5, 2),
                     (2, 3, 3), (3, 5, 3), (3, 4, 4), (4, 5, 4)]
    leaves = [int(values[lo] < 0) for lo, hi, _ in trace if hi - lo == 1]
    first, second = count_negative(values, 0, 2), count_negative(values, 2, 5)
    assert leaves == [0, 1, 0, 1, 0] and (first, second) == (1, 1)
    assert result == sum(value < 0 for value in values) == 2
    print("lesson: five leaf values 0,1,0,1,0; child counts 1,1; result 2")


def check_exercises():
    entered, returned = [], []

    def f(n):
        entered.append(n)
        result = 5 if n == 0 else 2 * f(n - 1) + 1
        returned.append(result)
        return result

    assert f(3) == 47 and entered == [3, 2, 1, 0] and returned == [5, 11, 23, 47]
    print("RE-E01: calls 3,2,1,0; returns 5,11,23,47")

    bad_path = [5 - 2 * step for step in range(5)]
    assert bad_path == [5, 3, 1, -1, -3]
    assert hops(5) == 3 and hops(4) == 2 and hops(0) == 0
    for n in range(12):
        count, value = 0, n
        while value > 0:
            value -= 2
            count += 1
        assert hops(n) == count
    print("RE-E02: bad path 5,3,1,-1,-3; repaired hops(5)=3, hops(4)=2, hops(0)=0")

    lo, hi = 1, 2
    middle = (lo + hi) // 2
    assert middle == 1 and (lo, middle) == (1, 1) and (middle, hi) == (lo, hi)
    assert count_negative([0, -2, 4], 0, 3) == 1
    print("RE-E03: midpoint 1; unshrunk [1,2); fixed count 1")

    values = [7, 0, 2, -1, 4]
    assert odd_prefix(values, 4) == 2
    for count in range(len(values) + 1):
        assert odd_prefix(values, count) == sum(value % 2 != 0 for value in values[:count])
    print("RE-E04: prefix count 2; all given bounds match loop")

    tree = [4, [], [-2, [7, 0]], [-3]]
    assert tuple(map(leaf_stats, tree)) == ((1, 4), (0, 0), (3, 5), (1, -3))
    assert leaf_stats(tree) == (5, 6)
    assert leaf_stats([]) == (0, 0) and leaf_stats(0) == (1, 0)
    assert sum([4, -2, 7, 0, -3]) == 6
    print("RE-E05: five leaves with sum 6; empty (0,0); zero leaf (1,0)")

    shared = [1, -4]
    tree = [shared, shared]
    assert tree[0] is tree[1] and leaf_stats(shared) == (2, -3)
    assert leaf_stats(tree) == (4, -6)
    cyclic = []
    cyclic.append(cyclic)
    assert cyclic[0] is cyclic
    print("RE-E06: shared child contributes twice, (4,-6); cycle identified before traversal")

    captured = StringIO()
    with redirect_stdout(captured):
        returned = decorate(3)
    assert returned is None
    assert captured.getvalue().splitlines() == ["30", "20", "10", "stop", "11", "21", "31"]
    print("RE-E07: 30,20,10,stop,11,21,31; return None")

    for length in range(21):
        trace = []
        count_negative([0] * length, 0, length, trace)
        assert len(trace) == (2 * length - 1 if length else 1)
        if length in (0, 6):
            assert len(trace) == (1 if length == 0 else 11)
    print("RE-E08: length 6 -> 11 calls; empty -> 1; checked lengths 0 through 20")

    trace = []
    count_negative([0] * 9, 0, 9, trace)
    lengths = [9]
    while lengths[-1] > 1:
        lengths.append((lengths[-1] + 1) // 2)

    def one_less(n):
        return 1 if n == 1 else 1 + one_less(n - 1)

    assert lengths == [9, 5, 3, 2, 1] and max(depth for _, _, depth in trace) == 5
    assert one_less(9) == 9
    print("RE-E09: split has 5 active frames along 9,5,3,2,1; sequential has 9")

    calls = Counter()

    def routes(n):
        calls[n] += 1
        if n == 0:
            return 2
        if n == 1:
            return 3
        return routes(n - 1) + 2 * routes(n - 2)

    assert routes(4) == 27
    assert calls == {4: 1, 3: 1, 2: 2, 1: 3, 0: 2} and sum(calls.values()) == 9
    assert routes(2) == 7 and routes(3) == 13
    print("RE-E10: weighted recurrence gives 27; 9 calls; parameters 2,1,0 repeat")

    values = [7, -2, 0, 9, -5]
    snapshot = values[:]
    assert min_max(values) == (min(values), max(values)) == (-5, 9)
    assert min_max(values[:2]) == (-2, 7) and min_max(values[2:]) == (-5, 9)
    assert min_max([4, 4]) == (4, 4) and min_max([]) is None and values == snapshot
    print("RE-E11: (-5,9), (4,4), empty None; original list preserved")

    counterexample = [1, 2, -5, 4, 6]
    assert count_negative_with_gap(counterexample, 0, 5) == 0
    assert count_negative(counterexample, 0, 5) == 1
    checked = 0
    for length in range(6):
        for case in product((-2, 0, 3), repeat=length):
            values = list(case)
            assert count_negative(values, 0, length) == sum(value < 0 for value in values)
            checked += 1
    assert checked == 364
    print("RE-E12: faulty 0 vs correct 1; 364 exhaustive cases passed")


def check_project():
    shared = [2, -1]
    for value, expected in (
        ([[-2, 5], [], [0, [3, -4]]], (2, 8, 3)),
        ([], (0, 0, 1)),
        (0, (0, 0, 0)),
        ([shared, shared], (2, 4, 2)),
        ([[[]]], (0, 0, 3)),
    ):
        assert positive_stats(value) == loop_stats(value) == expected
    print("project: (2,8,3) and all empty, leaf, alias, and nested-empty cases passed")


if __name__ == "__main__":
    check_lesson()
    check_exercises()
    check_project()
    print("PASS: recursion")
