"""Recalculate procedural examples and exercise outputs in Python."""

from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
from subprocess import run
from sys import executable
from tempfile import TemporaryDirectory


def step(level, hits, delta, cap):
    raw = level + delta
    next_level = max(0, min(cap, raw))
    if next_level != raw:
        hits += 1
    return next_level, hits


def original_trace(deltas, start, cap):
    level, hits = start, 0
    trace = [(level, hits)]
    proposals = []
    for delta in deltas:
        raw = level + delta
        proposals.append(raw)
        if raw < 0:
            level = 0
            hits += 1
        elif raw > cap:
            level = cap
            hits += 1
        else:
            level = raw
        trace.append((level, hits))
    return proposals, trace


def extracted_trace(deltas, start, cap):
    level, hits = start, 0
    trace = [(level, hits)]
    for delta in deltas:
        level, hits = step(level, hits, delta, cap)
        trace.append((level, hits))
    return trace


def playback(state, deltas, cap):
    level, hits = state
    for delta in deltas:
        level, hits = step(level, hits, delta, cap)
    return level, hits


def check_module_entry():
    with TemporaryDirectory(prefix="atlas-procedures-") as directory:
        root = Path(directory)
        (root / "meter.py").write_text(
            "def level_text(level):\n"
            "    return 'L' + str(level)\n\n"
            "if __name__ == '__main__':\n"
            "    print(level_text(4))\n",
            encoding="utf-8",
        )
        (root / "demo.py").write_text(
            "from meter import level_text\n"
            "print(level_text(1))\n",
            encoding="utf-8",
        )
        commands = [("meter.py",), ("demo.py",), ("-c", "import meter")]
        output = []
        for arguments in commands:
            process = run(
                [executable, "-B", "-X", "utf8", *arguments],
                cwd=root,
                check=True,
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            output.append(process.stdout)
        assert output == ["L4\n", "L1\n", ""]
        return output


def main():
    checked = 0
    for cap in range(1, 6):
        for start in range(cap + 1):
            for count in range(5):
                for commands in product(range(-3, 4), repeat=count):
                    deltas = list(commands)
                    proposals, trace = original_trace(deltas, start, cap)
                    assert extracted_trace(deltas, start, cap) == trace
                    assert deltas == list(commands)
                    assert all(0 <= level <= cap for level, _ in trace)
                    assert trace[-1][1] == sum(raw < 0 or raw > cap for raw in proposals)
                    checked += 1
    assert checked == 56020
    print("lesson refactor:", checked, "inputs with identical complete traces")

    example = [5, 3, -12, 2, -2]
    proposals, trace = original_trace(example, 4, 9)
    assert proposals == [9, 12, -3, 2, 0]
    assert trace == [(4, 0), (9, 0), (9, 1), (0, 2), (2, 2), (0, 2)]
    assert extracted_trace(example, 4, 9) == trace
    print("lesson example (raw, states):", proposals, trace[1:])

    calls = []

    def boost(amount):
        calls.append(("boost", amount))
        return amount + 3

    def mix(value):
        calls.append(("mix", value))
        return boost(value * 2) - 1

    first, composed = mix(4), boost(mix(1))
    assert (first, composed) == (10, 7)
    assert calls == [("mix", 4), ("boost", 8), ("mix", 1), ("boost", 2), ("boost", 4)]
    print("PP-E01 (inputs, returns):", calls, first, composed)

    def mark(n):
        print(n + 1)

    def score(n):
        return n + 1

    shown = StringIO()
    with redirect_stdout(shown):
        returned = mark(6)
    assert shown.getvalue() == "7\n" and returned is None
    doubled = StringIO()
    with redirect_stdout(doubled):
        print(score(6) * 2)
    assert doubled.getvalue() == "14\n" and score(6) == 7
    print("PP-E02 (shown, result, doubled output):", shown.getvalue().strip(), returned,
          doubled.getvalue().strip())

    def reduce_limit(limit):
        limit -= 2
        return limit

    limit = 6
    first, second = reduce_limit(limit), reduce_limit(limit)
    chained = reduce_limit(first)
    assert (limit, first, second, chained) == (6, 4, 4, 2)
    print("PP-E03 (outer value, fresh returns, chained return):", limit, first, second, chained)

    def add_tag(items):
        items.append(8)
        items = [13]
        return items

    items = [2, 5]
    mirror = items
    output = add_tag(items)
    assert items is mirror and output is not items
    assert (items, mirror, output) == ([2, 5, 8], [2, 5, 8], [13])
    print("PP-E04:", items, mirror, output)

    def mark_first(values, marker):
        result = values[:]
        if result:
            result[0] = marker
        return result

    values, empty = [4, 7], []
    changed, new_empty = mark_first(values, 9), mark_first(empty, 9)
    assert (changed, values, new_empty, empty) == ([9, 7], [4, 7], [], [])
    assert changed is not values and new_empty is not empty
    print("PP-E05 (input, result, empty result):", values, changed, new_empty)

    calls = [(4, 2, 5, 9), (4, 2, 6, 9), (0, 1, -1, 9)]
    for level, hits, delta, cap in calls:
        assert all(isinstance(value, int) for value in (level, hits, delta, cap))
        assert cap > 0 and 0 <= level <= cap and hits >= 0
    next_states = [step(*args) for args in calls]
    assert next_states == [(9, 2), (9, 3), (0, 2)]
    print("PP-E06:", next_states)

    deltas = [2, 2, 2, -9, 1]
    trace = extracted_trace(deltas, 3, 7)
    empty_trace = extracted_trace([], 3, 7)
    assert trace == [(3, 0), (5, 0), (7, 0), (7, 1), (0, 2), (1, 2)]
    assert empty_trace == [(3, 0)] and deltas == [2, 2, 2, -9, 1]
    print("PP-E07:", trace, empty_trace)

    def wrong_after_clamp(level, hits, delta, cap):
        level = max(0, min(cap, level + delta))
        if level < 0 or level > cap:
            hits += 1
        return level, hits

    wrong = wrong_after_clamp(2, 0, 8, 6)
    fixed = step(2, 0, 8, 6)
    boundary = step(2, 0, 4, 6)
    assert (wrong, fixed, boundary) == ((6, 0), (6, 1), (6, 0))
    print("PP-E08 (buggy, fixed, exact bound):", wrong, fixed, boundary)

    default_limit = 5

    def wrong_fits(request, capacity):
        return request <= default_limit

    def fits(request, capacity):
        return request <= capacity

    requests = [(4, 3), (6, 7)]
    wrong = [wrong_fits(*args) for args in requests]
    fixed = [fits(*args) for args in requests]
    assert wrong == [True, False] and fixed == [False, True]
    assert not fits(4, 3) and fits(4, 4)
    print("PP-E09 (buggy, fixed):", wrong, fixed)

    initial = (2, 0)
    first = playback(initial, [3, 3], 6)
    correct = playback(first, [-4, 1], 6)
    reset = playback(initial, [-4, 1], 6)
    reset_hits = playback((first[0], 0), [-4, 1], 6)
    assert (first, correct, reset, reset_hits) == ((6, 1), (3, 1), (1, 1), (3, 0))
    assert correct == playback(initial, [3, 3, -4, 1], 6)
    assert playback(first, [], 6) == first
    print("PP-E10 (first, final, reset all, reset count):", first, correct, reset, reset_hits)

    print("PP-E11 (script, importing caller, import only):", check_module_entry())

    cases = []
    for delta in (3, -2):
        raw = 1 + delta
        level = max(0, min(4, raw))
        expected = step(1, 0, delta, 4)
        inclusive_bug = (level, int(raw <= 0 or raw >= 4))
        upper_only_bug = (level, int(raw > 4))
        cases.append((expected, inclusive_bug, upper_only_bug))
    assert cases == [((4, 0), (4, 1), (4, 0)), ((0, 1), (0, 1), (0, 0))]
    assert len(set(zip(*cases))) == 3
    print("PP-E12 (correct, inclusive, upper only):", cases)
    print("PASS: lesson and all 12 exercise checks")


if __name__ == "__main__":
    main()
