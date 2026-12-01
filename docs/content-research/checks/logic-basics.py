"""Check truth tables, witnesses and finite countermodels with Python 3."""

from itertools import product


TRUTH_VALUES = (True, False)


def implies(p, q):
    return not p or q


def valuations(arity):
    return product(TRUTH_VALUES, repeat=arity)


def relation_matrix(rows, cols, relation):
    return [[(row, col) in relation for col in cols] for row in rows]


def each_row_has_a_mark(matrix):
    return all(any(row) for row in matrix)


def one_column_is_full(matrix):
    return any(all(column) for column in zip(*matrix))


def main():
    checked_tables = 0
    for rows, cols in ((1, 1), (2, 2), (2, 3), (3, 2), (3, 3)):
        for marks in valuations(rows * cols):
            matrix = [marks[i:i + cols] for i in range(0, len(marks), cols)]
            direct_negation = not each_row_has_a_mark(matrix)
            flipped_quantifiers = any(all(not cell for cell in row) for row in matrix)
            assert direct_negation == flipped_quantifiers
            checked_tables += 1
    assert checked_tables == 658
    print("lesson quantifier negation:", checked_tables, "small relation tables")

    stations = ("南", "北", "西")
    times = ("早", "午", "晚")
    available = {("南", "早"), ("南", "晚"), ("北", "午"), ("西", "早")}
    before = relation_matrix(stations, times, available)
    assert before == [[True, False, True], [False, True, False], [True, False, False]]
    before_values = each_row_has_a_mark(before), one_column_is_full(before)
    assert before_values == (True, False)
    available.remove(("西", "早"))
    after = relation_matrix(stations, times, available)
    empty_rows = [station for station, row in zip(stations, after) if not any(row)]
    assert not each_row_has_a_mark(after) and empty_rows == ["西"]
    print("lesson worked example:", before, before_values, after, empty_rows)

    assert all(implies(False, q) for q in TRUTH_VALUES)
    assert implies(False, True) and True and not False
    separate_choices = [[True, False], [False, True]]
    assert each_row_has_a_mark(separate_choices) and not one_column_is_full(separate_choices)
    scoped_p = {"甲", "乙"}
    scoped_q = {"乙"}
    scope_values = [all(x in scoped_p for x in ("甲", "乙")) and y in scoped_q
                    for y in ("甲", "乙")]
    assert scope_values == [False, True]

    colors = {"红", "蓝", "绿"}
    membership = [color in colors for color in ("蓝", "红", "橙")]
    assert membership == [True, True, False]
    print("LB-E01 (declaration and two assignments):", membership)

    or_values = [p or q for p, q in valuations(2)]
    and_values = [p and q for p, q in valuations(2)]
    exclusive = [either and not both for either, both in zip(or_values, and_values)]
    assert or_values == [True, True, True, False]
    assert and_values == [True, False, False, False]
    assert exclusive == [False, True, True, False]
    print("LB-E02:", or_values, and_values, exclusive)

    forward = [implies(p, q) for p, q in valuations(2)]
    reverse = [implies(q, p) for p, q in valuations(2)]
    biconditional = [left and right for left, right in zip(forward, reverse)]
    assert forward == [True, False, True, True]
    assert reverse == [True, True, False, True]
    assert biconditional == [True, False, False, True]
    assert biconditional == [p == q for p, q in valuations(2)]
    print("LB-E03:", forward, reverse, biconditional)

    assert all(implies(h, b) == implies(not b, not h) for h, b in valuations(2))
    repair_case = implies(False, True), implies(True, False)
    assert repair_case == (True, False)
    print("LB-E04 (rule, converse):", repair_case)

    transitive = [implies(implies(p, q) and implies(q, r), implies(p, r))
                  for p, q, r in valuations(3)]
    failed_conclusion = [(p, q, r) for p, q, r in valuations(3) if not implies(p, r)]
    assert transitive == [True] * 8
    assert failed_conclusion == [(True, True, False), (True, False, False)]
    assert [(implies(p, q), implies(q, r)) for p, q, r in failed_conclusion] == [
        (True, False), (False, True),
    ]
    print("LB-E05:", transitive, "false conclusions:", failed_conclusion)

    affirmation = [(p, q) for p, q in valuations(2)
                   if implies(p, q) and q and not p]
    denial = [(p, q) for p, q in valuations(2)
              if implies(p, q) and not q and p]
    assert affirmation == [(False, True)] and not denial
    print("LB-E06 (counterassignments):", affirmation, denial)

    domain = ("a", "b")
    rooms = {"a"}
    sensors = {"b"}
    inside = {("b", "a")}
    verified = set()
    room_rule = all(implies(x in rooms,
                           any(y in sensors and (y, x) in inside for y in domain))
                    for x in domain)
    unverified_witnesses = [y for y in domain if y in sensors and y not in verified]
    assert room_rule and unverified_witnesses == ["b"]
    assert implies("a" in sensors, "a" not in {"b"})
    assert not any(y in sensors and y not in {"b"} for y in domain)
    print("LB-E07 (room rule, witness):", room_rule, unverified_witnesses)

    shapes, seals = ("圆", "方"), ("甲", "乙")
    available = {("圆", "甲"), ("方", "乙")}
    matching = relation_matrix(shapes, seals, available)
    matches = each_row_has_a_mark(matching), one_column_is_full(matching)
    assert matches == (True, False)
    assert [sum(row) for row in matching] == [1, 1]
    assert [sum(column) for column in zip(*matching)] == [1, 1]
    print("LB-E08:", matching, matches)

    choices = ("u", "v", "w")
    active = {("a", "u"), ("b", "v")}
    accepted = {"w"}
    original = any(all(implies((x, y) in active, y in accepted) for y in choices)
                   for x in domain)
    witnesses = {x: [y for y in choices if (x, y) in active and y not in accepted]
                 for x in domain}
    negation = all(witnesses.values())
    assert (original, negation) == (False, True)
    assert witnesses == {"a": ["u"], "b": ["v"]}
    print("LB-E09 (original, negation, witnesses):", original, negation, witnesses)

    per_assignment = [all(implies(x == "a", y == "b") for x in domain) for y in domain]
    closures = any(per_assignment), all(per_assignment)
    assert per_assignment == [False, True] and closures == (True, False)
    print("LB-E10 (free assignments, exists, forall):", per_assignment, closures)

    valid_instances = []
    for membership_f, membership_g in product(list(valuations(2)), repeat=2):
        universal = all(implies(f, g) for f, g in zip(membership_f, membership_g))
        if universal and membership_f[0]:
            assert membership_g[0] and any(membership_g)
            valid_instances.append((membership_f, membership_g))
    assert len(valid_instances) == 3
    print("LB-E11 (models satisfying the two premises, witness index 0):", valid_instances)

    countermodels = []
    strengthened_cases = 0
    for (p,), (q,) in product(list(valuations(1)), repeat=2):
        if implies(p, q) and q:
            if not p:
                countermodels.append((p, q))
            if implies(q, p):
                assert p
                strengthened_cases += 1
    assert countermodels == [(False, True)] and strengthened_cases == 1
    print("LB-E12 (single-object countermodels and strengthened positive cases):",
          countermodels, strengthened_cases)
    print("PASS: lesson and all 12 exercise checks")


if __name__ == "__main__":
    main()
