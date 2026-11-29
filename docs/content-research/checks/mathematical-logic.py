"""Check finite structures, formula evaluation, and LG-E01–LG-E12."""

import json
from dataclasses import dataclass, replace
from itertools import combinations, permutations, product
from pathlib import Path


@dataclass(frozen=True)
class Structure:
    domain: tuple
    constants: dict
    functions: dict
    relations: dict


def room_structure(domain, entrance, images, edges):
    return Structure(
        tuple(domain),
        {"c": entrance},
        {"f": {(item,): image for item, image in zip(domain, images, strict=True)}},
        {"R": set(edges)},
    )


def var(name):
    return "var", name


def syntax(expr, signature):
    match expr:
        case ("var", name):
            return "term", {name}
        case ("const" | "fn" | "rel" as kind, name, *children):
            if signature.get(name) != (kind, len(children)):
                raise ValueError("wrong symbol or arity")
            free = operand_vars(children, signature, "term")
            return ("formula" if kind == "rel" else "term"), free
        case ("eq", left, right):
            return "formula", operand_vars((left, right), signature, "term")
        case ("not", body):
            return "formula", operand_vars((body,), signature, "formula")
        case ("imp", premise, conclusion):
            return "formula", operand_vars((premise, conclusion), signature, "formula")
        case ("and" | "or", *children):
            return "formula", operand_vars(children, signature, "formula")
        case ("exists" | "forall", name, body):
            return "formula", operand_vars([body], signature, "formula") - {name}
        case _:
            raise ValueError("unknown syntax")


def operand_vars(children, signature, expected):
    free = set()
    for child in children:
        kind, names = syntax(child, signature)
        if kind != expected:
            raise ValueError(f"expected {expected}, found {kind}")
        free.update(names)
    return free


def value(term, structure, assignment):
    match term:
        case ("var", name):
            return assignment[name]
        case ("const", name):
            return structure.constants[name]
        case ("fn", name, *arguments):
            values = tuple(value(t, structure, assignment) for t in arguments)
            return structure.functions[name][values]
        case _:
            raise ValueError("not a term")


def truth(formula, structure, assignment=None):
    assignment = {} if assignment is None else assignment

    def evaluate(part):
        return truth(part, structure, assignment)

    match formula:
        case ("eq", left, right):
            return value(left, structure, assignment) == value(right, structure, assignment)
        case ("rel", name, *arguments):
            values = tuple(value(t, structure, assignment) for t in arguments)
            return values in structure.relations[name]
        case ("not", body):
            return not evaluate(body)
        case ("and", *parts):
            return all(map(evaluate, parts))
        case ("or", *parts):
            return any(map(evaluate, parts))
        case ("imp", premise, conclusion):
            return not evaluate(premise) or evaluate(conclusion)
        case ("exists" | "forall" as kind, name, body):
            candidates = (
                truth(body, structure, {**assignment, name: item})
                for item in structure.domain
            )
            return any(candidates) if kind == "exists" else all(candidates)
        case _:
            raise ValueError("not a formula")


def quantify(kind, names, body):
    for name in reversed(names):
        body = kind, name, body
    return body


def slot_conditions(names):
    unequal_pairs = (("not", ("eq", var(i), var(j))) for i, j in combinations(names, 2))
    possible_slots = (("eq", var("z"), var(i)) for i in names)
    distinct = ("and", *unequal_pairs)
    covers = ("forall", "z", ("or", *possible_slots))
    return distinct, covers


def at_least(size):
    names = tuple(f"slot{i}" for i in range(size))
    return quantify("exists", names, slot_conditions(names)[0])


def description(structure):
    """Encode a structure in the page's constant, unary function, binary relation signature."""
    names = tuple(f"slot{i}" for i in range(len(structure.domain)))
    slot = dict(zip(structure.domain, map(var, names), strict=True))
    terms = [("eq", ("const", c), slot[item]) for c, item in structure.constants.items()]
    for f, table in structure.functions.items():
        for arguments, item in table.items():
            terms.append(("eq", ("fn", f, *(slot[a] for a in arguments)), slot[item]))
    for r, edges in structure.relations.items():
        for arguments in product(structure.domain, repeat=2):
            atom = ("rel", r, *(slot[a] for a in arguments))
            terms.append(atom if arguments in edges else ("not", atom))
    matrix = ("and", *slot_conditions(names), *terms)
    return quantify("exists", names, matrix)


