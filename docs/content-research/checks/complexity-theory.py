"""Recompute the worked example and the finite checks for CT-E01–CT-E12."""

from itertools import combinations, combinations_with_replacement, product


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def cnf_value(clauses, assignment):
    return all(
        any(assignment[abs(literal)] == (literal > 0) for literal in clause)
        for clause in clauses
    )


def satisfying_assignments(clauses, variable_count, fixed=None):
    fixed = fixed or {}
    for bits in product((0, 1), repeat=variable_count):
        assignment = dict(enumerate(bits, start=1))
        if all(assignment[key] == value for key, value in fixed.items()):
            if cnf_value(clauses, assignment):
                yield bits


def independent_set_instance(clauses, cross_edges=True):
    literals = {
        (clause_index, position): literal
        for clause_index, clause in enumerate(clauses, start=1)
        for position, literal in enumerate(clause, start=1)
    }
    edges = {
        (left, right)
        for left, right in combinations(literals, 2)
        if left[0] == right[0] or (cross_edges and literals[left] == -literals[right])
    }
    return tuple(literals), edges


def verify_independent(vertices, edges, threshold, candidate):
    chosen = set(candidate)
    return (
        chosen <= set(vertices)
        and len(chosen) >= threshold
        and all(edge not in edges for edge in combinations(sorted(chosen), 2))
    )


def independent_sets(vertices, edges, size):
    return [
        candidate
        for candidate in combinations(vertices, size)
        if verify_independent(vertices, edges, size, candidate)
    ]


def recover_assignment(clauses, variable_count):
    fixed = {}
    responses = []

    def query(assignments):
        answer = next(satisfying_assignments(clauses, variable_count, assignments), None)
        responses.append(answer is not None)
        return responses[-1]

    if not query(fixed):
        return responses, None

    for variable in range(1, variable_count + 1):
        fixed[variable] = 0
        if not query(fixed):
            fixed[variable] = 1
    return responses, tuple(fixed.values())


def certificate_stream(width):
    bits = [0] * width
    while True:
        yield bits
        for index in range(width - 1, -1, -1):
            if bits[index] == 0:
                bits[index] = 1
                break
            bits[index] = 0
        else:
            return


def successor_trace(successors, start, goal):
    current = start
    for step in range(len(successors) + 1):
        yield current
        if current in (0, goal) or step == len(successors):
            return
        current = successors[current - 1]


def qbf_value(quantifiers, matrix, assignment=None):
    if assignment is None:
        assignment = {}
    if not quantifiers:
        return matrix(assignment)
    (quantifier, variable), *remaining = quantifiers

    def branches():
        for bit in (0, 1):
            assignment[variable] = bit
            yield qbf_value(remaining, matrix, assignment)

    outcome = all(branches()) if quantifier == "forall" else any(branches())
    del assignment[variable]
    return outcome


