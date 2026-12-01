"""Recompute the small graph queries, rule closures, and model checks."""

from dataclasses import dataclass
from itertools import product


def check(label, actual, expected):
    assert actual == expected, f"{label}: {actual!r} != {expected!r}"
    print(f"{label}: {actual}")


def subsets(items):
    for keep in product((False, True), repeat=len(items)):
        yield {item for item, included in zip(items, keep) if included}


def ground(rules, names):
    compiled = []
    for body, head in rules:
        variables = sorted({term for atom in (*body, head) for term in atom if term.startswith("?")})
        for values in product(names, repeat=len(variables)):
            binding = dict(zip(variables, values))
            atoms = [tuple(binding.get(term, term) for term in atom) for atom in (*body, head)]
            compiled.append((frozenset(atoms[:-1]), atoms[-1]))
    return compiled


def closure(initial, concrete_rules):
    facts = set(initial)
    additions = []
    while True:
        fresh = {head for body, head in concrete_rules if body <= facts} - facts
        if not fresh:
            return facts, additions
        additions.append(fresh)
        facts.update(fresh)


def models(atoms, facts, rules):
    return [world for world in subsets(atoms) if facts <= world
            and all(body - world or head in world for body, head in rules)]


@dataclass(frozen=True)
class Literal:
    text: str


def basic_graph_answers(graph, patterns, columns):
    """Evaluate the exercise's basic patterns as SELECT DISTINCT, without a parser."""
    solutions = [{}]
    for pattern in patterns:
        following = []
        for solution in solutions:
            for triple in graph:
                binding = solution.copy()
                for term, value in zip(pattern, triple):
                    if term.startswith("?"):
                        if binding.setdefault(term, value) != value:
                            break
                    elif term != value:
                        break
                else:
                    following.append(binding)
        solutions = following
    return sorted({tuple(solution[column] for column in columns) for solution in solutions})


BASE = {
    ("clock", "type", "Timepiece"),
    ("Timepiece", "sub", "Mechanical"),
    ("Mechanical", "sub", "Exhibit"),
    ("clock", "placedIn", "north"),
    ("north", "type", "Hall"),
}
MUSEUM_NAMES = ("clock", "press", "Timepiece", "Mechanical", "Exhibit", "north", "Hall")
MUSEUM_RULES = (
    ((("?c", "sub", "?d"), ("?d", "sub", "?e")), ("?c", "sub", "?e")),
    ((("?x", "type", "?c"), ("?c", "sub", "?d")), ("?x", "type", "?d")),
    ((("?x", "type", "Exhibit"), ("?x", "placedIn", "?h"), ("?h", "type", "Hall")),
     ("?x", "visibleIn", "?h")),
)
EXHIBIT_PATTERN = (("?item", "type", "Exhibit"),)
VISIBILITY_PATTERN = (("?item", "visibleIn", "?hall"), ("?hall", "type", "Hall"))


def verify_lesson(museum_rules):
    final, additions = closure(BASE, museum_rules)
    check("worked exhibit graph stage sizes", [len(stage) for stage in additions], [2, 1, 1])
    check("worked exhibit graph stage facts", [sorted(stage) for stage in additions], [
        [("Timepiece", "sub", "Exhibit"), ("clock", "type", "Mechanical")],
        [("clock", "type", "Exhibit")], [("clock", "visibleIn", "north")],
    ])
    check("worked final fact count", len(final), 9)
    columns = ("?item", "?hall")
    check("worked raw and inferred query results",
          (basic_graph_answers(BASE, VISIBILITY_PATTERN, columns), basic_graph_answers(final, VISIBILITY_PATTERN, columns)),
          ([], [("clock", "north")]))

    a, b, c = (("a",), ("b",), ("c",))
    options = [
        (frozenset({a}), b), (frozenset({b}), a), (frozenset({c}), a),
        (frozenset({a, b}), c), (frozenset({a, c}), b), (frozenset({b, c}), a),
    ]
    checked = 0
    for facts in subsets((a, b, c)):
        for rules in subsets(options):
            worlds = models((a, b, c), facts, rules)
            final, _ = closure(facts, rules)
            assert worlds and final in worlds and final == set.intersection(*worlds)
            checked += 1
    check("finite-clause closure versus all models", checked, 512)


