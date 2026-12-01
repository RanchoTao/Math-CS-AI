"""Offline numerical checks for MLOps. Uses only Python's standard library."""

from collections import Counter
from fractions import Fraction
from itertools import product
import json


def check(name, actual, expected):
    assert actual == expected, f"{name}: got {actual!r}, expected {expected!r}"
    print(f"{name}: {actual}")


def rate(counts):
    successes, total = counts
    return Fraction(successes, total)


def switch(active, expected, target, accepted, compatible=True):
    """One transition of the offline model, not a concurrency primitive."""
    if active != expected or target not in accepted or not compatible:
        return active, "reject"
    return target, "accept"


def canary(errors, requests, minimum, limit):
    if requests < minimum:
        return "wait"
    return "advance" if rate((errors, requests)) <= limit else "rollback"


bundles = {
    "A": ("w1", "f1", "e1", "s1"),
    "B": ("w2", "f2", "e1", "s1"),
}
previous_metrics = [rate((92, 100)), rate((17, 20))]
candidate_metrics = [rate((94, 100)), rate((18, 20))]
check("lesson offline rates A and B", (previous_metrics, candidate_metrics),
      ([Fraction(23, 25), Fraction(17, 20)], [Fraction(47, 50), Fraction(9, 10)]))
passes_contract = True
offline_accepts = passes_contract and all(new >= old for old, new in zip(
    previous_metrics, candidate_metrics
))
accepted = {"A", "B"} if offline_accepts else {"A"}
check("lesson offline acceptance", offline_accepts, True)
check("lesson canary allocation and error rates",
      (Fraction(10, 100), rate((1, 40)), rate((3, 40))),
      (Fraction(1, 10), Fraction(1, 40), Fraction(3, 40)))
decisions = [canary(errors, 40, 40, Fraction(1, 20)) for errors in (1, 3)]
check("lesson candidate window and full-release window", decisions,
      ["advance", "rollback"])
promoted, _ = switch("A", "A", "B", accepted)
restored, _ = switch(promoted, "B", "A", accepted)
check("lesson stable release path and final bundle", (["A", promoted, restored], bundles[restored]),
      (["A", "B", "A"], ("w1", "f1", "e1", "s1")))
mixed_release = (bundles["A"][0], *bundles["B"][1:])
check("lesson mixed bundle was not accepted", mixed_release not in bundles.values(), True)


def run_key(data, code, environment, parameters, seed):
    return json.dumps([data, code, environment, parameters, seed], sort_keys=True)


keys = [
    run_key("d4", "c8", "e2", {"depth": 3, "rate": 2}, 11),
    run_key("d4", "c8", "e2", {"rate": 2, "depth": 3}, 11),
    run_key("d5", "c8", "e2", {"depth": 3, "rate": 2}, 11),
    run_key("d4", "c8", "e2", {"depth": 3, "rate": 2}, 12),
]
check("MO-E01 equal reordered parameters and unique run keys",
      (keys[0] == keys[1], len(set(keys))), (True, 3))

records = [("k", 1), ("m", 0), ("n", 1), ("n", 0), ("p", 2)]
valid_rows = [(sample_id, label) for sample_id, label in records
              if sample_id and type(label) is int and label in (0, 1)]
id_counts = Counter(sample_id for sample_id, _ in records)
duplicate_ids = sorted(sample_id for sample_id, count in id_counts.items() if count > 1)
training_allowed = len(valid_rows) == len(records) and not duplicate_ids
check("MO-E02 valid rows, duplicate ID count, duplicate IDs, training allowed",
      (len(valid_rows), len(duplicate_ids), duplicate_ids, training_allowed),
      (4, 1, ["n"], False))

steps = [
    ("X", {"D", "P"}, 2),
    ("T", {"X", "H", "C"}, 9),
    ("V", {"T", "E"}, 3),
]
reruns = []
for input_version in ("E", "D"):
    changed = {input_version}
    ran = []
    elapsed = 0
    for step, dependencies, minutes in steps:
        if dependencies & changed:
            changed.add(step)
            ran.append(step)
            elapsed += minutes
    reruns.append((ran, elapsed))
check("MO-E03 reruns for E and D", reruns, [(["V"], 3), (["X", "T", "V"], 14)])

events = [("p3", "d7", "h1"), ("p3", "d7", "h1"),
          ("p3", "d8", "h1"), ("p4", "d8", "h1")]
training_state = {"active": "A", "runs": {}}
training_runs = training_state["runs"]
for event in events:
    if event not in training_runs:
        training_runs[event] = f"candidate-{len(training_runs) + 1}"
check("MO-E04 new training intents and unchanged active reference",
      (len(training_runs), list(training_runs), training_state["active"]),
      (3, [events[0], events[2], events[3]], "A"))

scores = [tuple(Fraction(n, 100) for n in values)
          for values in [(34, 50, 77), (35, 49, 76)]]
