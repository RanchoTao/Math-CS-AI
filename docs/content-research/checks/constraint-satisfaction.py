"""Recompute the synthetic CSP and SAT lessons with the Python standard library."""

from collections import Counter, deque
from itertools import combinations, permutations, product
from operator import eq, lt, ne


def check(label, actual, expected):
    assert actual == expected, f"{label}: {actual!r} != {expected!r}"
    print(f"{label}: {actual}")


def make_arcs(constraints):
    """Create both directions for constraints with one combined relation per pair."""
    arcs = {}
    for left, right, allows in constraints:
        arcs[left, right] = allows
        arcs[right, left] = lambda b, a, relation=allows: relation(a, b)
    return arcs


def copy_domains(domains):
    return {name: set(values) for name, values in domains.items()}


def enumerate_csp(domains, constraints):
    variables = tuple(domains)
    for values in product(*(sorted(domains[name]) for name in variables)):
        assignment = dict(zip(variables, values))
        if all(allows(assignment[left], assignment[right]) for left, right, allows in constraints):
            yield values


def revise(domains, arc, allows):
    tail, head = arc
    removed = set()
    checks = 0
    for value in sorted(domains[tail]):
        for other in sorted(domains[head]):
            checks += 1
            if allows(value, other):
                break
        else:
            removed.add(value)
    domains[tail].difference_update(removed)
    return removed, checks


def ac3(domains, constraints, order=None):
    reduced = copy_domains(domains)
    arcs = make_arcs(constraints)
    queue = deque(arcs if order is None else order)
    trace = []
    checks = 0
    while queue and all(reduced.values()):
        arc = queue.popleft()
        removed, compared = revise(reduced, arc, arcs[arc])
        checks += compared
        if removed:
            trace.append((arc, tuple(sorted(removed))))
            for candidate in arcs:
                if candidate[1] == arc[0] and candidate not in queue:
                    queue.append(candidate)
    return reduced, trace, checks


def forward_domains(domains, arcs, assignment, variable, value):
    reduced = copy_domains(domains)
    reduced[variable] = {value}
    checks = 0
    for tail, head in arcs:
        if head == variable and tail not in assignment:
            _, compared = revise(reduced, (tail, head), arcs[tail, head])
            checks += compared
    return reduced, checks


def backtrack(domains, constraints, forward=False):
    variables = tuple(domains)
    arcs = make_arcs(constraints)
    attempts = Counter()
    solutions = []
    checks = 0

    def visit(assignment, remaining):
        nonlocal checks
        if len(assignment) == len(variables):
            solutions.append(tuple(assignment[name] for name in variables))
            return
        variable = variables[len(assignment)]
        for value in sorted(remaining[variable]):
            attempts[variable] += 1
            if not all(arcs[variable, other](value, assignment[other])
                       for other in assignment if (variable, other) in arcs):
                continue
            child = assignment | {variable: value}
            if forward:
                filtered, compared = forward_domains(remaining, arcs, child, variable, value)
                checks += compared
            else:
                filtered = remaining
            if all(filtered.values()):
                visit(child, filtered)

    if all(domains.values()):
        visit({}, domains)
    return solutions, tuple(attempts[name] for name in variables), checks