def isomorphisms(source, target):
    if len(source.domain) != len(target.domain):
        return []
    matches = []
    for ordered in permutations(target.domain):
        image = dict(zip(source.domain, ordered, strict=True))
        if any(image[a] != target.constants[c] for c, a in source.constants.items()):
            continue
        if any(
            image[value_] != target.functions[f][tuple(image[a] for a in args)]
            for f, table in source.functions.items() for args, value_ in table.items()
        ):
            continue
        if any(
            {tuple(image[a] for a in args) for args in edges} != target.relations[r]
            for r, edges in source.relations.items()
        ):
            continue
        matches.append(ordered)
    return matches


def empty_signature(domain):
    return Structure(tuple(domain), {}, {}, {})


def subsets(items):
    return (set(group) for size in range(len(items) + 1) for group in combinations(items, size))


def check_numbering():
    root = Path(__file__).resolve().parents[3]
    page = json.loads((root / "content/pages/mathematical-logic.json").read_text(encoding="utf-8"))
    assert len(page["exercises"]) == 12
    for number, exercise in enumerate(page["exercises"], 1):
        question, answer, check = exercise["description"].splitlines()
        assert question.startswith(f"LG-E{number:02d}｜题目：")
        assert answer.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_numbering()
    a = room_structure(("r", "s", "t"), "r", ("s", "r", "t"), {("r", "s"), ("s", "t")})
    b = room_structure((4, 6, 9), 6, (4, 9, 6), {(6, 9), (9, 4)})
    b_extra = replace(b, relations={"R": b.relations["R"] | {(4, 6)}})
    sentence = description(a)
    assert truth(sentence, a) and truth(sentence, b) and not truth(sentence, b_extra)
    assert isomorphisms(a, b) == [(6, 9, 4)] and not isomorphisms(a, b_extra)
    _, _, first_body = sentence
    _, _, second_body = first_body
    _, _, matrix = second_body
    witnesses = [
        ordered for ordered in product(b.domain, repeat=3)
        if truth(matrix, b, {f"slot{i}": item for i, item in enumerate(ordered)})
    ]
    assert witnesses == [(6, 9, 4)]
    assert 3**2 - len(a.relations["R"]) == 7
    print("lesson: 2 positive and 7 negative relation entries; unique witness (6,9,4); extra edge fails")

    x, y, z = map(var, "xyz")
    c = ("const", "c")
    signature = {"c": ("const", 0), "f": ("fn", 1), "R": ("rel", 2)}
    nested = ("fn", "f", ("fn", "f", c))
    assert syntax(nested, signature) == ("term", set())
    assert value(nested, a, {}) == "r"
    assert syntax(("rel", "R", ("fn", "f", x), c), signature) == ("formula", {"x"})
    try:
        syntax(("fn", "f", ("rel", "R", x, c)), signature)
    except ValueError:
        pass
    else:
        raise AssertionError("a relation formula was accepted as a function operand")
    assert syntax(("exists", "x", ("rel", "R", ("fn", "f", x), y)), signature) == ("formula", {"y"})
    assert syntax(("forall", "x", ("rel", "R", x, c)), signature) == ("formula", set())
    print("LG-E01: term r, formula free x, invalid, formula free y, closed sentence")

    fy = ("fn", "f", y)
    original = ("forall", "y", ("imp", ("rel", "R", x, y), ("eq", y, c)))
    safe = ("forall", "z", ("imp", ("rel", "R", fy, z), ("eq", z, c)))
    captured = ("forall", "y", ("imp", ("rel", "R", fy, y), ("eq", y, c)))
    assert syntax(safe, signature) == ("formula", {"y"})
    assert syntax(captured, signature) == ("formula", set())
    for item in a.domain:
        assert truth(safe, a, {"y": item}) == truth(original, a, {"x": value(fy, a, {"y": item})})
    assert truth(safe, a, {"y": "t"}) and not truth(captured, a)
    assert not truth(captured[2], a, {"y": "s"})
    print("LG-E02: capture-avoiding result true at y=t; captured sentence false at y=s")

    witness_body = ("and", ("rel", "R", x, y), ("not", ("eq", y, c)))
    psi = ("and", ("rel", "R", ("fn", "f", x), x), ("exists", "y", witness_body))
    true_x = [[item for item in model.domain if truth(psi, model, {"x": item})] for model in (a, b)]
    assert true_x == [["s"], [9]]
    assert [item for item in a.domain if truth(witness_body, a, {"x": "s", "y": item})] == ["t"]
    assert [item for item in b.domain if truth(witness_body, b, {"x": 9, "y": item})] == [4]
    print("LG-E03: true assignments x=s and x=9; witnesses t and 4")

    dom = (0, 1)
    px, qx, rx = (("rel", symbol, x) for symbol in ("P", "Q", "R"))
    inclusion = ("forall", "x", ("imp", px, qx))
    witness = ("exists", "x", ("and", px, rx))
    conclusion = ("exists", "x", ("and", qx, rx))
    premises_hold = 0
    for p, q, r in product(subsets(dom), repeat=3):
        relations = {
            symbol: {(item,) for item in pred}
            for symbol, pred in zip(("P", "Q", "R"), (p, q, r), strict=True)
        }
        structure = Structure(dom, {}, {}, relations)
        if truth(inclusion, structure) and truth(witness, structure):
            premises_hold += 1
            assert truth(conclusion, structure)
    assert premises_hold == 11
    print("LG-E04: 11 of 64 two-element interpretations meet the premises and all 11 meet the conclusion")

    partial = Structure(dom, {}, {}, {"P": {(0,)}})
    assert truth(px, partial, {"x": 0}) and not truth(("forall", "x", px), partial)
    print("LG-E05: premise true at x=0; failed universal instance x=1")

    distinct, covers = slot_conditions(("u", "v"))
    both = quantify("exists", ("u", "v"), ("and", distinct, covers))
    domains = [empty_signature(range(size)) for size in (1, 2, 3)]
    assert [truth(both, model) for model in domains] == [False, True, False]
    assert truth(quantify("exists", ("u", "v"), covers), domains[0])
    assert truth(quantify("exists", ("u", "v"), distinct), domains[2])
    print("LG-E06: exact-size clause accepts only size 2; deletions admit sizes 1 and 3")

    m = room_structure(dom, 0, (1, 0), {(0, 0), (0, 1)})
    n = replace(m, relations={"R": m.relations["R"] | {(1, 1)}})
    assert m.relations["R"] < n.relations["R"] and not isomorphisms(m, n)
    fc = ("fn", "f", c)
    distinction = ("rel", "R", fc, fc)
    assert not truth(distinction, m) and truth(distinction, n)
    print("LG-E07: identity preserves positive edges; R(f(c),f(c)) separates the structures")

    small = empty_signature(range(2))
    large = empty_signature(range(4))
    assert truth(at_least(2), small) and not truth(at_least(3), small)
    assert truth(at_least(4), large) and truth(at_least(3), large)
    print("LG-E08: size 4 meets A4 and A3; size 2 satisfies A2 but refutes A3")

    finite_batches = list(subsets(tuple(range(1, 5))))
    for batch in finite_batches:
        model = empty_signature(range(max(batch, default=1)))
        assert all(truth(at_least(n), model) for n in batch)
    assert all(not truth(at_least(n + 1), empty_signature(range(n))) for n in range(1, 5))
    print("LG-E09: 16 finite batches match the maximum-size construction; next size excludes each fixed domain")

    one = ("forall", "x", ("forall", "y", ("eq", x, y)))
    some_p = ("exists", "x", px)
    two_models = [Structure((0,), {}, {}, {"P": pred}) for pred in (set(), {(0,)})]
    assert [truth(one, model) for model in two_models] == [True, True]
    assert [truth(some_p, model) for model in two_models] == [False, True]
    print("LG-E10: both singleton models satisfy T and disagree on existential P")

    expansions = (("and", one, some_p), ("and", one, ("not", some_p)))
    expansion_counts = [sum(truth(expansion, model) for model in two_models)
                        for expansion in expansions]
    assert expansion_counts == [1, 1]
    print("LG-E11: the finite illustration has one model for each extension; arithmetic uses the cited theorem")

    total = 0
    accepted = []
    formula = description(m)
    function_tables = tuple(product(dom, repeat=2))
    relation_tables = tuple(subsets(tuple(product(dom, repeat=2))))
    for entrance, images, edges in product(dom, function_tables, relation_tables):
        candidate = room_structure(dom, entrance, images, edges)
        accepted_by_formula = truth(formula, candidate)
        assert accepted_by_formula == bool(isomorphisms(m, candidate))
        if accepted_by_formula:
            accepted.append((entrance, images, edges))
        total += 1
    assert total == 128
    assert accepted == [(0, (1, 0), {(0, 0), (0, 1)}), (1, (1, 0), {(1, 1), (1, 0)})]
    print("LG-E12: formula and bijection checks agree on all 128 structures; exactly 2 accepted")


if __name__ == "__main__":
    main()
