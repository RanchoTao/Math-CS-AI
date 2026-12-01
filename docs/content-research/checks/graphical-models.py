from fractions import Fraction as Q
from itertools import permutations, product
from math import prod, sqrt
from random import Random

BINARY = (0, 1)


def rows(scope, fn):
    return scope, {values: fn(*values) for values in product(BINARY, repeat=len(scope))}


def read(factor, state):
    scope, table = factor
    return table[tuple(state[v] for v in scope)]


def restrict(factor, evidence):
    scope = tuple(v for v in factor[0] if v not in evidence)
    return rows(scope, lambda *data: read(factor, evidence | dict(zip(scope, data))))


def multiply(factors):
    scope = tuple(dict.fromkeys(v for s, _ in factors for v in s))
    return rows(scope, lambda *data: prod(read(f, dict(zip(scope, data))) for f in factors))


def sum_out(factor, variable):
    scope = tuple(v for v in factor[0] if v != variable)
    return rows(scope, lambda *data: sum(
        read(factor, dict(zip(scope, data)) | {variable: value}) for value in BINARY))


def eliminate(factors, evidence, order):
    active = [restrict(f, evidence) for f in factors]
    costs = []
    for var in order:
        bucket = [f for f in active if var in f[0]]
        active = [f for f in active if var not in f[0]]
        joint = multiply(bucket)
        costs.append(len(joint[1]))
        active.append(sum_out(joint, var))
    return multiply(active), tuple(costs)


def exhaustive(factors, query, evidence):
    scope = tuple(dict.fromkeys(v for variables, _ in factors for v in variables))
    remaining = tuple(v for v in scope if v not in query and v not in evidence)

    def query_weight(*values):
        fixed = evidence | dict(zip(query, values))
        return sum(prod(read(f, fixed | dict(zip(remaining, h))) for f in factors)
                   for h in product(BINARY, repeat=len(remaining)))

    return rows(query, query_weight)


def normalize(factor):
    denominator = sum(factor[1].values())
    if denominator == 0:
        raise ValueError("the evidence has zero weight")
    return {key: Q(weight) / denominator for key, weight in factor[1].items()}


def cpd(parent, target, p_one):
    return rows(tuple(parent) + (target,),
                lambda *data: p_one(*data[:-1]) if data[-1] else 1 - p_one(*data[:-1]))


def report(name, actual, expected):
    assert actual == expected, (name, actual, expected)
    print(f"{name}: {actual}")