deltas = [abs(a - b) for a, b in zip(*scores)]
labels = [tuple(int(score >= Fraction(1, 2)) for score in row) for row in scores]
disagreement = Fraction(sum(a != b for a, b in zip(*labels)), len(deltas))
check("MO-E05 differences, tolerance, labels and disagreement",
      (deltas, all(d <= Fraction(1, 100) for d in deltas), labels, disagreement),
      ([Fraction(1, 100)] * 3, True, [(0, 1, 1), (0, 0, 1)], Fraction(1, 3)))

totals = [(36, 40), (37, 40)]
slices = [(3, 4), (2, 4)]
overall = list(map(rate, totals))
priority = list(map(rate, slices))
other = [rate((correct - slice_correct, total - slice_total))
         for (correct, total), (slice_correct, slice_total) in zip(totals, slices)]
passes = overall[1] >= overall[0] and priority[0] - priority[1] <= Fraction(1, 10)
check("MO-E06 overall and slice rates, slice drop, remaining rates, acceptance",
      (overall, priority, priority[0] - priority[1], other, passes),
      ([Fraction(9, 10), Fraction(37, 40)], [Fraction(3, 4), Fraction(1, 2)],
       Fraction(1, 4), [Fraction(11, 12), Fraction(35, 36)], False))

millimeters = (1640, 1710, 1500)
centimeters = tuple(Fraction(value, 10) for value in millimeters)
correct = tuple(int(value >= 170) for value in centimeters)
incorrect = tuple(int(value >= 170) for value in millimeters)
mismatches = [i for i, (a, b) in enumerate(zip(correct, incorrect), start=1) if a != b]
check("MO-E07 features, outputs and mismatch positions",
      (centimeters, correct, incorrect, mismatches, len(mismatches)),
      ((164, 171, 150), (0, 1, 0), (1, 1, 1), [1, 3], 2))

active = "A"
history = []
for expected, target in [("A", "B"), ("A", "C"), ("B", "C")]:
    active, decision = switch(active, expected, target, {"A", "B", "C"})
    history.append((active, decision))
check("MO-E08 active version and decision for each proposal", history,
      [("B", "accept"), ("B", "reject"), ("C", "accept")])

history = []
errors = requests = 0
for batch_errors, batch_requests in [(1, 20), (2, 20)]:
    errors += batch_errors
    requests += batch_requests
    history.append((requests, rate((errors, requests)),
                    canary(errors, requests, 30, Fraction(1, 20))))
check("MO-E09 cumulative window sizes, error rates and decisions", history,
      [(20, Fraction(1, 20), "wait"), (40, Fraction(3, 40), "rollback")])

x = 5
old_feature, current_feature = x + 4, 2 * x
outputs = tuple(int(feature >= cutoff) for feature, cutoff in [
    (old_feature, 10), (current_feature, 12), (current_feature, 10)
])
check("MO-E10 old and current features, full and mixed outputs",
      ((old_feature, current_feature), outputs), ((9, 10), (0, 0, 1)))

observations = [[(90, 100), (16, 40)], [(188, 220), (3, 10)]]
raw_rates = [rate(tuple(map(sum, zip(*row)))) for row in observations]
slice_rates = [list(map(rate, row)) for row in observations]
balanced_rates = [sum(row) / len(row) for row in slice_rates]
check("MO-E11 raw totals and equal-weight rates", (raw_rates, balanced_rates),
      ([Fraction(106, 140), Fraction(191, 230)], [Fraction(13, 20), Fraction(127, 220)]))
check("MO-E11 candidate is worse within each replay slice",
      all(a > b for a, b in zip(*slice_rates)), True)


def apply_event(event, active):
    controls = {
        "promote_b": ("A", "B", True),
        "rollback_a": ("B", "A", True),
        "unaccepted_c": (active, "C", True),
        "incompatible_a": (active, "A", False),
    }
    expected, target, compatible = controls[event]
    return switch(active, expected, target, {"A", "B"}, compatible)


event_types = ("promote_b", "rollback_a", "unaccepted_c", "incompatible_a")
state_counts = []
for length in range(1, 4):
    endings = Counter()
    for sequence in product(event_types, repeat=length):
        active = "A"
        for event in sequence:
            active, _ = apply_event(event, active)
            assert active in {"A", "B"}
        endings[active] += 1
    assert sum(endings.values()) == len(event_types) ** length
    state_counts.append((endings["A"], endings["B"]))
check("MO-E12 enumerated paths by final state", state_counts, [(3, 1), (10, 6), (36, 28)])
check("MO-E12 total length-three paths", sum(state_counts[-1]), 64)
first, first_decision = apply_event("promote_b", "A")
repeated, repeated_decision = apply_event("promote_b", first)
check("MO-E12 repeated promotion changes the pointer only once",
      (first, first_decision, repeated, repeated_decision),
      ("B", "accept", "B", "reject"))