def check_domain_reasoning():
    domains = {"A": {1, 2, 4}, "B": {1, 2, 3, 4}, "C": {1, 3}}
    constraints = [("A", "B", lambda a, b: b == a + 1), ("B", "C", lambda b, c: b + c == 4)]
    order = [("B", "C"), ("A", "B"), ("B", "A"), ("C", "B")]
    reduced, trace, _ = ac3(domains, constraints, order)
    check("worked deletion trace", trace, [(("B", "C"), (2, 4)), (("A", "B"), (1, 4)),
                                          (("B", "A"), (1,)), (("C", "B"), (3,))])
    check("worked domains", reduced, {"A": {2}, "B": {3}, "C": {1}})
    check("worked solutions before and after", (list(enumerate_csp(domains, constraints)),
                                                list(enumerate_csp(reduced, constraints))), ([(2, 3, 1)], [(2, 3, 1)]))

    candidate_domains = {name: {0, 1} for name in "UV"}
    verified = 0
    # Every binary relation on two two-element domains, including the empty one.
    pairs = tuple(product(range(2), repeat=2))
    for bits in product((False, True), repeat=len(pairs)):
        allowed = {pair for pair, keep in zip(pairs, bits) if keep}
        rules = [("U", "V", lambda a, b: (a, b) in allowed)]
        pruned, _, _ = ac3(candidate_domains, rules)
        assert list(enumerate_csp(candidate_domains, rules)) == list(enumerate_csp(pruned, rules))
        verified += 1
    check("finite illustrations of solution preservation", verified, 16)
    entry_solutions = [(p, q) for p, q in product((False, True), repeat=2) if (p or q) and not p]
    check("entry self-check (p or q) and not p", entry_solutions, [(False, True)])

    schedule = {"M": {1, 2, 3}, "N": {1, 2, 3}, "P": {1, 2}}
    check("CSP-E01 schedules", list(enumerate_csp(schedule, [("M", "N", lt), ("N", "P", ne)])),
          [(1, 2, 1), (1, 3, 1), (1, 3, 2), (2, 3, 1), (2, 3, 2)])

    directed = {"A": {1, 2, 4}, "B": {1, 3, 4}}
    rules = [("A", "B", lambda a, b: a >= b + 1)]
    filtered, trace, _ = ac3(directed, rules)
    check("CSP-E02 directional deletions", trace, [(("A", "B"), (1,)), (("B", "A"), (4,))])
    check("CSP-E02 domains and solutions", (filtered, list(enumerate_csp(filtered, rules))),
          ({"A": {2, 4}, "B": {1, 3}}, [(2, 1), (4, 1), (4, 3)]))

    restore_example = {name: {1, 2} for name in "PQR"}
    rules = [("P", "Q", ne), ("Q", "R", eq), ("P", "R", lt)]
    solutions, attempts, _ = backtrack(restore_example, rules)
    check("CSP-E03 solutions and attempts", (solutions, attempts, sum(attempts)), ([(1, 2, 2)], (2, 4, 4), 10))

    arcs = make_arcs(rules)
    first, _ = forward_domains(restore_example, arcs, {"P": 2}, "P", 2)
    check("CSP-E04 failed child, parent", ((first["Q"], first["R"]), restore_example),
          (({1}, set()), {name: {1, 2} for name in "PQR"}))
    second, _ = forward_domains(restore_example, arcs, {"P": 1}, "P", 1)
    check("CSP-E04 sibling and solutions", ((second["Q"], second["R"]), list(enumerate_csp(second, rules))),
          (({2}, {2}), [(1, 2, 2)]))

    offsets = {"A": {1, 2, 4}, "B": {2, 3, 4}, "C": {4, 5, 6}}
    def plus_one(a, b):
        return a + 1 == b

    rules = [("A", "B", plus_one), ("B", "C", plus_one)]
    order = [("C", "B"), ("B", "C"), ("A", "B"), ("B", "A")]
    reduced, trace, _ = ac3(offsets, rules, order)
    check("CSP-E05 deletion trace", trace, [(("C", "B"), (6,)), (("B", "C"), (2,)), (("A", "B"), (1, 4)),
                                          (("B", "A"), (4,)), (("C", "B"), (5,))])
    check("CSP-E05 domains and solutions", (reduced, list(enumerate_csp(reduced, rules))),
          ({"A": {2}, "B": {3}, "C": {4}}, [(2, 3, 4)]))
    assert all(ac3(offsets, rules, other_order)[0] == reduced for other_order in permutations(order))

    triangle = {name: {"红", "蓝"} for name in "XYZ"}
    rules = [(left, right, ne) for left, right in combinations("XYZ", 2)]
    reduced, trace, _ = ac3(triangle, rules)
    check("CSP-E06 arc count, candidate count, deletions and solutions",
          (len(make_arcs(rules)), len(list(product(*triangle.values()))), trace, list(enumerate_csp(triangle, rules))),
          (6, 8, [], []))
    assert reduced == triangle
    child, trace, _ = ac3(triangle | {"X": {"红"}}, rules, [("Y", "X"), ("Z", "X"), ("Y", "Z"),
                                                              ("Z", "Y"), ("X", "Y"), ("X", "Z")])
    check("CSP-E06 first empty domain", (trace[-1][0], child["Y"]), (("Y", "Z"), set()))

    heuristic_domains = {"X": {1, 2}, "Y": {1, 2}, "Z": {1, 2, 3}, "W": {1, 2, 3}}
    rules = [("X", "Y", ne), ("X", "Z", lt), ("X", "W", ne)]
    arcs = make_arcs(rules)
    degree = Counter(tail for tail, _ in arcs)
    ranked = sorted(heuristic_domains, key=lambda name: (len(heuristic_domains[name]), -degree[name]))
    chosen = ranked[0]
    scores = []
    for value in sorted(heuristic_domains[chosen]):
        child, _ = forward_domains(heuristic_domains, arcs, {chosen: value}, chosen, value)
        scores.append(sum(len(values) - len(child[name]) for name, values in heuristic_domains.items()
                          if name != chosen))
    check("CSP-E07 MRV winner, degrees and LCV scores", (chosen, degree["X"], degree["Y"], scores),
          ("X", 3, 1, [3, 4]))

    experimental = {"X": {1, 2, 3}, "Y": {1, 2, 3}, "Z": {3}}
    rules = [("X", "Y", eq), ("Y", "Z", eq)]
    root, _, root_checks = ac3(experimental, rules)
    trials = [backtrack(experimental, rules), backtrack(experimental, rules, forward=True), backtrack(root, rules)]
    check("CSP-E08 assignment-attempt totals", [sum(attempts) for _, attempts, _ in trials], [15, 7, 3])
    check("CSP-E08 solutions", [answers for answers, _, _ in trials], [[(3, 3, 3)]] * 3)
    print("CSP-E08 separate propagation comparisons:", [trials[0][2], trials[1][2], root_checks])


