"""Recompute the worked lesson and PF-E01 to PF-E12 using the Python standard library."""

import io
import json
import re
import subprocess
import sys
import tempfile
from contextlib import redirect_stdout
from itertools import product
from pathlib import Path


def verify_page_shape():
    base = Path(__file__).resolve().parents[3]
    page = json.loads(
        (base / "content/pages/programming-fundamentals.json").read_text(encoding="utf-8")
    )
    assert page["schemaVersion"] == 2
    assert page["slug"] == "programming-fundamentals"
    assert page["title"] == "程序设计基础"
    assert (page["tier"], page["status"], page["kind"]) == ("标准页", "draft", "course")
    assert len(page["learningObjectives"]) == 7
    assert len(page["coreTopics"]) == 8
    assert len(page["syllabus"]) == 9
    assert all(len(chapter["topics"]) == 3 for chapter in page["syllabus"])
    assert len(page["exercises"]) == 12
    assert sum(item["type"] == "编程题" for item in page["exercises"]) == 9
    for index, item in enumerate(page["exercises"], 1):
        pattern = rf"PF-E{index:02d}｜题目：[^\n]+\n解析：[^\n]+\n掌握检查：[^\n]+"
        assert re.fullmatch(pattern, item["description"]), item
    sources = {source["url"]: source for source in page["sources"]}
    for resource in page["resources"]:
        source = sources[resource["url"]]
        assert resource["url"].startswith("https://")
        assert resource["verification"] == source["verification"] == "已核验"
        assert source["checkedAt"] == "2026-11-29"
    lesson = page["lesson"]
    assert len(lesson["intuition"]) >= 100
    by_id = {source["id"]: source for source in page["sources"]}
    cited = [*lesson["definitions"], lesson["derivation"], lesson["example"]]
    cited.extend(item for item in lesson["misconceptions"] if "cite" in item)
    for item in cited:
        cite = item["cite"]
        assert cite["at"] and by_id[cite["source"]]["verification"] == "已核验"
    print("structure: 9 chapters, 12 three-part exercises, 9 coding, 1 runnable debugging experiment")


def summarize_counts(values, min_qty, trace=None):
    count = 0
    total = 0
    for value in values:
        if value >= min_qty:
            count += 1
            total += value
        if trace is not None:
            trace.append((count, total))
    return count, total


def verify_lesson():
    values = [3, 0, 5, 2, 5]
    trace = []
    assert summarize_counts(values, 3, trace) == (3, 13)
    assert trace == [(1, 3), (1, 3), (2, 8), (2, 8), (3, 13)]
    assert summarize_counts([], 3) == (0, 0)
    assert summarize_counts(values, 0) == (5, 15)
    print("Lesson example:", trace, "empty -> (0, 0), zero threshold -> (5, 15)")

    samples = 0
    for length in range(5):
        for values in product(range(4), repeat=length):
            for threshold in range(6):
                trace = []
                actual = summarize_counts(list(values), threshold, trace)
                selected = [value for value in values if value >= threshold]
                assert actual == (len(selected), sum(selected))
                for prefix_end, state in enumerate(trace, start=1):
                    prefix = [value for value in values[:prefix_end] if value >= threshold]
                    assert state == (len(prefix), sum(prefix))
                samples += 1
    print(f"Lesson derivation: {samples} independently recomputed cases and each prefix")

    count = 2
    count = count + 1
    assert count == 3
    for value in [3, 5]:
        reset_count = 0
        if value >= 3:
            reset_count += 1
    assert reset_count == 1 and summarize_counts([3, 5], 3)[0] == 2

    def return_inside_loop(values, threshold):
        count = 0
        total = 0
        for value in values:
            if value >= threshold:
                count += 1
                total += value
            return count, total

    assert return_inside_loop([0, 3], 3) == (0, 0)
    assert summarize_counts([0, 3], 3) == (1, 3)
    stdout = io.StringIO()
    with redirect_stdout(stdout):
        returned = show_total(13, 1)
    assert stdout.getvalue() == "13\n" and returned is None
    print("Lesson misconceptions: assignment, reset, early return, and print/return checked")


def split_duration(total_seconds):
    hours = total_seconds // 3600
    rest = total_seconds % 3600
    minutes = rest // 60
    seconds = rest % 60
    return hours, minutes, seconds


def pickup_fee(minutes):
    if minutes == 0:
        return 0
    if minutes <= 30:
        return 200
    if minutes <= 90:
        return 500
    return 800


def sum_until_stop(values):
    count = 0
    total = 0
    for value in values:
        if value == -1:
            break
        count += 1
        total += value
    return count, total


def steps_to_target(start, daily, target):
    days = 0
    value = start
    while value < target:
        value += daily
        days += 1
    return days, value


def show_total(price, qty):
    print(price * qty)


def line_total(price, qty):
    return price * qty


def clean_labels(labels):
    cleaned = []
    for label in labels:
        normalized = label.strip().lower()
        if normalized != "":
            cleaned.append(normalized)
    return cleaned


def by_room(rows):
    totals = {}
    for room, count in rows:
        totals[room] = totals.get(room, 0) + count
    return totals


def parse_quantity(text):
    try:
        value = int(text)
    except ValueError:
        return None
    if value < 0:
        return None
    return value


def summarize_file(filename):
    valid = 0
    total = 0
    invalid = 0
    with open(filename, encoding="utf-8") as stream:
        for line in stream:
            if line.strip() == "":
                continue
            value = parse_quantity(line)
            if value is None:
                invalid += 1
            else:
                valid += 1
                total += value
    return valid, total, invalid


def count_window_buggy(values, low, high):
    hits = 0
    for value in values:
        if low <= value < high:
            hits += 1
        return hits


