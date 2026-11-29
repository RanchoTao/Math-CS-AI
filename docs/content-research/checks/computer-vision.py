"""Exact calculations for the original Computer Vision lesson and exercises."""

from fractions import Fraction
from itertools import product


def box_iou(a, b):
    a_left, a_top, a_right, a_bottom = a
    b_left, b_top, b_right, b_bottom = b
    a_area = (a_right - a_left) * (a_bottom - a_top)
    b_area = (b_right - b_left) * (b_bottom - b_top)
    width = max(0, min(a_right, b_right) - max(a_left, b_left))
    height = max(0, min(a_bottom, b_bottom) - max(a_top, b_top))
    overlap = width * height
    return Fraction(overlap, a_area + b_area - overlap)


def rank(candidates):
    return sorted(candidates, key=lambda candidate: candidate[2], reverse=True)


def suppress(candidates, cutoff):
    """Entries are (identifier, category, score, box) from one image."""
    kept = []
    for candidate in rank(candidates):
        _, category, _, box = candidate
        if any(
            category == other_category and box_iou(box, other_box) > cutoff
            for _, other_category, _, other_box in kept
        ):
            continue
        kept.append(candidate)
    return kept


def evaluate(candidates, truth, cutoff):
    """Truth is (category, box); ties prefer the earlier true annotation."""
    unmatched = list(truth)
    labels = []
    for _, category, _, box in rank(candidates):
        overlaps = [
            (box_iou(box, true_box), index)
            for index, (true_category, true_box) in enumerate(unmatched)
            if true_category == category
        ]
        best = max(overlaps, key=lambda entry: entry[0], default=None)
        hit = best is not None and best[0] >= cutoff
        if hit:
            unmatched.pop(best[1])
        labels.append(hit)
    return labels, len(unmatched)


def precision_recall(labels, fn):
    tp = sum(labels)
    precision = Fraction(tp, len(labels)) if labels else None
    recall = Fraction(tp, tp + fn) if tp + fn else None
    return precision, recall


def candidates_with_scores(boxes, categories, scores):
    return [
        (name, category, Fraction(score, 100), box)
        for name, box, category, score in zip("ABCD", boxes, categories, scores)
    ]


def display(identifier, value):
    print(f"{identifier}: {value}")


def tight_box(mask):
    x_values, y_values = zip(*mask)
    return min(x_values), min(y_values), max(x_values) + 1, max(y_values) + 1


def grid_connectivity(mask):
    frontier = [next(iter(mask))]
    visited = set(frontier)
    while frontier:
        x, y = frontier.pop()
        for point in [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]:
            if point in mask and point not in visited:
                visited.add(point)
                frontier.append(point)
    return len(visited)


def mask_iou(truth, prediction, categories):
    if len(truth) != len(prediction):
        raise ValueError("masks must have the same size")
    scores = {}
    for category in categories:
        a = {i for i, label in enumerate(truth) if label == category}
        b = {i for i, label in enumerate(prediction) if label == category}
        if a or b:
            scores[category] = Fraction(len(a & b), len(a | b))
    return scores, sum(scores.values()) / len(scores) if scores else None


def accuracy(truth, prediction):
    return Fraction(sum(a == b for a, b in zip(truth, prediction)), len(truth))


def flip_box(box, width):
    left, top, right, bottom = box
    return width - right, top, width - left, bottom


def box_pixels(box):
    left, top, right, bottom = box
    return set(product(range(left, right), range(top, bottom)))


def candidate_names(candidates):
    return [candidate[0] for candidate in candidates]


half = Fraction(1, 2)
g1 = (0, 0, 6, 4)
g2 = (12, 0, 18, 4)
a = (2, 0, 8, 4)
b = (3, 0, 9, 4)
values = box_iou(a, g1), box_iou(b, g1), box_iou(a, b), box_iou(a, g2)
assert values == (half, Fraction(1, 3), Fraction(5, 7), 0)
truth = [("part", g1), ("part", g2)]
predictions = candidates_with_scores([a, b, g2], ["part"] * 3, [90, 80, 70])
before = evaluate(predictions, truth, half)
after = evaluate(suppress(predictions, half), truth, half)
assert before == ([True, False, True], 0)
assert after == ([True, True], 0)
assert precision_recall(*before) == (Fraction(2, 3), 1)
assert precision_recall(*after) == (1, 1)
display("worked overlaps and P/R before, after", (values, precision_recall(*before), precision_recall(*after)))

