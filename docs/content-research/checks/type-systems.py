"""Verify the type-systems example and exercises with a small, local calculus."""

from collections import Counter
from functools import cache
from itertools import product


BOOL, INT = "Bool", "Int"
TRUE, FALSE = ("bool", True), ("bool", False)


def arrow(a, b):
    return ("arrow", a, b)


def var(x):
    return ("var", x)


def lam(x, kind, body):
    return ("lambda", x, kind, body)


def app(f, a):
    return ("app", f, a)


def choose(guard, a, b):
    return ("if", guard, a, b)


def all_type(name, body):
    return ("forall", name, body)


def check(label, value, expected):
    assert value == expected, (label, value, expected)
    print(f"{label}: {value}")


def replace_type(kind, name, arg):
    if isinstance(kind, str):
        return arg if kind == name else kind
    if kind[0] == "arrow":
        return arrow(replace_type(kind[1], name, arg), replace_type(kind[2], name, arg))
    if kind[0] == "forall" and kind[1] != name:
        return all_type(kind[1], replace_type(kind[2], name, arg))
    return kind


def wellformed(kind, type_vars):
    if isinstance(kind, str):
        return kind in (BOOL, INT) or kind in type_vars
    if kind[0] == "arrow":
        return all(wellformed(part, type_vars) for part in kind[1:])
    if kind[0] == "forall":
        return wellformed(kind[2], type_vars | {kind[1]})
    return False


def type_in(term, env=None, type_vars=frozenset()):
    env = {} if env is None else env
    match term:
        case ("bool", _):
            return BOOL
        case ("int", _):
            return INT
        case ("var", name):
            return env.get(name)
        case ("lambda", name, arg, body):
            kind = type_in(body, env | {name: arg}, type_vars)
            if kind is not None and wellformed(arg, type_vars):
                return arrow(arg, kind)
        case ("app", f, a):
            ft = type_in(f, env, type_vars)
            if isinstance(ft, tuple) and ft[0] == "arrow" and type_in(a, env, type_vars) == ft[1]:
                return ft[2]
        case ("if", guard, left, right):
            yes = type_in(left, env, type_vars)
            no = type_in(right, env, type_vars)
            if type_in(guard, env, type_vars) == BOOL and yes is not None and yes == no:
                return yes
        case ("inc", term):
            if type_in(term, env, type_vars) == INT:
                return INT
        case ("type_lambda", name, body):
            kind = type_in(body, env, type_vars | {name})
            if kind is not None:
                return all_type(name, kind)
        case ("type_app", f, arg):
            ft = type_in(f, env, type_vars)
            if isinstance(ft, tuple) and ft[0] == "forall" and wellformed(arg, type_vars):
                return replace_type(ft[2], ft[1], arg)
        case _:
            raise ValueError(term)
    return None


def replace_term(term, name, value):
    """A closed replacement cannot capture any free variables."""
    match term:
        case ("var", x):
            return value if x == name else term
        case ("lambda", x, arg, body):
            return term if x == name else lam(x, arg, replace_term(body, name, value))
        case ("app" | "if" | "inc", *children):
            return (term[0], *(replace_term(child, name, value) for child in children))
        case ("type_lambda", x, body):
            return ("type_lambda", x, replace_term(body, name, value))
        case ("type_app", f, arg):
            return ("type_app", replace_term(f, name, value), arg)
        case _:
            return term


def fill_annotations(term, name, arg):
    """The instantiated types in this verification are closed."""
    match term:
        case ("lambda", var_name, kind, body):
            return lam(var_name, replace_type(kind, name, arg), fill_annotations(body, name, arg))
        case ("app" | "if" | "inc", *children):
            return (term[0], *(fill_annotations(child, name, arg) for child in children))
        case ("type_lambda", binder, body):
            return term if binder == name else ("type_lambda", binder, fill_annotations(body, name, arg))
        case ("type_app", f, tp):
            return ("type_app", fill_annotations(f, name, arg), replace_type(tp, name, arg))
        case _:
            return term


def value(term):
    return term[0] in {"bool", "int", "lambda", "type_lambda"}


