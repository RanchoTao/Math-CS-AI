"""Recompute the AI governance example and exercises on synthetic records."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def gate(records, controls, minimum=40, limit=Q(1, 10)):
    if not all(controls):
        return "pause"
    if any(n >= minimum and Q(e, n) > limit for e, n in records):
        return "pause"
    if any(n < minimum for _, n in records):
        return "review"
    return "pass"


def rates(records):
    return tuple(Q(e, n) if n else None for e, n in records)


def pooled(records):
    return Q(sum(e for e, _ in records), sum(n for _, n in records))


def roles_errors(roles):
    errors = []
    if roles[0] == roles[1]:
        errors.append("independence")
    if roles[3] is None:
        errors.append("pause owner")
    return errors


def delay_rate(records):
    due = [state for state in records if state != "not due"]
    late = [state for state in due if state in ("late complete", "late pending")]
    return len(due), len(late), Q(len(late), len(due))


def weighted(values, sizes):
    return Q(sum(v*n for v, n in zip(values, sizes, strict=True)), sum(sizes))


def monitor(errors, sample=100):
    run = 0
    counts = []
    for e in errors:
        run = run + 1 if Q(e, sample) > Q(1, 10) else 0
        counts.append(run)
    first_pause = next((i for i, n in enumerate(counts, start=1) if n >= 2), None)
    return counts, first_pause


def main():
    controls = (True, True, True)
    v1 = ((4, 80), (5, 40))
    v2 = ((4, 80), (3, 40))
    check("Example V1 slices, pooled, status", (rates(v1), pooled(v1), gate(v1, controls)),
          ((Q(1, 20), Q(1, 8)), Q(3, 40), "pause"))
    check("Example V2 slices, pooled, status", (rates(v2), pooled(v2), gate(v2, controls)),
          ((Q(1, 20), Q(3, 40)), Q(7, 120), "pass"))

    choices = tuple(dict(purpose_update=a, new_input=b, decision_right=c) for a,b,c in (
        (False, False, False), (False, True, False), (False, False, True)))
    def action(change):
        if change["decision_right"]:
            return "pause and reassess impact"
        if change["new_input"] or change["purpose_update"]:
            return "reassess evidence"
        return "document change"
    check("AG-E01 synthetic change categories", tuple(action(x) for x in choices),
          ("document change", "reassess evidence", "pause and reassess impact"))

    small_slice = ((4, 90), (3, 10))
    check("AG-E02 slices, pooled and evidence state",
          (rates(small_slice), pooled(small_slice), gate(small_slice, controls)),
          ((Q(2, 45), Q(3, 10)), Q(7, 100), "review"))

    edge = ((4, 40), (5, 40), (3, 39))
    outcomes = [tuple(gate((case,), controls, limit=limit) for case in edge)
                for limit in (Q(1, 10), Q(2, 25))]
    check("AG-E03 threshold edge rates and status at 10 and 8 percent",
          (rates(edge), outcomes),
          ((Q(1, 10), Q(1, 8), Q(1, 13)),
           [("pass", "pause", "review"), ("pause", "pause", "review")]))

    keys = ("model", "data", "scope")
    target = ("V2", "D3", "suggestion")
    evidence = {"A": target, "B": ("V2", "D2", "suggestion"),
                "C": ("V1", "D3", "suggestion"), "D": ("V2", "D3", "automatic")}
    mismatch = {name: [key for key, a, b in zip(keys, row, target, strict=True) if a != b]
                for name, row in evidence.items()}
    check("AG-E04 evidence match and differing fields", mismatch,
          {"A": [], "B": ["data"], "C": ["model"], "D": ["scope"]})

    roles = ("maker", "maker", "director", None, "service")
    fixed = ("maker", "reviewer", "director", "duty", "service")
    candidate_names = ("maker", "reviewer", "director", "duty", "service", None)
    edits = []
    for assessment, pause in product(candidate_names, repeat=2):
        candidate = (roles[0], assessment, roles[2], pause, roles[4])
        if not roles_errors(candidate) and all(a is not None for a in candidate):
            edits.append(sum(a != b for a, b in zip(roles, candidate, strict=True)))
    check("AG-E05 filled roles, conflicts, repaired conflicts and least edits",
          (sum(i is not None for i in roles), roles_errors(roles), roles_errors(fixed), min(edits)),
          (4, ["independence", "pause owner"], [], 2))

    full = [Q(2 + sum(unlabelled), 50) for unlabelled in product((0, 1), repeat=10)]
    check("AG-E06 exact fill count, checked rate and possible full range",
          (len(full), Q(2, 40), min(full), max(full)),
          (1024, Q(1, 20), Q(1, 25), Q(6, 25)))

    appeals = ["on time"] * 10 + ["late complete", "late pending", "not due", "not due"]
    check("AG-E07 appeals, due, late and overdue rate",
          (len(appeals), *delay_rate(appeals)), (14, 12, 2, Q(1, 6)))

    sizes = (40, 10)
    before = (8, 12)
    after = (5, 14)
    check("AG-E08 weighted baseline, new, overall and subgroup changes",
          (weighted(before, sizes), weighted(after, sizes),
           weighted(after, sizes)-weighted(before, sizes), tuple(b-a for a, b in zip(before, after))),
          (Q(44, 5), Q(34, 5), -2, (-3, 2)))

    check("AG-E09 exceedance run and first pause", monitor((8, 11, 12, 9)), ([0, 1, 2, 0], 3))
    check("AG-E09 exact-threshold boundary", monitor((11, 10, 11)), ([1, 0, 1], None))

    old_version, candidate = "v2.1", "v2.2"
    registry = {"scope": "suggestion", "model card version": old_version,
                "eval version": old_version}
    check("AG-E10 candidate evidence mismatch",
          tuple(key for key in registry if key.endswith("version") and registry[key] != candidate),
          ("model card version", "eval version"))

    backlog = 18
    check("AG-E11 baseline hours and hourly rate needed",
          (Q(backlog, 6), min(x for x in range(1, backlog+1) if 2*x >= backlog)),
          (3, 9))

    combos = list(product((False, True), repeat=3))
    check("AG-E12 combinations and states", (len(combos), Counter(gate(v2, c) for c in combos)),
          (8, {"pause": 7, "pass": 1}))

    fixtures = [(e, n) for n in (0, 1, 39, 40, 50) for e in range(n+1)]
    comparisons = 0
    for a, b in product(fixtures, repeat=2):
        old = gate((a, b), controls)
        stricter = gate((a, b), controls, minimum=41, limit=Q(2, 25))
        assert stricter != "pass" or old == "pass"
        comparisons += 1
    print(f"Derivation monotonic pass-set comparison: {comparisons} exact two-group fixtures")


if __name__ == "__main__":
    main()