for width, height, cutoff in product(range(1, 11), range(1, 5), [Fraction(1, 4), half, Fraction(2, 3), Fraction(1)]):
    max_shift = width * (1 - cutoff) / (1 + cutoff)
    for shift in range(width + 2):
        measured = box_iou((0, 0, width, height), (shift, 0, width + shift, height))
        assert (measured >= cutoff) == (shift <= max_shift)
display("shift derivation", "exhaustive integer shifts through width+1, widths 1..10, heights 1..4, four cutoffs")

masks = [{(0, 0), (1, 0), (1, 1)}, {(2, 1), (2, 2)}]
boxes = [tight_box(mask) for mask in masks]
semantic = set.union(*masks)
assert boxes == [(0, 0, 2, 2), (2, 1, 3, 3)]
assert bool(semantic) and len(semantic) == 5 and len(masks) == 2
assert grid_connectivity(semantic) == 5
assert box_pixels(boxes[0]) - masks[0] == {(0, 1)}
display("CV-E01 boxes, semantic pixels, instances", (boxes, len(semantic), len(masks)))

a = (1, 2, 6, 5)
comparison = [(4, 1, 8, 4), (6, 2, 8, 5), (2, 3, 4, 4)]
ratios = [box_iou(a, box) for box in comparison]
assert ratios == [Fraction(4, 23), 0, Fraction(2, 15)]
for box, value in zip(comparison, ratios):
    left_pixels, right_pixels = box_pixels(a), box_pixels(box)
    assert value == Fraction(len(left_pixels & right_pixels), len(left_pixels | right_pixels))
display("CV-E02 three exact IoUs", ratios)

threshold = Fraction(2, 3)
base = (0, 0, 9, 2)
shift_overlaps = [box_iou(base, (d, 0, 9 + d, 2)) for d in range(11)]
assert 9 * (1 - threshold) / (1 + threshold) == Fraction(9, 5)
assert [d for d, overlap in enumerate(shift_overlaps) if overlap >= threshold] == [0, 1]
assert shift_overlaps[1:3] == [Fraction(4, 5), Fraction(7, 11)]
display("CV-E03 shifts 1, 2 IoUs", shift_overlaps[1:3])

boxes = [g1, (2, 0, 8, 4), (1, 0, 7, 4), g1]
predictions = candidates_with_scores(boxes, ["part", "part", "part", "tag"], [90, 80, 70, 65])
kept = candidate_names(suppress(predictions, half))
assert kept == ["A", "B", "D"]
assert box_iou(boxes[0], boxes[1]) == half
assert box_iou(boxes[0], boxes[2]) == Fraction(5, 7)
same_score = candidates_with_scores([g1, g1], ["part", "part"], [90, 90])
assert candidate_names(suppress(same_score, half)) == ["A"]
display("CV-E04 retained candidates", kept)

truth = [("part", (x, 0, x + 4, 3)) for x in [0, 8, 16]]
boxes = [truth[0][1], truth[0][1], truth[1][1], (24, 0, 28, 3)]
predictions = candidates_with_scores(boxes, ["part"] * 4, [95, 85, 75, 65])
labels, misses = evaluate(predictions, truth, half)
assert labels == [True, False, True, False] and misses == 1
curve = []
ap = 0
for k, hit in enumerate(labels, 1):
    tp = sum(labels[:k])
    precision, recall = Fraction(tp, k), Fraction(tp, len(truth))
    curve.append((precision, recall))
    if hit:
        ap += precision / len(truth)
assert curve == [(1, Fraction(1, 3)), (half, Fraction(1, 3)), (Fraction(2, 3), Fraction(2, 3)), (half, Fraction(2, 3))]
assert ap == Fraction(5, 9)
display("CV-E05 ranked P/R and AP", (curve, ap))

truth = [0] * 9 + [1] * 3
predictions = [0] * 8 + [1, 1, 1, 0]
scores, mean = mask_iou(truth, predictions, [0, 1])
assert accuracy(truth, predictions) == Fraction(5, 6)
assert scores == {0: Fraction(4, 5), 1: half} and mean == Fraction(13, 20)
background_only = [0] * 12
assert accuracy(truth, background_only) == Fraction(3, 4)
assert mask_iou(truth, background_only, [0, 1])[0][1] == 0
display("CV-E06 accuracy, class IoUs, mIoU, background-only accuracy", (accuracy(truth, predictions), scores, mean, accuracy(truth, background_only)))