def main():
    formula = ((1, -2, 3), (-1, 2, 4), (-3, -4, 2))
    vertices, edges = independent_set_instance(formula)
    candidate = ((1, 1), (2, 2), (3, 1))
    sample_bits = (1, 1, 0, 0)
    intra_count = sum(left[0] == right[0] for left, right in edges)
    check(
        "lesson vertices, pairs, internal, cross, edges, certificate, assignment",
        (len(vertices), len(list(combinations(vertices, 2))), intra_count,
         len(edges) - intra_count, len(edges),
         verify_independent(vertices, edges, 3, candidate),
         cnf_value(formula, dict(enumerate(sample_bits, start=1)))),
        (9, 36, 9, 5, 14, True, True),
    )

    check("CT-E01 binary, width, maxima",
          (format(13, "b"), (13).bit_length(), (1 << 4) - 1, (1 << 8) - 1),
          ("1101", 4, 15, 255))

    original_vertices = (1, 2, 3, 4, 5)
    original_edges = {(1, 2), (2, 3), (3, 5), (4, 5)}
    good, bad = (1, 3, 4), (1, 3, 5)
    check("CT-E02 verifies good, rejects conflict, good candidate pairs",
          (verify_independent(original_vertices, original_edges, 3, good),
           verify_independent(original_vertices, original_edges, 3, bad),
           len(list(combinations(good, 2)))),
          (True, False, 3))

    check("CT-E03 answers, assignment",
          recover_assignment(((1, 2), (-1, 3), (-2, 3)), 3),
          ([True, True, False, False], (0, 1, 1)))

    equality = ((1, 1, -2), (-1, 2, 2))
    vertices, edges = independent_set_instance(equality)
    check("CT-E04 vertices, edges, independent pairs, chosen pair, assignment",
          (len(vertices), len(edges), len(independent_sets(vertices, edges, 2)),
           verify_independent(vertices, edges, 2, ((1, 3), (2, 1))),
           cnf_value(equality, {1: 0, 2: 0})),
          (6, 10, 5, True, True))

    contradiction = ((1, 1, 1), (-1, -1, -1))
    vertices, edges = independent_set_instance(contradiction)
    max_size = max(size for size in range(7) if independent_sets(vertices, edges, size))
    check("CT-E05 edges, maximum independent set, SAT", (len(edges), max_size,
          bool(list(satisfying_assignments(contradiction, 1)))), (15, 1, False))

    complement = set(combinations(original_vertices, 2)) - original_edges
    check("CT-E06 complement edges, new clique",
          (sorted(complement), all(edge in complement for edge in combinations(good, 2))),
          ([(1, 3), (1, 4), (1, 5), (2, 4), (2, 5), (3, 4)], True))
    covers = [
        candidate for size in range(len(original_vertices) + 1)
        for candidate in combinations(original_vertices, size)
        if all(set(edge).intersection(candidate) for edge in original_edges)
    ]
    transferred = tuple(sorted(set(original_vertices) - set(good)))
    check("CT-E06 extension cover, minimum cover",
          (transferred, transferred in covers, min(map(len, covers))), ((2, 5), True, 2))

    mixed_formula = ((1, 2), (-1, 3))
    tautology = [bool((x and y) or not x or not y) for x, y in product((0, 1), repeat=2)]
    check("CT-E07 SAT count, zero assignment, tautology",
          (len(list(satisfying_assignments(mixed_formula, 3))),
           cnf_value(mixed_formula, {1: 0, 2: 0, 3: 0}), tautology),
          (4, False, [True] * 4))

    buffer = None
    count = 0
    for index, certificate in enumerate(certificate_stream(6)):
        if buffer is None:
            buffer = certificate
        assert certificate is buffer
        assert "".join(map(str, certificate)) == format(index, "06b")
        count += 1
    check("CT-E08 calls, stored-all payload, stream payload", (count, count * 6, len(buffer)),
          (64, 384, 6))

    successors = (3, 0, 4, 1, 6, 0)
    check("CT-E09 starting at 1, starting at 5, bits per counter",
          (list(successor_trace(successors, 1, 6)), list(successor_trace(successors, 5, 6)),
           len(successors).bit_length()),
          ([1, 3, 4, 1, 3, 4, 1], [5, 6], 3))

    def quantified_matrix(assignment):
        x, y, z = (assignment[key] for key in (1, 2, 3))
        return bool((not z and x == y) or (z and (not x or y)))

    table = [
        int(quantified_matrix(dict(enumerate(bits, start=1))))
        for bits in product((0, 1), repeat=3)
    ]
    check("CT-E10 truth table, forall-exists-forall, exists-forall-forall",
          (table, qbf_value((("forall", 1), ("exists", 2), ("forall", 3)), quantified_matrix),
           qbf_value((("exists", 2), ("forall", 1), ("forall", 3)), quantified_matrix)),
          ([1, 1, 0, 1, 0, 0, 1, 1], True, False))

    configurations = set(product(range(3), range(8), range(2), product((0, 1), repeat=2)))
    check("CT-E11 configurations", len(configurations), 192)

    clauses = list(combinations_with_replacement((-2, -1, 1, 2), 3))
    checked, sat_total = 0, 0
    errors = []
    for pair in product(clauses, repeat=2):
        sat = bool(list(satisfying_assignments(pair, 2)))
        vertices, edges = independent_set_instance(pair)
        reduced_sat = bool(independent_sets(vertices, edges, 2))
        assert sat == reduced_sat, pair
        vertices, broken_edges = independent_set_instance(pair, cross_edges=False)
        wrong_reduced_sat = bool(independent_sets(vertices, broken_edges, 2))
        if sat != wrong_reduced_sat:
            errors.append(pair)
        sat_total += sat
        checked += 1
    bad_sample = tuple(sorted(contradiction))
    check("CT-E12 clauses, input pairs, YES, NO, mutated errors, H caught",
          (len(clauses), checked, sat_total, checked - sat_total, len(errors),
           bad_sample in errors),
          (20, 400, 396, 4, 4, True))


if __name__ == "__main__":
    main()
