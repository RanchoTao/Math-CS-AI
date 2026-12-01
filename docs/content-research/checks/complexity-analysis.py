"""Recalculate counted operations and finite examples for complexity analysis."""

from collections import deque
from fractions import Fraction
from itertools import product


def trace_queue(operations):
    inbox = []
    outbox = []
    actual = []
    potentials = []
    returned = []
    for command, value in operations:
        if command == "put":
            inbox.append(value)
            cost = 1
        else:
            cost = 1
            if not outbox:
                while inbox:
                    outbox.append(inbox.pop())
                    cost += 2
            returned.append(outbox.pop())
        actual.append(cost)
        potentials.append(2 * len(inbox))
    return returned, actual, potentials


def valid_trace(operations):
    size = 0
    for command, _ in operations:
        size += 1 if command == "put" else -1
        if size < 0:
            return False
    return True


def powers_up_to(limit):
    value = 1
    trace = []
    while value <= limit:
        trace.append(value)
        value *= 3
    return trace


def comparison_count(values, target):
    comparisons = 0
    for x in values:
        comparisons += 1
        if x == target:
            return comparisons, True
    return comparisons, False


def peak_space(n, copies=False):
    # A parent owns the child slice until the child returns.
    use = 3 + (n // 2 if copies and n > 1 else 0)
    return use if n == 1 else use + peak_space(n // 2, copies)


def ternary_time(n):
    if n == 1:
        return 2
    return 2 + sum(ternary_time(n // 2) for _ in range(3))


def single_time(n):
    return 4 if n == 1 else n + single_time(n // 2)


def bit_flips(before, after):
    return (before ^ after).bit_count()


def array_copies(n, double):
    capacity = 2
    copied = []
    for filled in range(n):
        if filled == capacity:
            copied.append(filled)
            capacity = capacity * 2 if double else capacity + 2
    return copied, capacity


def main():
    cases = 0
    for size in range(1, 13):
        for commands in product(("put", "take"), repeat=size):
            operations = list(zip(commands, range(size)))
            if not valid_trace(operations):
                continue
            returned, actual, potentials = trace_queue(operations)
            reference = deque()
            expected = []
            for command, value in operations:
                if command == "put":
                    reference.append(value)
                else:
                    expected.append(reference.popleft())
            charged = 3 * commands.count("put") + commands.count("take")
            assert returned == expected
            assert sum(actual) == charged - potentials[-1]
            assert size <= sum(actual) <= 3 * size
            cases += 1
    assert cases == 1911
    print("lesson queue identity and FIFO output:", cases, "legal finite sequences")

    take = ("take", None)
    example = [("put", "a"), ("put", "b"), take, ("put", "c"),
               ("put", "d"), take, take, take]
    trace = trace_queue(example)
    assert trace == (list("abcd"), [1, 1, 5, 1, 1, 1, 5, 1], [2, 4, 0, 2, 4, 4, 0, 0])
    assert sum(trace[1]) == 16 and Fraction(sum(trace[1]), len(example)) == 2
    print("lesson example (returned, actual, potential):", trace, "sum", sum(trace[1]))
    for k in (1, 9, 25):
        _, steps, _ = trace_queue([("put", i) for i in range(k)] + [take])
        assert steps[-1] == 2 * k + 1
        assert sum(steps) == 3 * k + 1

    for n in range(1, 257):
        t = 7 * n**2 + 3 * n + 9
        assert 7 * n**2 <= t <= 19 * n**2 <= 19 * n**3
    for c in (Fraction(1, 1000), Fraction(1, 10), Fraction(1), Fraction(10)):
        n = int(19 / c) + 1
        assert c * n**3 > 19 * n**2 >= 7 * n**2 + 3 * n + 9
    print("CA-E01: witnesses c_lower=7, c_upper=19, n0=1; four cubic lower-bound counterexamples")

    for n in range(1, 50):
        count = sum(1 for i in range(1, n + 1) for _ in range(i + 2))
        assert count == n * (n + 5) // 2
    batches = [i + 2 for i in range(1, 8)]
    assert batches == [3, 4, 5, 6, 7, 8, 9] and sum(batches) == 42
    print("CA-E02:", batches, sum(batches))

    at_80, at_81 = powers_up_to(80), powers_up_to(81)
    assert at_80 == [1, 3, 9, 27] and at_81 == [1, 3, 9, 27, 81]
    for m in range(1, 1025):
        powers = powers_up_to(m)
        assert powers[-1] <= m < 3 * powers[-1]
        assert (m.bit_length() + 1) // 2 <= len(powers) <= m.bit_length()
    print("CA-E03:", at_80, at_81)

    data = [8, 14, 21, 28, 35, 42]
    selected = [comparison_count(data, value) for value in (8, 35, 0)]
    assert selected == [(1, True), (5, True), (6, False)]
    mean = Fraction(3, 4) * Fraction(sum(range(1, 7)), 6) + Fraction(1, 4) * 6
    assert mean == Fraction(33, 8)
    for n in range(1, 30):
        average = Fraction(3, 4) * Fraction(sum(range(1, n + 1)), n) + Fraction(1, 4) * n
        assert average == Fraction(5 * n + 3, 8)
    print("CA-E04:", selected, "weighted mean", mean)

    zero = [0] * 5
    hidden = [0, 0, 0, 1, 0]
    queried = (0, 1, 2, 4)
    assert [zero[i] for i in queried] == [hidden[i] for i in queried]
    assert not any(zero) and any(hidden)
    for bits in product((0, 1), repeat=5):
        count, found = comparison_count(bits, 1)
        assert found == any(bits) and count <= 5
    assert comparison_count(zero, 1) == (5, False)
    print("CA-E05:", zero, hidden, "same four reads and different required answers")

    without_copy, with_copy = peak_space(32), peak_space(32, True)
    assert (without_copy, with_copy) == (18, 49)
    for k in range(11):
        n = 2**k
        assert peak_space(n) == 3 * (k + 1)
        assert peak_space(n, True) - peak_space(n) == n - 1
    print("CA-E06 (view, full slices, additional copy cells):", without_copy, with_copy, 31)

    for k in range(8):
        assert ternary_time(2**k) == 3**(k + 1) - 1
    assert ternary_time(8) == 80 and 3**3 == 27
    print("CA-E07:", ternary_time(8), "27 leaves")

    for k in range(11):
        n = 2**k
        assert single_time(n) == 2 * n + 2
    assert single_time(16) == 34
    print("CA-E08:", single_time(16))

    operations = [("put", "h"), ("put", "i"), take, ("put", "j"), take]
    partial = trace_queue(operations)
    assert partial == (list("hi"), [1, 1, 5, 1, 1], [2, 4, 0, 2, 2])
    assert sum(partial[1]) == 9 and sum(partial[1]) + partial[2][-1] == 11
    print("CA-E09:", partial, "actual/sum charged", 9, 11)

    flips = [bit_flips(i, i + 1) for i in range(5, 13)]
    assert flips == [2, 1, 4, 1, 2, 1, 3, 1] and sum(flips) == 15
    for m in range(1, 200):
        actual = sum(bit_flips(i, i + 1) for i in range(m))
        formula = sum(m // 2**j for j in range(m.bit_length()))
        assert actual == formula and actual < 2 * m
    print("CA-E10:", flips, "sum", sum(flips), "zero-start checked up to 199")

    additive, geometric = array_copies(9, False), array_copies(9, True)
    assert additive == ([2, 4, 6, 8], 10) and sum(additive[0]) == 20
    assert geometric == ([2, 4, 8], 16) and sum(geometric[0]) == 14
    for n in range(3, 500):
        additive_sizes, _ = array_copies(n, False)
        doubling_sizes, _ = array_copies(n, True)
        num_resizes = (n - 1) // 2
        assert sum(additive_sizes) == num_resizes * (num_resizes + 1)
        assert n <= 2 * doubling_sizes[-1]
        assert sum(doubling_sizes) < 2 * n
    print("CA-E11 (fixed increment, doubling):", additive, geometric)

    def cost_a(n):
        return 30 * n + 120

    def cost_b(n):
        return n**2 + 320

    comparison = [(cost_a(n), cost_b(n)) for n in (9, 15, 21)]
    smaller_b = [n for n in range(1, 26) if cost_b(n) < cost_a(n)]
    ties = [n for n in range(1, 26) if cost_b(n) == cost_a(n)]
    assert comparison == [(390, 401), (570, 545), (750, 761)]
    assert smaller_b == list(range(11, 20)) and ties == [10, 20]
    for n in range(1, 101):
        assert cost_b(n) - cost_a(n) == (n - 10) * (n - 20)
    print("CA-E12:", comparison, "B wins at", smaller_b, "ties", ties)
    print("PASS: lesson and all 12 exercise checks")


if __name__ == "__main__":
    main()