scores, mean = mask_iou((0, 1, 2, 2, 1, 0), (0, 2, 2, 0, 1, 0), (0, 1, 2, 3))
assert scores == {0: Fraction(2, 3), 1: half, 2: Fraction(1, 3)}
assert mean == half and mask_iou([], [], (3,)) == ({}, None)
try:
    mask_iou((0,), (), (0,))
except ValueError:
    pass
else:
    raise AssertionError("unequal mask sizes were accepted")
display("CV-E07 scores and mean", (scores, mean))

feature = [[0, 1, 4], [0, 2, 0]]
shifted = [row[-1:] + row[:-1] for row in feature]
assert shifted == [[4, 0, 1], [0, 0, 2]]
summary = []
for grid in (feature, shifted):
    positions = [(value, row, col) for row, values in enumerate(grid) for col, value in enumerate(values)]
    summary.append((Fraction(sum(value for value, _, _ in positions), len(positions)), max(positions)))
assert summary == [(Fraction(7, 6), (4, 0, 2)), (Fraction(7, 6), (4, 0, 0))]
display("CV-E08 mean and (peak, row, col)", summary)

a, b = (1, 1, 4, 3), (3, 1, 8, 3)
flipped = flip_box(a, 10), flip_box(b, 10)
assert flipped == ((6, 1, 9, 3), (2, 1, 7, 3))
assert box_iou(a, b) == box_iou(*flipped) == Fraction(1, 7)
for original, mirrored in zip((a, b), flipped):
    assert {(9 - x, y) for x, y in box_pixels(original)} == box_pixels(mirrored)
display("CV-E09 flipped boxes and IoU", (flipped, box_iou(*flipped)))

training_ids, validation_ids, test_ids = {0, 1, 2, 3}, {4, 5}, {6, 7, 8, 9}
assert not training_ids & validation_ids and not (training_ids | validation_ids) & test_ids
layout_shapes = {6: "square", 7: "circle", 8: "square", 9: "circle"}
match_color = {"square": "blue", "circle": "orange"}
swap_color = {"square": "orange", "circle": "blue"}
color_rule = {color: shape for shape, color in match_color.items()}
square = set(product(range(3), repeat=2))
disk = {(x, y) for x, y in square if (x - 1) ** 2 + (y - 1) ** 2 <= 1}
stencils = {'square': square, 'circle': disk}
color_counts, shape_counts = [], []
for palette in (match_color, swap_color):
    color_correct = shape_correct = 0
    for scene in test_ids:
        shape = layout_shapes[scene]
        image = {(x + scene, y): palette[shape] for x, y in stencils[shape]}
        observed_color = next(iter(image.values()))
        predicted_shape = 'square' if set(image) == box_pixels(tight_box(image)) else 'circle'
        color_correct += color_rule[observed_color] == shape
        shape_correct += predicted_shape == shape
    color_counts.append(color_correct)
    shape_counts.append(shape_correct)
assert color_counts == [4, 0] and shape_counts == [4, 4]
display("CV-E10 condition correct counts and overall accuracy", (color_counts, shape_counts, Fraction(sum(color_counts), 8), Fraction(sum(shape_counts), 8)))

motion_stats = []
for clip in ((0, 1, 3), (3, 1, 0)):
    differences = tuple(b - a for a, b in zip(clip, clip[1:]))
    motion_stats.append((Fraction(sum(clip), len(clip)), differences, sum(differences), sum(map(abs, differences))))
assert motion_stats == [(Fraction(4, 3), (1, 2), 3, 3), (Fraction(4, 3), (-2, -1), -3, 3)]
display("CV-E11 mean, differences, net and absolute shift", motion_stats)

boxes = [g1, (2, 0, 8, 4), (1, 0, 7, 4)]
truth = [("part", box) for box in boxes[:2]]
predictions = candidates_with_scores(boxes, ["part"] * 3, [90, 80, 70])
labels = []
for cutoff in (Fraction(2, 5), Fraction(3, 5), Fraction(4, 5)):
    kept = suppress(predictions, cutoff)
    labels.append((candidate_names(kept), precision_recall(*evaluate(kept, truth, half))))
assert [box_iou(boxes[i], boxes[j]) for i, j in ((0, 1), (0, 2), (1, 2))] == [half, Fraction(5, 7), Fraction(5, 7)]
assert labels == [(["A"], (1, half)), (["A", "B"], (1, 1)), (["A", "B", "C"], (Fraction(2, 3), 1))]
display("CV-E12 threshold comparison", labels)