def encode_cnf(domains, constraints):
    value_keys = [(variable, value) for variable, values in domains.items() for value in sorted(values)]
    indicators = {key: index for index, key in enumerate(value_keys, 1)}
    clauses = []
    for variable, values in domains.items():
        choices = tuple(indicators[variable, value] for value in sorted(values))
        clauses.append(choices)
        clauses.extend((-first, -second) for first, second in combinations(choices, 2))
    for left, right, allows in constraints:
        clauses.extend((-indicators[left, a], -indicators[right, b])
                       for a, b in product(sorted(domains[left]), sorted(domains[right])) if not allows(a, b))
    return indicators, clauses


def cnf_models(clauses, variables):
    for values in product((False, True), repeat=variables):
        if all(any(values[abs(literal) - 1] == (literal > 0) for literal in clause) for clause in clauses):
            yield values


def simplify(clauses, literal):
    return [tuple(value for value in clause if value != -literal) for clause in clauses if literal not in clause]


def propagate(clauses):
    units = []
    while () not in clauses:
        first = next((clause[0] for clause in clauses if len(clause) == 1), None)
        if first is None:
            break
        units.append(first)
        clauses = simplify(clauses, first)
    return clauses, units


def dpll(clauses, variables):
    branches = []

    def solve(unresolved, assignment):
        reduced, units = propagate(unresolved)
        if () in reduced:
            return None
        current = assignment | {abs(literal): literal > 0 for literal in units}
        if not reduced:
            return tuple(current.get(index, False) for index in range(1, variables + 1))
        variable = next(index for index in range(1, variables + 1) if index not in current)
        for literal in (-variable, variable):
            branches.append(literal)
            model = solve(simplify(reduced, literal), current | {variable: literal > 0})
            if model is not None:
                return model
        return None

    return solve(clauses, {}), branches


def check_sat_reasoning():
    domains = {"X": {1, 2, 3}, "Y": {1, 2, 3}}
    indicators, clauses = encode_cnf(domains, [("X", "Y", lambda a, b: a + b == 4)])
    models = list(cnf_models(clauses, len(indicators)))
    decoded = sorted(tuple(value for (_, value), index in indicators.items() if model[index - 1])
                     for model in models)
    check("CSP-E09 variables, clauses, and decoded models", (len(indicators), len(clauses), decoded),
          (6, 14, [(1, 3), (2, 2), (3, 1)]))
    check("CSP-E09 forbidden value pairs", [(-left, -right - 3) for left, right in clauses[8:]],
          [(1, 1), (1, 2), (2, 1), (2, 3), (3, 2), (3, 3)])

    chain = [(1,), (-1, 2), (-2, 3), (-3, 4)]
    check("CSP-E10 conflicting and satisfiable propagation",
          (propagate(chain + [(-4,)]), propagate(chain)), (([()], [1, 2, 3, 4]), ([], [1, 2, 3, 4])))
    check("CSP-E10 consistent models", list(cnf_models(chain, 4)), [(True, True, True, True)])

    formula = [(1, 2), (1, -2), (-1, 3), (-3, 2)]
    stronger = formula + [(-1, -3)]
    check("CSP-E11 DPLL on both formulas", (dpll(formula, 3), dpll(stronger, 3)),
          (((True, True, True), [-1, 1]), (None, [-1, 1])))
    check("CSP-E11 all brute-force models", (list(cnf_models(formula, 3)), list(cnf_models(stronger, 3))),
          ([(True, True, True)], []))

    triangle = {name: {"红", "蓝"} for name in "XYZ"}
    rules = [(left, right, ne) for left, right in combinations("XYZ", 2)]
    indicators, clauses = encode_cnf(triangle, rules)
    check("CSP-E12 variables, clauses, and initial units",
          (len(indicators), len(clauses), propagate(clauses)[1]), (6, 12, []))
    for color in ("红", "蓝"):
        seeded = clauses + [(indicators["X", color],)]
        reduced, units = propagate(seeded)
        assert () in reduced
        print(f"CSP-E12 fixed X={color}: {units} -> empty clause")
    check("CSP-E12 full Boolean enumeration", list(cnf_models(clauses, 6)), [])


if __name__ == "__main__":
    check_domain_reasoning()
    check_sat_reasoning()