def main():
    priors = (
        cpd("", "A", lambda: Q(1, 3)),
        cpd("A", "B", lambda a: (Q(1, 4), Q(3, 4))[a]),
        cpd("B", "C", lambda b: (Q(1, 5), Q(4, 5))[b]),
        cpd("C", "D", lambda c: (Q(1, 4), Q(3, 4))[c]),
    )
    evidence = {"D": 1}
    m_c = sum_out(multiply([priors[2], restrict(priors[3], evidence)]), "C")
    m_b = sum_out(multiply([priors[1], m_c]), "B")
    report("Example messages", (tuple(m_c[1].values()), tuple(m_b[1].values())),
           ((Q(7, 20), Q(13, 20)), (Q(17, 40), Q(23, 40))))
    query, costs = eliminate(priors, evidence, "CB")
    query_enum = exhaustive(priors, ("A",), evidence)
    assert query == query_enum
    report("Example weights, evidence, posterior",
           (tuple(query[1].values()), sum(query[1].values()), tuple(normalize(query).values())),
           ((Q(17, 60), Q(23, 120)), Q(19, 40), (Q(34, 57), Q(23, 57))))

    configuration = dict(zip("ABCD", (1, 0, 1, 0)))
    terms = tuple(read(f, configuration) for f in priors)
    report("PGM-E01 factors and joint", (terms, prod(terms)),
           ((Q(1, 3), Q(1, 4), Q(1, 5), Q(1, 4)), Q(1, 240)))

    fork = (
        cpd("", "B", lambda: Q(1, 2)),
        cpd("B", "A", lambda b: (Q(1, 4), Q(3, 4))[b]),
        cpd("B", "C", lambda b: (Q(1, 5), Q(4, 5))[b]),
    )
    fork_joint = exhaustive(fork, ("A", "C"), {})[1]
    fork_margins = [exhaustive(fork, (v,), {})[1][(1,)] for v in "AC"]
    conditioned_fork = normalize(exhaustive(fork, ("A", "C"), {"B": 1}))
    report("PGM-E02 joint, marginals, product, conditioned joint",
           (fork_joint[(1, 1)], fork_margins, prod(fork_margins), conditioned_fork[(1, 1)]),
           (Q(13, 40), [Q(1, 2), Q(1, 2)], Q(1, 4), Q(3, 5)))

    collider = (
        cpd("", "X", lambda: Q(1, 2)),
        cpd("", "Y", lambda: Q(1, 2)),
        cpd("XY", "Z", lambda x, y: (Q(1, 5), Q(3, 5), Q(3, 5), Q(4, 5))[2 * x + y]),
    )
    z_one = exhaustive(collider, ("X",), {"Z": 1})
    z_cond = tuple(normalize(exhaustive(collider, ("X",), {"Z": 1, "Y": y}))[(1,)] for y in BINARY)
    unconditional = tuple(normalize(exhaustive(collider, ("X",), {"Y": y}))[(1,)] for y in BINARY)
    report("PGM-E03 evidence, posterior, Y-conditioned posteriors, unobserved",
           (sum(z_one[1].values()), normalize(z_one)[(1,)], z_cond, unconditional),
           (Q(11, 20), Q(7, 11), (Q(3, 4), Q(4, 7)), (Q(1, 2), Q(1, 2))))

    w = cpd("Z", "W", lambda z: (Q(1, 4), Q(3, 4))[z])
    w_cond = sum_out(multiply([collider[2], restrict(w, {"W": 1})]), "Z")
    post_w = tuple(normalize(exhaustive(collider + (w,), ("X",), {"W": 1, "Y": y}))[(1,)]
                   for y in BINARY)
    report("PGM-E04 likelihood row and posteriors",
           (tuple(w_cond[1].values()), post_w),
           ((Q(7, 20), Q(11, 20), Q(11, 20), Q(13, 20)), (Q(11, 18), Q(13, 24))))

    mrf = (
        rows(tuple("AB"), lambda a, b: 3 if a == b else 1),
        rows(tuple("BC"), lambda b, c: 2 if b == c else 1),
        rows(tuple("A"), lambda a: a + 1),
    )
    mrf_joint = exhaustive(mrf, tuple("ABC"), {})
    report("PGM-E05 partition, joint 111, marginal A=1",
           (sum(mrf_joint[1].values()), normalize(mrf_joint)[(1, 1, 1)],
            normalize(exhaustive(mrf, ("A",), {}))[(1,)]),
           (36, Q(1, 3), Q(2, 3)))

    conditional = normalize(exhaustive(mrf, ("A", "C"), {"B": 1}))
    only_a = normalize(exhaustive(mrf, ("A",), {"B": 1}))
    only_c = normalize(exhaustive(mrf, ("C",), {"B": 1}))
    assert all(conditional[(a, c)] == only_a[(a,)] * only_c[(c,)] for a, c in product(BINARY, repeat=2))
    report("PGM-E06 conditional marginals and joint", (only_a[(1,)], only_c[(1,)], conditional[(1, 1)]),
           (Q(6, 7), Q(2, 3), Q(4, 7)))

    parity = (rows(tuple("ABC"), lambda a, b, c: 1 + (a + b + c) % 2),
              rows(("A",), lambda a: 3 if a else 1))
    parity_joint = exhaustive(parity, tuple("ABC"), {})
    report("PGM-E07 edges, partition, 111",
           (sum(len(scope) for scope, _ in parity), sum(parity_joint[1].values()),
            normalize(parity_joint)[(1, 1, 1)]), (4, 24, Q(1, 4)))

    other_query, other_costs = eliminate(priors, evidence, "BC")
    report("PGM-E08 elimination order, costs, same posterior",
           (costs, other_costs, query[1] == other_query[1] == query_enum[1], normalize(other_query)[(1,)]),
           ((4, 4), (8, 4), True, Q(23, 57)))

    star = tuple(rows(("H", leaf), lambda h, x: 2 if h == x else 1) for leaf in "ABCD")
    star_enum = exhaustive(star, ("D",), {})
    traces = []
    for order in ("HABC", "ABCH"):
        values, sizes = eliminate(star, {}, order)
        assert values[1] == star_enum[1]
        traces.append((max(sizes), normalize(values)[(1,)]))
    report("PGM-E09 star maximum product entries and posterior", traces, [(32, Q(1, 2)), (4, Q(1, 2))])

    b_by_a = cpd("A", "B", lambda a: (Q(1, 4), Q(3, 4))[a])
    zero = exhaustive((cpd("", "A", lambda: Q(0)), b_by_a), ("B",), {"A": 1})
    try:
        normalize(zero)
    except ValueError:
        print("PGM-E10 zero evidence: ValueError")
    else:
        raise AssertionError("zero evidence was accepted")
    positive = exhaustive((cpd("", "A", lambda: Q(1, 10)), b_by_a), ("B",), {"A": 1})
    report("PGM-E10 positive evidence weights and normalized values",
           (tuple(positive[1].values()), tuple(normalize(positive).values())),
           ((Q(1, 40), Q(3, 40)), (Q(1, 4), Q(3, 4))))

    posterior = rows(tuple("XY"), lambda x, y: Q((9, 8, 12, 1)[2 * x + y], 30))
    mode = max(posterior[1], key=posterior[1].get)
    by_x = sum_out(posterior, "Y")[1]
    report("PGM-E11 joint mode, weights by X, marginal mode",
           (mode, tuple(by_x.values()), max(by_x, key=by_x.get)[0]),
           ((1, 0), (Q(17, 30), Q(13, 30)), 0))

    rare = priors[:3] + (cpd("C", "D", lambda c: (Q(1, 19), Q(3, 19))[c]),)
    rare_q = exhaustive(rare, ("A",), evidence)
    p_e = sum(rare_q[1].values())
    p_a = normalize(rare_q)[(1,)]
    report("PGM-E12 evidence, posterior, expected accepted counts",
           (p_e, p_a, [n * p_e for n in (1000, 10000)]),
           (Q(1, 10), Q(23, 57), [100, 1000]))
    for n in (1000, 10000):
        for seed in (8, 31):
            rng = Random(seed)
            accepted = winners = 0
            for _ in range(n):
                state = {}
                for f, var in zip(rare, "ABCD"):
                    p = read(f, state | {var: 1})
                    state[var] = int(rng.randrange(p.denominator) < p.numerator)
                if state["D"]:
                    accepted += 1
                    winners += state["A"]
            assert accepted > 0
            stderr = sqrt(p_a * (1 - p_a) / accepted)
            print(f"PGM-E12 n={n} seed={seed}: retained={accepted}, estimate={winners / accepted:.5f}, SE={stderr:.5f}")

    project_comparisons = 0
    for e in ({}, {"D": 1}, {"C": 0, "D": 0}):
        hidden = tuple(v for v in "BCD" if v not in e)
        targets = exhaustive(priors, ("A",), e)[1]
        for order in permutations(hidden):
            tentative, _ = eliminate(priors, e, order)
            assert tentative[1] == targets
            project_comparisons += 1
    report("Project exhaustive/order/evidence comparisons", project_comparisons, 9)


if __name__ == "__main__":
    main()
