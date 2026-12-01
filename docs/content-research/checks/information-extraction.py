from collections import Counter, defaultdict
from datetime import date, timedelta
from fractions import Fraction as Q
from itertools import product
import re


def bio(tags):
    opened = None
    spans = []
    for i, tag in enumerate([*tags, "O"]):
        if tag == "O" or (tag.startswith("B-") and len(tag) > 2):
            if opened is not None:
                spans.append((opened[0], i, opened[1]))
            opened = None if tag == "O" else (i, tag[2:])
        elif not tag.startswith("I-") or opened is None or tag[2:] != opened[1]:
            return i
    return spans


def overlap(gold, predicted):
    gold, predicted = set(gold), set(predicted)
    return len(gold & predicted), len(predicted - gold), len(gold - predicted)


def scores(counts):
    tp, fp, fn = counts
    return (Q(tp, tp + fp) if tp + fp else Q(0),
            Q(tp, tp + fn) if tp + fn else Q(0),
            Q(2 * tp, 2 * tp + fp + fn) if tp + fp + fn else Q(0))


def add_counts(*rows):
    return tuple(map(sum, zip(*rows)))


def report(name, got, expected):
    assert got == expected, (name, got, expected)
    print(f"{name}: {got}")


def place_relation(text):
    direct = re.fullmatch(r"(P\d+) 位于 ([ABC]区)", text)
    if direct:
        place, area = direct.groups()
        return place, "位于", area
    indirect = re.fullmatch(r"([ABC]区) 内有 (P\d+)", text)
    if indirect:
        area, place = indirect.groups()
        return place, "位于", area
    return None


def date_slot(text, anchor):
    return anchor - timedelta(days=1) if anchor and "昨天" in text else None


