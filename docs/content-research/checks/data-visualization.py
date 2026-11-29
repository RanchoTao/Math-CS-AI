"""Recompute the scales, rates, marks, and interaction fixtures in data-visualization.json."""

from collections import Counter, defaultdict
from fractions import Fraction as F
import json
from math import isqrt
from pathlib import Path
from statistics import median


def position(value, domain, pixel_range):
    low, high = domain
    first, last = pixel_range
    return first + F(value - low, high - low) * (last - first)


def bar_height(value, baseline, domain, pixel_range):
    return position(value, domain, pixel_range) - position(baseline, domain, pixel_range)


def bin_counts(values, edges):
    counts = []
    pairs = list(zip(edges, edges[1:]))
    for i, (low, high) in enumerate(pairs):
        final = i == len(pairs) - 1
        counts.append(sum(low <= value < high or (final and value == high) for value in values))
    return counts


def window_filter(rows, window=None):
    if window is None:
        return list(rows)
    lower, upper = window
    return [row for row in rows if lower <= row[1] < upper]


def group_counts_and_sums(rows):
    counts = Counter()
    totals = Counter()
    for _, _, group, value in rows:
        counts[group] += 1
        totals[group] += value
    return dict(counts), dict(totals)


def rate_marks(rows):
    grouped = defaultdict(lambda: [0, 0])
    for group, hits, attempts in rows:
        assert 0 <= hits <= attempts
        grouped[group][0] += hits
        grouped[group][1] += attempts
    valid, missing = [], []
    for name, (hits, attempts) in grouped.items():
        if attempts == 0:
            missing.append(name)
            continue
        rate = F(hits, attempts)
        valid.append((name, hits, attempts, rate, position(rate, (0, 1), (0, 120))))
    valid.sort(key=lambda row: (-row[3], row[0]))
    return valid, sorted(missing)