def step(term):
    match term:
        case ("app", f, a):
            if not value(f):
                next_f = step(f)
                return app(next_f, a) if next_f is not None else None
            if not value(a):
                next_a = step(a)
                return app(f, next_a) if next_a is not None else None
            if f[0] == "lambda":
                return replace_term(f[3], f[1], a)
        case ("if", guard, yes, no):
            if guard == TRUE:
                return yes
            if guard == FALSE:
                return no
            next_guard = step(guard)
            if next_guard is not None:
                return choose(next_guard, yes, no)
        case ("type_app", f, arg):
            if f[0] == "type_lambda":
                return fill_annotations(f[2], f[1], arg)
            next_f = step(f)
            if next_f is not None:
                return ("type_app", next_f, arg)
        case ("inc", a):
            if a[0] == "int":
                return ("int", a[1] + 1)
            next_a = step(a)
            if next_a is not None:
                return ("inc", next_a)
    return None


def trace(term):
    terms = [term]
    for _ in range(40):
        nxt = step(terms[-1])
        if nxt is None:
            return terms
        terms.append(nxt)
    raise AssertionError("trace unexpectedly exceeded 40 steps")


@cache
def terms(size):
    if size == 1:
        return (TRUE, FALSE, var("x"))
    result = [lam("x", t, body) for t, body in product((BOOL, arrow(BOOL, BOOL)), terms(size-1))]
    for s in range(1, size-1):
        result.extend(app(f, a) for f, a in product(terms(s), terms(size-1-s)))
    for a in range(1, size-2):
        for b in range(1, size-1-a):
            c = size-1-a-b
            result.extend(choose(g, y, n) for g, y, n in product(terms(a), terms(b), terms(c)))
    return tuple(result)


def record(**fields):
    return ("record", tuple(fields.items()))


def subtype(left, right):
    if left == right:
        return True
    if not (isinstance(left, tuple) and isinstance(right, tuple)) or left[0] != right[0]:
        return False
    if left[0] == "record":
        lf = dict(left[1])
        return all(name in lf and subtype(lf[name], t) for name, t in right[1])
    if left[0] == "arrow":
        return subtype(right[1], left[1]) and subtype(left[2], right[2])
    return False


def resources_per_path(term):
    if term == "use":
        return [1]
    if term == "skip":
        return [0]
    tag, left, right = term
    a, b = resources_per_path(left), resources_per_path(right)
    if tag == "seq":
        return [x + y for x, y in product(a, b)]
    if tag == "if":
        return a + b
    raise ValueError(term)