def main():
    row = [
        ("d1", "P1", "位于", "北馆"),
        ("d2", "P2", "位于", "南馆"),
        ("d3", "P3", "配备", "F1"),
        ("d4", "P4", "配备", "F2"),
        ("d5", "P5", "位于", "东馆"),
    ]
    gold = set(row)
    reversed_d2 = ("d2", "南馆", "位于", "P2")
    candidates = {row[0], row[1], row[3], row[4], reversed_d2}
    raw = [row[0], row[3], row[4], reversed_d2, row[0]]
    predicted = set(raw)
    c, t = len(candidates & gold), len(gold & predicted)
    assert predicted <= candidates
    report("Example log lines, unique keys, counts and scores",
           (len(raw), len(predicted), overlap(gold, raw), scores(overlap(gold, raw))),
           (5, 4, (3, 1, 2), (Q(3, 4), Q(3, 5), Q(2, 3))))
    report("Example coverage, retained rate, errors before and after candidate generation",
           (Q(c, len(gold)), Q(t, c), {e[0] for e in gold - candidates},
            {e[0] for e in (candidates & gold) - predicted}),
           (Q(4, 5), Q(3, 4), {"d3"}, {"d2"}))

    verify_cases = 0
    for gate_bits in product((0, 1), repeat=5):
        gate = {i for i, bit in enumerate(gate_bits) if bit}
        for kept_bits in product((0, 1), repeat=len(gate)):
            kept = {i for i, bit in zip(sorted(gate), kept_bits) if bit}
            assert len(set(range(5)) - kept) == 5 - len(gate) + len(gate - kept)
            if gate:
                assert Q(len(kept), 5) == Q(len(gate), 5) * Q(len(kept), len(gate))
            else:
                assert not kept
            verify_cases += 1
    report("Derivation checked gate/output combinations", verify_cases, 243)

    report("IE-E01 spans", bio(["B-LOC", "I-LOC", "B-DEVICE", "O", "B-PART"]),
           [(0, 2, "LOC"), (2, 3, "DEVICE"), (4, 5, "PART")])
    report("IE-E02 first invalid positions and adjacent spans",
           (bio(["B-DEVICE", "I-LOC", "O"]), bio(["I-LOC"]), bio(["B-LOC", "B-LOC", "O"])),
           (1, 0, [(0, 1, "LOC"), (1, 2, "LOC")]))
    g = {(0, 2, "LOC"), (3, 4, "DEVICE"), (6, 7, "PART")}
    p = {(0, 1, "LOC"), (3, 4, "DEVICE"), (6, 7, "DEVICE")}
    counts = overlap(g, p)
    report("IE-E03 exact-span counts and scores", (counts, scores(counts)),
           ((1, 2, 2), (Q(1, 3), Q(1, 3), Q(1, 3))))

    sentence = "P1 位于 A区，确认配备 F1，P2 与 F2 仅在清单中"
    pairs = {(d, rel, value) for d in ("P1", "P2")
             for rel, values in (("位于", ("A区",)), ("配备", ("F1", "F2"))) for value in values}
    match = re.match(r"(P\d+) 位于 ([A-Z]区)，确认配备 (F\d+)，", sentence)
    device, area, part = match.groups()
    supported = {(device, "位于", area), (device, "配备", part)}
    assert supported <= pairs
    report("IE-E04 candidates, positives, remaining", (len(pairs), sorted(supported), len(pairs - supported)),
           (6, sorted([("P1", "位于", "A区"), ("P1", "配备", "F1")]), 4))

    events = list(re.finditer(r"(计划|已)(更换) (P\d+) 的(滤芯)", "北馆计划更换 P7 的滤芯，南馆已更换 P8 的滤芯"))
    statuses = {"计划": "计划", "已": "完成"}
    records = [(m.span(2), m.group(3), m.group(4), statuses[m.group(1)]) for m in events]
    report("IE-E05 ordered trigger offsets, arguments, and status counts",
           (records, dict(Counter(r[-1] for r in records))),
           ([((4, 6), "P7", "滤芯", "计划"), ((17, 19), "P8", "滤芯", "完成")],
            {"计划": 1, "完成": 1}))

    text = "昨天更换 P9 的滤芯"
    report("IE-E06 with and without anchor",
           (date_slot(text, date(2032, 4, 18)), date_slot(text, None)), (date(2032, 4, 17), None))
    assert date_slot(text, date(2032, 3, 1)) == date(2032, 2, 29)

    mentions = [("D1", "一号泵", "北馆"), ("D2", "P-01", "北馆"), ("D3", "一号泵", "南馆")]
    identifiers = {("一号泵", "北馆"): "NB-01", ("P-01", "北馆"): "NB-01", ("一号泵", "南馆"): "SB-01"}
    merged = defaultdict(list)
    for doc, name, site in mentions:
        merged[identifiers[name, site], "位于", site].append(doc)
    report("IE-E07 mention total and canonical evidence",
           (len(mentions), dict(merged)),
           (3, {("NB-01", "位于", "北馆"): ["D1", "D2"], ("SB-01", "位于", "南馆"): ["D3"]}))

    cases = ((7, 1, 1), (1, 3, 3))
    separate = [scores(row)[2] for row in cases]
    report("IE-E08 per-label F1, micro F1, macro F1 and zero convention",
           (separate, scores(add_counts(*cases))[2], sum(separate) / len(separate), scores((0, 0, 0))[2]),
           ([Q(7, 8), Q(1, 4)], Q(2, 3), Q(9, 16), Q(0)))

    annotated = set(range(12))
    proposed = set(range(8)) | {100, 101, 102}
    out = {0, 1, 2, 3, 4, 100, 101, 102}
    counts = overlap(annotated, out)
    report("IE-E09 coverage, retained rate, P/R/F1 and both omission counts",
           (Q(len(proposed & annotated), len(annotated)),
            Q(counts[0], len(proposed & annotated)), scores(counts),
            len(annotated - proposed), len((annotated & proposed) - out)),
           (Q(2, 3), Q(5, 8), (Q(5, 8), Q(5, 12), Q(1, 2)), 4, 3))

    inputs = ["P1 位于 A区", "P2 未确认位于 B区", "A区 内有 P3", "P4、P5 位于 C区"]
    outputs = list(map(place_relation, inputs))
    report("IE-E10 rule outputs", outputs, [("P1", "位于", "A区"), None, ("P3", "位于", "A区"), None])

    ratings = (95, 86, 77, 63, 55, 49)
    positives = {0, 2, 3, 5}
    curves = {}
    for threshold in (80, 60, 50):
        out = {i for i, rating in enumerate(ratings) if rating >= threshold}
        row = overlap(positives, out)
        curves[threshold] = row, scores(row)[2]
    report("IE-E11 counts and F1 by threshold", curves,
           {80: ((1, 1, 3), Q(1, 3)), 60: ((3, 1, 1), Q(3, 4)), 50: ((3, 2, 1), Q(2, 3))})
    assert max(curves, key=lambda t: curves[t][1]) == 60

    sources = ((40, 10, 10), (5, 5, 5))
    pooled = add_counts(*sources)
    doc_groups = {"train-A1": "group-1", "train-A2": "group-1", "test-B1": "group-2"}
    left = {group for doc, group in doc_groups.items() if doc.startswith("train")}
    right = {group for doc, group in doc_groups.items() if doc.startswith("test")}
    report("IE-E12 group overlap", left & right, set())
    report("IE-E12 source F1s, pooled counts and F1",
           ([scores(row)[2] for row in sources], pooled, scores(pooled)[2]),
           ([Q(4, 5), Q(1, 2)], (45, 15, 15), Q(3, 4)))

    base_gold = {("P1", "位于", "A区"), ("P3", "位于", "A区"),
                 ("P4", "位于", "C区"), ("P5", "位于", "C区")}
    narrow = {item for item in outputs if item}
    expanded = narrow.copy()
    for text in inputs:
        joined = re.fullmatch(r"(P\d+)、(P\d+) 位于 ([ABC]区)", text)
        if joined:
            d1, d2, area = joined.groups()
            expanded.update((d, "位于", area) for d in (d1, d2))
    report("Project sample narrow and expanded counts", (overlap(base_gold, narrow), overlap(base_gold, expanded)),
           ((2, 0, 2), (4, 0, 0)))


if __name__ == "__main__":
    main()