def check_article_shape():
    root = Path(__file__).resolve().parents[3]
    page = json.loads((root / "content/pages/data-visualization.json").read_text(encoding="utf-8"))
    assert len(page["exercises"]) == 12
    for i, item in enumerate(page["exercises"], 1):
        question, answer, check = item["description"].splitlines()
        assert question.startswith(f"DV-E{i:02d}｜题目：")
        assert answer.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_article_shape()
    values = (92, 108)
    full = [bar_height(v, 0, (0, 120), (0, 240)) for v in values]
    truncated = [bar_height(v, 80, (80, 120), (0, 240)) for v in values]
    assert full == [184, 216] and truncated == [72, 168]
    full_ratio = full[1] / full[0]
    truncated_ratio = truncated[1] / truncated[0]
    assert full_ratio == F(27, 23) and truncated_ratio == F(7, 3)
    assert truncated_ratio - full_ratio == F(80, 69)
    assert (full[1] - full[0]) / 2 == (truncated[1] - truncated[0]) / 6 == 16
    print("lesson: lengths 184,216 vs 72,168; ratios 27/23 vs 7/3; data gap remains 16")

    sessions = [(101, "入门", "周一", 12), (205, "进阶", "周二", 8)]
    relabeled = [(new, *row[1:]) for new, row in zip((22, 17), sessions)]
    assert sum(row[3] for row in sessions) == sum(row[3] for row in relabeled) == 20
    assert sorted(row[1] for row in sessions) == sorted(row[1] for row in relabeled)
    print("DV-E01: renaming 101,205 as 22,17 keeps groups and total 20")

    assert position(25, (10, 70), (30, 210)) == 75
    assert position(150, (30, 210), (10, 70)) == 50
    assert position(150, (30, 210), (0, 100)) == F(200, 3)
    print("DV-E02: forward pixel 75; inverse 50 or 200/3 under different domains")

    values = [4, 9, 16]
    radii = [2 * isqrt(v) for v in values]
    areas_over_pi = [r * r for r in radii]
    assert radii == [4, 6, 8] and areas_over_pi == [16, 36, 64]
    assert [x // 4 for x in areas_over_pi] == values
    naive_areas = [(2 * v) ** 2 for v in values]
    assert naive_areas == [64, 324, 1024]
    assert [x // 4 for x in naive_areas] == [16, 81, 256]
    print("DV-E03: radius 4,6,8; correct area ratio 4:9:16; naive 16:81:256")

    rates = {"A": ((9, 10), (45, 90)), "B": ((72, 90), (4, 10))}
    conditional = {g: [F(hit, n) for hit, n in group] for g, group in rates.items()}
    pooled = {g: F(sum(hit for hit, _ in group), sum(n for _, n in group))
              for g, group in rates.items()}
    weighted = {g: sum(group) / 2 for g, group in conditional.items()}
    assert conditional == {"A": [F(9, 10), F(1, 2)], "B": [F(4, 5), F(2, 5)]}
    assert pooled == {"A": F(27, 50), "B": F(19, 25)}
    assert weighted == {"A": F(7, 10), "B": F(3, 5)}
    print("DV-E04: A leads both strata, pooled A=.54 B=.76, equal weights .70 vs .60")

    samples, edges = [0, 1, 2, 3, 4, 5, 8, 9], [0, 2, 5, 9]
    counts = bin_counts(samples, edges)
    widths = [high - low for low, high in zip(edges, edges[1:])]
    densities = [F(count, len(samples) * width) for count, width in zip(counts, widths)]
    areas = [width * density for width, density in zip(widths, densities)]
    assert counts == [2, 3, 3] and widths == [2, 3, 4]
    assert densities == [F(1, 8), F(1, 8), F(3, 32)]
    assert areas == [F(1, 4), F(3, 8), F(3, 8)] and sum(areas) == 1
    print("DV-E05: bin counts 2,3,3; density heights 1/8,1/8,3/32; total area 1")

    level_to_lightness = dict(zip(("低", "中", "高"), (90, 65, 40)))
    assert level_to_lightness["低"] > level_to_lightness["中"] > level_to_lightness["高"]
    series = {"A": ("solid", "square"), "B": ("dashed", "circle")}
    assert len({style for style, _ in series.values()}) == len(series)
    assert len({shape for _, shape in series.values()}) == len(series)
    print("DV-E06: ordered lightness 90>65>40; both line and shape distinguish the series")

    intervals = [(12, 18), (15, 19)]
    assert [hi - lo for lo, hi in intervals] == [6, 4]
    assert (max(lo for lo, _ in intervals), min(hi for _, hi in intervals)) == (15, 18)
    assert 17 - 15 == 2
    print("DV-E07: interval widths 6,4, overlap [15,18], point estimate gap 2")

    values = [12, None, 0, 15]
    valid = [v for v in values if v is not None]
    assert len(valid) == 3 and F(sum(valid), len(valid)) == 9
    assert F(sum(v if v is not None else 0 for v in values), len(values)) == F(27, 4)
    assert [i for i, v in enumerate(values) if v is None] == [1]
    print("DV-E08: 3 observed values mean 9; zero-imputation mean 27/4")

    rows = [("a", 1, "B", 10), ("b", 2, "A", 20), ("c", 2, "B", 0),
            ("d", 3, "A", 5), ("e", 4, "A", 9)]
    selected = window_filter(rows, (1, 3))
    assert [row[0] for row in selected] == ["a", "b", "c"]
    assert group_counts_and_sums(selected) == ({"B": 2, "A": 1}, {"B": 10, "A": 20})
    assert group_counts_and_sums(window_filter(rows[::-1], (1, 3))) == group_counts_and_sums(selected)
    assert len(window_filter(rows, None)) == 5 and window_filter(rows, (3, 3)) == []
    print("DV-E09: [1,3) selects a,b,c; counts and sums A=(1,20) B=(2,10)")

    samples = [(2, 4), (20, 40)]
    independent = [[position(v, row, (0, 100)) for v in row] for row in samples]
    shared = [[position(v, (0, 40), (0, 100)) for v in row] for row in samples]
    assert independent == [[0, 100], [0, 100]] and shared == [[5, 10], [50, 100]]
    assert (samples[0][1] - samples[0][0], samples[1][1] - samples[1][0]) == (2, 20)
    print("DV-E10: independent positions 0,100 in both; shared 5,10 versus 50,100")

    a_time, b_time = (28, 32, 26, 38), (24, 25, 23, 31)
    difference = [a - b for a, b in zip(a_time, b_time)]
    assert difference == [4, 7, 3, 7] and median(difference) == 5.5
    a_correct, b_correct = (1, 1, 1, 0), (1, 0, 1, 1)
    assert F(sum(a_correct), len(a_correct)) == F(sum(b_correct), len(b_correct)) == F(3, 4)
    print("DV-E11: paired differences 4,7,3,7 seconds, median 5.5; accuracy both 3/4")

    rates = [("A", 3, 4), ("A", 1, 2), ("B", 2, 3),
             ("B", 0, 1), ("C", 0, 0), ("D", 1, 2)]
    valid, missing = rate_marks(rates)
    assert valid == [("A", 4, 6, F(2, 3), 80), ("B", 2, 4, F(1, 2), 60),
                     ("D", 1, 2, F(1, 2), 60)]
    assert missing == ["C"] and rate_marks(rates[::-1]) == (valid, missing)
    print("DV-E12: grouped rates A=4/6, B=2/4, D=1/2 at 80,60,60; C undefined")

    counts, totals = group_counts_and_sums(window_filter(rows))
    assert counts == {"A": 3, "B": 2} and totals == {"A": 34, "B": 10}
    assert set(row[0] for row in selected) == {"a", "b", "c"}
    assert set(row[0] for row in rows) - {row[0] for row in selected} == {"d", "e"}
    print("project: brush ids a,b,c, preserve all five for highlighting, clear restores A=3 B=2")


if __name__ == "__main__":
    main()