def count_window(values, low, high):
    hits = 0
    for value in values:
        if low <= value < high:
            hits += 1
    return hits


def verify_examples():
    trace_stdout = io.StringIO()
    with redirect_stdout(trace_stdout):
        count = 4
        unit = 3
        subtotal = count * unit
        count = count + 1
        print(str(count) + ":" + str(subtotal))
    assert type(count) is type(subtotal) is int
    assert (count, subtotal, count * unit) == (5, 12, 15)
    assert trace_stdout.getvalue() == "5:12\n"
    print("PF-E01: 5:12, recomputed amount 15")

    duration_inputs = [0, 3661, 90061, 3599, 3600]
    duration_expected = [(0, 0, 0), (1, 1, 1), (25, 1, 1), (0, 59, 59), (1, 0, 0)]
    assert [split_duration(value) for value in duration_inputs] == duration_expected
    for value in range(100_000):
        hours, minutes, seconds = split_duration(value)
        assert 0 <= minutes < 60 and 0 <= seconds < 60
        assert 3600 * hours + 60 * minutes + seconds == value
    print("PF-E02:", duration_expected, "+ 100000 round trips")

    fees = [pickup_fee(value) for value in [0, 1, 30, 31, 90, 91]]
    assert fees == [0, 200, 200, 500, 500, 800]
    print("PF-E03:", fees)

    totals = [sum_until_stop(values) for values in [[4, 0, 7, -1, 99], [], [-1, 4], [0, 2]]]
    assert totals == [(3, 11), (0, 0), (0, 0), (2, 2)]
    print("PF-E04:", totals)

    outcomes = [steps_to_target(*args) for args in [(12, 7, 30), (30, 7, 30), (12, 6, 30)]]
    assert outcomes == [(3, 33), (0, 30), (3, 30)]
    assert [12 + days * 7 for days in [1, 2, 3]] == [19, 26, 33]
    for start in range(-3, 6):
        for daily in range(1, 6):
            for target in range(-3, 11):
                days, value = steps_to_target(start, daily, target)
                assert value == start + daily * days >= target
                assert days == 0 or value - daily < target
    print("PF-E05:", outcomes, "+ 630 first-crossing checks")

    call_stdout = io.StringIO()
    with redirect_stdout(call_stdout):
        a = show_total(7, 3)
        b = line_total(7, 3)
        print(a, b)
    assert a is None and b == 21
    assert call_stdout.getvalue() == "21\nNone 21\n"
    assert 2 * line_total(7, 3) == 42
    print("PF-E06:", call_stdout.getvalue().splitlines(), "+ 42")

    labels = [" A1 ", "", "  b2", "A1", " "]
    original_labels = labels[:]
    normalized = clean_labels(labels)
    assert normalized == ["a1", "b2", "a1"]
    assert labels == original_labels
    assert clean_labels([]) == []
    print("PF-E07:", normalized, "+ preserved input and duplicates")

    rows = [("A", 3), ("B", 4), ("A", 2), ("C", 0)]
    aggregated = by_room(rows)
    assert aggregated == {"A": 5, "B": 4, "C": 0}
    assert sum(aggregated.values()) == sum(count for _, count in rows)
    assert by_room([]) == {}
    print("PF-E08:", aggregated)

    parsed = [parse_quantity(text) for text in [" 03 ", "0", "2.0", "-1", ""]]
    assert parsed == [3, 0, None, None, None]
    assert parsed[1] is not None
    print("PF-E09:", parsed)

    with tempfile.TemporaryDirectory(prefix="atlas-prog-check-") as temporary:
        directory = Path(temporary)
        (directory / "quantities.py").write_text(
            """
def parse_quantity(text):
    try:
        value = int(text)
    except ValueError:
        return None
    if value < 0:
        return None
    return value
""", encoding="utf-8"
        )
        (directory / "demo.py").write_text(
            """
from quantities import parse_quantity


def main():
    value = parse_quantity(input())
    if value is None:
        print("invalid")
    else:
        print(f"qty={value}")


if __name__ == "__main__":
    main()
""", encoding="utf-8"
        )

        def run_python(*args, data):
            process = subprocess.run(
                [sys.executable, *args], cwd=directory, input=data,
                text=True, capture_output=True, timeout=5, check=True
            )
            assert process.stderr == ""
            return process.stdout

        assert run_python("demo.py", data="0\n") == "qty=0\n"
        assert run_python("demo.py", data="2.0\n") == "invalid\n"
        assert run_python("-c", "import demo", data="") == ""
        print("PF-E10: qty=0, invalid, silent import with closed stdin")

        summaries = []
        for text in ["3\n\nbad\n 2 \n-1\n0\n", "", " \n\t\n"]:
            path = directory / "readings.txt"
            path.write_text(text, encoding="utf-8")
            summaries.append(summarize_file(path))
        assert summaries == [(3, 5, 2), (0, 0, 0), (0, 0, 0)]
        print("PF-E11:", summaries)

    windows = [[], [9, 10, 14, 15, 10], [10], [15]]
    outcomes_before = [count_window_buggy(values, 10, 15) for values in windows]
    outcomes_after = [count_window(values, 10, 15) for values in windows]
    expected = [0, 3, 1, 0]
    assert outcomes_before == [None, 0, 1, 0]
    assert outcomes_after == expected
    assert [actual == wanted for actual, wanted in zip(outcomes_before, expected)] == [
        False, False, True, True
    ]
    print("PF-E12:", outcomes_before, "->", outcomes_after)


if __name__ == "__main__":
    print("Python", sys.version.split()[0])
    verify_page_shape()
    verify_lesson()
    verify_examples()
    print("PASS: lesson, all 12 PF exercises, and stated fixtures")