def verify_rules(museum_rules):
    local = {
        ("clock", "placedIn", "north"), ("clock", "label", Literal("塔钟")), ("north", "type", "Hall"),
    }
    check("KR-E01 literal object", [value.text for _, _, value in local if isinstance(value, Literal)], ["塔钟"])
    check("KR-E01 connected placement",
          basic_graph_answers(local, (("?item", "placedIn", "?room"), ("?room", "type", "Hall")), ("?item", "?room")),
          [("clock", "north")])

    local = {("clock", "placedIn", "north"), ("compass", "placedIn", "south"),
             ("north", "type", "Hall"), ("store", "type", "Hall")}
    condition = (("?x", "placedIn", "?h"), ("?h", "type", "Hall"))
    rule = (condition, ("?x", "displayAt", "?h"))
    compiled = ground((rule,), ("clock", "north", "compass", "south", "store", "Hall"))
    final, _ = closure(local, compiled)
    check("KR-E02 bindings and conclusions",
          (basic_graph_answers(local, condition, ("?x", "?h")), sorted(final - local)),
          ([("clock", "north")], [("clock", "displayAt", "north")]))

    d, e, v = (("d",), ("e",), ("v",))
    worlds = models((d, e, v), {d}, [(frozenset({d}), e)])
    pretty_worlds = ["".join(atom[0] for atom in sorted(world)) for world in worlds]
    check("KR-E03 all models and possible v values", (pretty_worlds, sorted({v in world for world in worlds})),
          (["de", "dev"], [False, True]))
    assert all(e in world for world in worlds)

    a, b, c, d = (("a",), ("b",), ("c",), ("d",))
    rules = [(frozenset({left}), right) for left, right in ((a, b), (b, c), (c, a), (c, d))]
    check("KR-E04 empty input", closure(set(), rules), (set(), []))
    final, additions = closure({b}, rules)
    check("KR-E04 b seed rounds and closure", ([sorted(stage) for stage in additions], sorted(final)),
          ([[c], [a, d]], [a, b, c, d]))

    links = {("a", "link", "b"), ("b", "link", "c"), ("c", "link", "a"), ("c", "link", "d")}
    rules = (
        ((("?x", "link", "?y"),), ("?x", "reach", "?y")),
        ((("?x", "reach", "?y"), ("?y", "link", "?z")), ("?x", "reach", "?z")),
    )
    final, additions = closure(links, ground(rules, "abcd"))
    reached = sorted((a, b) for a, predicate, b in final if predicate == "reach")
    expected_pairs = set()
    for start in "abcd":
        pending = [b for a, _, b in links if a == start]
        seen = set()
        while pending:
            what = pending.pop()
            if what not in seen:
                seen.add(what)
                pending.extend(b for a, _, b in links if a == what)
        expected_pairs.update((start, reached_node) for reached_node in seen)
    assert reached == sorted(expected_pairs)
    check("KR-E05 round counts and reachable pairs", ([len(stage) for stage in additions], reached),
          ([4, 4, 4], list(product("abc", "abcd"))))

    typed_mechanical = ("clock", "type", "Mechanical")
    typed_exhibit = ("clock", "type", "Exhibit")
    goal = ("clock", "visibleIn", "north")
    steps = (
        (frozenset({("clock", "type", "Timepiece"), ("Timepiece", "sub", "Mechanical")}), typed_mechanical),
        (frozenset({typed_mechanical, ("Mechanical", "sub", "Exhibit")}), typed_exhibit),
        (frozenset({typed_exhibit, ("clock", "placedIn", "north"), ("north", "type", "Hall")}), goal),
    )
    evidence, additions = closure(BASE, steps)
    assert goal in evidence and all(step in museum_rules for step in steps)
    assert all(goal not in closure(BASE - {record}, museum_rules)[0] for record in BASE)
    check("KR-E06 original records and verified derivation steps", (len(BASE), len(additions)), (5, 3))