def main():
    bool_arrow = arrow(BOOL, BOOL)
    negate = lam("z", BOOL, choose(var("z"), FALSE, TRUE))
    false_expr = choose(FALSE, TRUE, FALSE)
    main_term = app(lam("f", bool_arrow, app(var("f"), false_expr)), negate)
    sequence = trace(main_term)
    check("Example main trace", sequence,
          [main_term, app(negate, false_expr), app(negate, FALSE), choose(FALSE, FALSE, TRUE), TRUE])
    check("Example value, steps, and all types",
          (sequence[-1], len(sequence)-1, [type_in(t) for t in sequence]),
          (TRUE, 4, [BOOL]*5))

    f = lam("b", BOOL, lam("k", bool_arrow,
                          choose(var("b"), app(var("k"), FALSE), app(var("k"), TRUE))))
    check("TS-E01 function type and result",
          (type_in(f), trace(app(app(f, FALSE), negate))[-1]),
          (arrow(BOOL, arrow(bool_arrow, BOOL)), FALSE))

    identity = lam("b", BOOL, var("b"))
    ill = choose(TRUE, identity, FALSE)
    check("TS-E02 original type, successor and successor type",
          (type_in(ill), step(ill), type_in(step(ill))), (None, identity, bool_arrow))

    inner = lam("x", BOOL, choose(var("x"), FALSE, TRUE))
    outer_redex = app(app(lam("x", BOOL, inner), TRUE), FALSE)
    check("TS-E03 shadowed trace", trace(outer_redex),
          [outer_redex, app(inner, FALSE), choose(FALSE, FALSE, TRUE), TRUE])

    x = var("x")
    check("TS-E04 open context, open step and closed beta step",
          (type_in(x, {"x": BOOL}), value(x), step(x), step(app(identity, TRUE))),
          (BOOL, False, None, TRUE))

    test_terms = (app(identity, FALSE), app(lam("f", bool_arrow, app(var("f"), TRUE)), FALSE),
                  choose(FALSE, TRUE, var("y")))
    check("TS-E05 checker outcomes", tuple(type_in(e) for e in test_terms), (BOOL, None, None))
    _, f_bad, a_bad = test_terms[1]
    check("TS-E05 rejected argument expectation, given type and missing variable",
          (type_in(f_bad)[1], type_in(a_bad), type_in(test_terms[2][3])),
          (bool_arrow, BOOL, None))

    second = ("type_lambda", "A", ("type_lambda", "B", lam("x", "A", lam("y", "B", var("y")))))
    second_bool = ("type_app", ("type_app", second, BOOL), bool_arrow)
    term = app(app(app(second_bool, TRUE), negate), FALSE)
    check("TS-E06 scheme, instance, and result", (type_in(second), type_in(second_bool),
                                                  type_in(term), trace(term)[-1]),
          (all_type("A", all_type("B", arrow("A", arrow("B", "B")))),
           arrow(BOOL, arrow(bool_arrow, bool_arrow)), BOOL, TRUE))

    # Check the two explicit elaborations of the inferred let-bound type scheme.
    bind = ("type_lambda", "a", ("type_lambda", "b",
             lam("f", arrow("a", "b"), lam("x", "a", app(var("f"), var("x"))))))
    boolean_bind = ("type_app", ("type_app", bind, BOOL), BOOL)
    integer_bind = ("type_app", ("type_app", bind, INT), INT)
    prog_a = app(app(boolean_bind, negate), TRUE)
    prog_b = app(app(integer_bind, lam("n", INT, ("inc", var("n")))), ("int", 7))
    check("TS-E07 scheme, elaborated types and values",
          (type_in(bind), type_in(prog_a), type_in(prog_b), trace(prog_a)[-1], trace(prog_b)[-1]),
          (all_type("a", all_type("b", arrow(arrow("a", "b"), arrow("a", "b")))),
           BOOL, INT, FALSE, ("int", 8)))

    s, d = record(code=INT), record(code=INT, active=BOOL)
    check("TS-E08 record and arrow subtyping",
          (subtype(d, s), subtype(s, d), subtype(arrow(s, d), arrow(d, s)),
           subtype(arrow(d, s), arrow(s, d))),
          (True, False, True, False))

    original = {"code": 4, "active": True}
    replacement = {"code": 5}
    can_read = lambda obj: all(name in obj for name, _ in d[1])
    check("TS-E09 mutable-view counterexample",
          (can_read(original), can_read(replacement), subtype(("ref", d), ("ref", s))),
          (True, False, False))

    first = [7, 9]
    second = [4, 6, 2]
    result = first + second
    check("TS-E10 vector input indices, result index, successor predecessor, and head",
          (len(first), len(second), result, len(result), len(result)-1, result[0]),
          (2, 3, [7, 9, 4, 6, 2], 5, 4, 7))

    expressions = ("use", "skip", ("seq", "use", "use"),
                   ("if", "use", "use"), ("if", "use", "skip"))
    counts = [resources_per_path(e) for e in expressions]
    check("TS-E11 path counts and acceptances",
          (counts, [all(n == 1 for n in c) for c in counts]),
          ([[1], [0], [2], [1, 1], [1, 0]], [True, False, False, True, False]))

    assert type_in(app(TRUE, FALSE)) is None and step(app(TRUE, FALSE)) is None
    total = Counter()
    for n in range(1, 6):
        trial = Counter()
        for term in terms(n):
            kind = type_in(term)
            if kind is None:
                trial["rejected"] += 1
            elif value(term):
                assert step(term) is None
                trial["value"] += 1
            else:
                successor = step(term)
                assert successor is not None and type_in(successor) == kind
                trial["valid step"] += 1
        assert len(terms(n)) == sum(trial.values())
        total.update(trial)
        print(f"TS-E12 size {n}: {len(terms(n))} total, {dict(trial)}, 0 property failures")
    print(f"TS-E12 total by result: {dict(total)}")


if __name__ == "__main__":
    main()
