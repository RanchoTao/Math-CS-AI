"""Recompute the lesson and original exercises in visual-analytics.json."""

from fractions import Fraction
from statistics import median


def verify(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def pooled(counts):
    counts = list(counts)
    successes = sum(k for k, _ in counts)
    total = sum(n for _, n in counts)
    return successes, total, Fraction(successes, total) if total else None


def group_rates(counts):
    return [Fraction(k, n) for k, n in counts]


def apply_weights(weights, rates):
    assert sum(weights) == 1
    return sum(w * p for w, p in zip(weights, rates, strict=True))


def observed_weights(counts):
    total = sum(n for _, n in counts)
    return [Fraction(n, total) for _, n in counts]


CITY_ROWS = {
    "pine": {"ordinary": (9, 10), "complex": (36, 90)},
    "willow": {"ordinary": (72, 90), "complex": (3, 10)},
}
TICKET_ROWS = [
    ("r1", "east", 1, True),
    ("r2", "east", 2, False),
    ("r3", "west", 2, True),
    ("r4", "east", 2, True),
    ("r5", "west", 1, False),
]


def city_view(types):
    return {
        city: pooled(counts[repair_type] for repair_type in types)
        for city, counts in CITY_ROWS.items()
    }


def ticket_filter(filters):
    column_by_field = {"district": 1, "month": 2}
    return [
        row for row in TICKET_ROWS
        if all(row[column_by_field[field]] == value for field, value in filters.items())
    ]


def ticket_summary(rows):
    return [row[0] for row in rows], pooled((int(row[3]), 1) for row in rows)


def check_lesson():
    total = city_view(["ordinary", "complex"])
    ordinary = city_view(["ordinary"])
    complex_repair = city_view(["complex"])
    verify("lesson all counts", total,
           {"pine": (45, 100, Fraction(9, 20)), "willow": (75, 100, Fraction(3, 4))})
    verify("lesson ordinary filter", ordinary,
           {"pine": (9, 10, Fraction(9, 10)), "willow": (72, 90, Fraction(4, 5))})
    verify("lesson complex filter", complex_repair,
           {"pine": (36, 90, Fraction(2, 5)), "willow": (3, 10, Fraction(3, 10))})

    equal_weights = [Fraction(1, 2)] * 2
    standard = {}
    reconstructed = {}
    for city, counts_by_type in CITY_ROWS.items():
        counts = list(counts_by_type.values())
        rates = group_rates(counts)
        weights = observed_weights(counts)
        reconstructed[city] = apply_weights(weights, rates)
        standard[city] = apply_weights(equal_weights, rates)
    verify("lesson raw/reconstructed and common-weight comparison", (reconstructed, standard),
           ({"pine": Fraction(9, 20), "willow": Fraction(3, 4)},
            {"pine": Fraction(13, 20), "willow": Fraction(11, 20)}))
    verify("lesson pine-minus-willow differences",
           (ordinary["pine"][2] - ordinary["willow"][2],
            complex_repair["pine"][2] - complex_repair["willow"][2],
            total["pine"][2] - total["willow"][2],
            standard["pine"] - standard["willow"]),
           (Fraction(1, 10), Fraction(1, 10), Fraction(-3, 10), Fraction(1, 10)))


def check_exercises():
    both = ticket_filter({"district": "east", "month": 2})
    either = [row for row in TICKET_ROWS if row[1] == "east" or row[2] == 2]
    verify("VA-E01 intersection/union/all",
           (ticket_summary(both), ticket_summary(either), ticket_summary(TICKET_ROWS)),
           ((["r2", "r4"], (1, 2, Fraction(1, 2))),
            (["r1", "r2", "r3", "r4"], (3, 4, Fraction(3, 4))),
            (["r1", "r2", "r3", "r4", "r5"], (3, 5, Fraction(3, 5)))))

    all_successes, all_count = 87, 120
    selected_successes, selected_count = 18, 24
    verify("VA-E02 global/selected/selected contribution",
           (Fraction(all_successes, all_count), Fraction(selected_successes, selected_count),
            Fraction(selected_successes, all_count)),
           (Fraction(29, 40), Fraction(3, 4), Fraction(3, 20)))

    statuses = [True, None, False, True, None]
    known = [status for status in statuses if status is not None]
    successes = sum(known)
    missing = len(statuses) - len(known)
    verify("VA-E03 known and bounds",
           (successes, len(known), missing, Fraction(successes, len(known)),
            Fraction(successes, len(statuses)), Fraction(successes + missing, len(statuses)),
            pooled([(0, 0)])[2]),
           (2, 3, 2, Fraction(2, 3), Fraction(2, 5), Fraction(4, 5), None))

    points = [("a", 1, 3), ("b", 2, 2), ("c", 2, 4), ("d", 4, 3), ("e", 3, 4)]
    left, right, bottom, top = 2, 4, 2, 4
    selected = [key for key, x, y in points if left <= x < right and bottom <= y <= top]
    screen = [(key, 5 * x + 13, 7 * y - 4) for key, x, y in points]
    screen_bounds = (5 * left + 13, 5 * right + 13, 7 * bottom - 4, 7 * top - 4)
    x_min, x_max, y_min, y_max = screen_bounds
    remapped_selection = [key for key, px, py in screen if x_min <= px < x_max and y_min <= py <= y_max]
    verify("VA-E04 selection, screen bounds and remapped selection", (selected, screen_bounds, remapped_selection),
           (["b", "c", "e"], (23, 33, 10, 24), ["b", "c", "e"]))

    tickets = {"a": 1, "b": 0, "c": 1}
    tags = {"a": ["road", "sign"], "b": ["lamp"]}
    joined = [(key, tag, value) for key, value in tickets.items() for tag in tags.get(key, [None])]
    verify("VA-E05 duplicated left join and original rate",
           ([row[0] for row in joined], pooled((row[2], 1) for row in joined),
            pooled((value, 1) for value in tickets.values())),
           (["a", "a", "b", "c"], (3, 4, Fraction(3, 4)), (2, 3, Fraction(2, 3))))

    parks = [(2, 4), (15, 20), (0, 0)]
    _, _, pooled_rate = pooled(parks)
    valid_rates = [Fraction(k, n) for k, n in parks if n]
    equal_average = sum(valid_rates) / len(valid_rates)
    verify("VA-E06 pooled/equal/deviation", (pooled_rate, equal_average, pooled_rate - equal_average),
           (Fraction(17, 24), Fraction(5, 8), Fraction(1, 12)))

    x = [(1, 2), (9, 10)]
    y = [(3, 5), (5, 5)]
    weights = [Fraction(1, 2)] * 2
    verify("VA-E07 raw and equal mix",
           (pooled(x)[2], pooled(y)[2],
            apply_weights(weights, group_rates(x)), apply_weights(weights, group_rates(y))),
           (Fraction(5, 6), Fraction(4, 5), Fraction(7, 10), Fraction(4, 5)))

    pine = list(CITY_ROWS["pine"].values())
    willow = list(CITY_ROWS["willow"].values())
    wp, ww = observed_weights(pine), observed_weights(willow)
    pp, pw = group_rates(pine), group_rates(willow)
    within = sum(w * (a - b) for w, a, b in zip(wp, pp, pw, strict=True))
    composition = sum((a - b) * p for a, b, p in zip(wp, ww, pw, strict=True))
    verify("VA-E08 within/mix/raw difference",
           (within, composition, within + composition, pooled(pine)[2] - pooled(willow)[2]),
           (Fraction(1, 10), Fraction(-2, 5), Fraction(-3, 10), Fraction(-3, 10)))

    filters = {}
    history = []
    trace = [ticket_summary(ticket_filter(filters))]
    for action, field, value in [
        ("set", "district", "east"), ("set", "month", 2),
        ("remove", "district", None), ("undo", None, None),
    ]:
        if action == "undo":
            filters = history.pop()
        else:
            history.append(filters.copy())
            if action == "set":
                filters[field] = value
            else:
                del filters[field]
        trace.append(ticket_summary(ticket_filter(filters)))
    verify("VA-E09 replay row counts/rates/final IDs",
           ([result[1][1] for result in trace], [result[1][2] for result in trace], trace[-1][0]),
           ([5, 3, 2, 3, 2],
            [Fraction(3, 5), Fraction(2, 3), Fraction(1, 2), Fraction(2, 3), Fraction(1, 2)],
            ["r2", "r4"]))

    before = [Fraction(k, n) for k, n in [(90, 100), (9, 10)]]
    after = [Fraction(k, n + 1) for k, n in [(90, 100), (9, 10)]]
    verify("VA-E10 before/after/gap", (before, after, after[0] - after[1]),
           ([Fraction(9, 10)] * 2, [Fraction(90, 101), Fraction(9, 11)], Fraction(81, 1111)))

    time_a, time_b = [31, 24, 52, 28], [22, 23, 41, 20]
    right_a, right_b = [True, True, False, True], [True, False, True, True]
    medians = [median(map(Fraction, times)) for times in (time_a, time_b)]
    accuracies = [Fraction(sum(right), len(right)) for right in (right_a, right_b)]
    correct_medians = [
        median(Fraction(t) for t, right in zip(times, flags, strict=True) if right)
        for times, flags in [(time_a, right_a), (time_b, right_b)]
    ]
    reduced = [a - b for a, b in zip(time_a, time_b, strict=True)]
    verify("VA-E11 time/accuracy/correct-only and paired results",
           (medians, accuracies, correct_medians, reduced, median(map(Fraction, reduced))),
           ([Fraction(59, 2), Fraction(45, 2)], [Fraction(3, 4)] * 2, [28, 22],
            [9, 1, 11, 8], Fraction(17, 2)))

    districts = {"X": (14, 20), "Y": (5, 8), "Z": (30, 50)}
    threshold = Fraction(7, 10)
    narrow = [key for key, (k, n) in districts.items() if n >= 10 and Fraction(k, n) < threshold]
    broad = [key for key, (k, n) in districts.items() if n >= 5 and Fraction(k, n) <= threshold]
    backlogs = {key: n - k for key, (k, n) in districts.items() if key in broad}
    verify("VA-E12 two eligible sets/backlogs/priority",
           (narrow, broad, backlogs, max(backlogs, key=backlogs.get)),
           (["Z"], ["X", "Y", "Z"], {"X": 6, "Y": 3, "Z": 20}, "Z"))


if __name__ == "__main__":
    check_lesson()
    check_exercises()