def verify_queries_and_ontology(museum_rules):
    graph = {
        ("clock", "placedIn", "north"), ("compass", "placedIn", "north"),
        ("compass", "placedIn", "south"), ("north", "type", "Hall"),
        ("east", "type", "Hall"), ("south", "type", "Storage"),
    }
    location = ("?item", "placedIn", "?room")
    shared = basic_graph_answers(graph, (location, ("?room", "type", "Hall")), ("?item", "?room"))
    independent = basic_graph_answers(graph, (location, ("?spot", "type", "Hall")), ("?item", "?room", "?spot"))
    check("KR-E07 shared results and disconnected result count", (shared, len(independent)),
          ([("clock", "north"), ("compass", "north")], 6))

    final, additions = closure(BASE, museum_rules)
    snapshots = [BASE, BASE | additions[0], final]
    check("KR-E08 three exhibit snapshots",
          [basic_graph_answers(graph, EXHIBIT_PATTERN, ("?item",)) for graph in snapshots],
          [[], [], [("clock",)]])
    current = set(BASE)
    first = None
    for number, new in enumerate(additions, 1):
        current.update(new)
        if basic_graph_answers(current, VISIBILITY_PATTERN, ("?item", "?hall")):
            first = number
            break
    check("KR-E08 first visible answer round", first, 3)

    edge = ("clock", "placedIn", "north")
    domain = ("placedIn", "domain", "Exhibit")
    range_axiom = ("placedIn", "range", "Hall")
    subject_type = ("clock", "type", "Exhibit")
    object_type = ("north", "type", "Hall")
    storage = ("north", "type", "Storage")
    rules = [(frozenset({edge, domain}), subject_type), (frozenset({edge, range_axiom}), object_type)]
    local = {edge, domain, range_axiom}
    inferred, _ = closure(local, rules)
    check("KR-E09 domain and range conclusions", sorted(inferred - local), [subject_type, object_type])
    constrained = models(tuple(sorted(inferred | {storage})), local | {storage}, rules)
    disjoint = [world for world in constrained if not {object_type, storage} <= world]
    check("KR-E09 overlap and disjoint model counts", (len(constrained), len(disjoint)), (1, 0))

    clock = ("clock", "tourAvailable")
    compass = ("compass", "tourAvailable")
    worlds = models((clock, compass), {clock}, [])
    check("KR-E10 open-world alternatives and complete-list result",
          (sorted({compass in world for world in worlds}), compass in {clock}), ([False, True], False))

    expanded = BASE | {("press", "type", "Mechanical"), ("press", "placedIn", "north")}
    changed = expanded - {("Mechanical", "sub", "Exhibit")}
    trials = []
    for original in (expanded, changed):
        final, additions = closure(original, museum_rules)
        results = basic_graph_answers(final, VISIBILITY_PATTERN, ("?item", "?hall"))
        trials.append((len(original), [len(stage) for stage in additions], len(final), results))
    check("KR-E11 ablation input, additions, closure, and query", trials, [
        (7, [3, 2, 1], 13, [("clock", "north"), ("press", "north")]), (6, [1], 7, []),
    ])

    two_ids = (False, True)
    functional = []
    for same in two_ids:
        targets = {"north", "north" if same else "roomA"}
        if len(targets) <= 1:
            functional.append(same)
    distinct_and_functional = [same for same in functional if not same]
    check("KR-E12 equality possibilities, with functionality, then with distinctness",
          (list(two_ids), functional, distinct_and_functional), ([False, True], [True], []))


if __name__ == "__main__":
    museum_rules = ground(MUSEUM_RULES, MUSEUM_NAMES)
    verify_lesson(museum_rules)
    verify_rules(museum_rules)
    verify_queries_and_ontology(museum_rules)
