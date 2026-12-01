from bisect import bisect_right
from collections import Counter
from fractions import Fraction as Q
from itertools import accumulate, product
from math import inf, isclose, log, prod, sqrt
from random import Random

BITS = ("0", "1")
WORDS = tuple(a + b for a, b in product(BITS, repeat=2))
UNIFORM = dict.fromkeys(WORDS, Q(1, 4))


def mass(word, rows):
    return prod(
        rows[word[:i]] if bit == "1" else 1 - rows[word[:i]]
        for i, bit in enumerate(word)
    )


def nll(probabilities):
    probabilities = tuple(probabilities)
    if not all(probabilities):
        return inf
    return -sum(log(p) for p in probabilities) / len(probabilities)


def draw(distribution, u):
    return tuple(distribution)[bisect_right(tuple(accumulate(distribution.values())), u)]


def distance(reference, observed):
    return sum(abs(reference[k] - observed.get(k, 0)) for k in reference) / 2


def report(name, actual, expected):
    assert actual == expected, (name, actual, expected)
    print(f"{name}: {actual}")


def main():
    rows_tested = 0
    for n in (1, 2, 3):
        prefixes = ["".join(s) for i in range(n) for s in product(BITS, repeat=i)]
        words = ["".join(s) for s in product(BITS, repeat=n)]
        for entries in product((Q(0), Q(1, 3), Q(1)), repeat=len(prefixes)):
            rows = dict(zip(prefixes, entries))
            masses = [mass(word, rows) for word in words]
            assert all(p >= 0 for p in masses) and sum(masses) == 1
            rows_tested += 1
    report("Derivation normalized tables", rows_tested, 2217)

    night = {"": Q(3, 5), "0": Q(1, 4), "1": Q(2, 3)}
    night_joint = {word: mass(word, night) for word in WORDS}
    report("Example joint", tuple(night_joint.values()), (Q(3, 10), Q(1, 10), Q(1, 5), Q(2, 5)))
    observed = [night_joint[word] for word in ("01", "11", "11")]
    report("Example likelihood", prod(observed), Q(2, 125))
    assert isclose(nll(observed), log(Q(125, 2)) / 3)
    print(f"Example mean NLL: {nll(observed):.10f}")

    observations = (0, 0, 1, 0, 2, 2)
    counts = Counter(observations)
    empirical = {k: Q(counts[k], len(observations)) for k in (0, 1, 2)}
    report("GM-E01 probabilities and bounds",
           (tuple(empirical.values()), tuple(accumulate(empirical.values()))),
           ((Q(1, 2), Q(1, 6), Q(1, 3)), (Q(1, 2), Q(2, 3), 1)))
    assert [draw(empirical, u) for u in (Q(0), Q(1, 2), Q(2, 3))] == [0, 1, 2]

    joint = [p * p_one for p, p_one in ((Q(3, 4), Q(1, 5)), (Q(1, 4), Q(4, 5)))]
    report("GM-E02 joint, marginal, posterior and generation",
           (tuple(joint), sum(joint), joint[-1] / sum(joint), joint[-1] / Q(1, 4)),
           ((Q(3, 20), Q(1, 5)), Q(7, 20), Q(4, 7), Q(4, 5)))

    joint = [p * p_one for p, p_one in ((Q(2, 3), Q(1, 4)), (Q(1, 3), Q(3, 4)))]
    report("GM-E03 joint, marginal and posterior",
           (tuple(joint), sum(joint), joint[-1] / sum(joint)),
           ((Q(1, 6), Q(1, 4)), Q(5, 12), Q(3, 5)))

    roots = (Q(1, 2), Q(3, 4))
    report("GM-E04 squared bounds and interval mass",
           (tuple(r**2 for r in roots), roots[1] - roots[0]), ((Q(1, 4), Q(9, 16)), Q(1, 4)))
    for x in (0.04, 0.25, 0.64):
        step = 1e-6
        slope = (sqrt(x + step) - sqrt(x - step)) / (2 * step)
        assert isclose(slope, 1 / (2 * sqrt(x)), rel_tol=1e-8)
    print("GM-E04 density checked at x = 0.04, 0.25, 0.64")

    points = [(u, u) for u in (Q(2 * i + 1, 200) for i in range(100))]
    report("GM-E05 sample count, on diagonal, square-cover areas",
           (len(points), sum(x == y for x, y in points), [n * Q(1, n)**2 for n in (10, 100, 1000)]),
           (100, 100, [Q(1, 10), Q(1, 100), Q(1, 1000)]))

    path = {"": Q(3, 4), "1": Q(1, 5), "10": Q(1, 2)}
    p = mass("101", path)
    report("GM-E06 likelihood", p, Q(3, 10))
    assert isclose(nll((p,)), log(Q(10, 3)))
    print(f"GM-E06 NLL: {nll((p,)):.10f}")

    report("GM-E07 upper bounds and draws",
           (tuple(accumulate(night_joint.values())), [draw(night_joint, u) for u in
             (Q(0), Q(3, 10), Q(2, 5), Q(3, 5), Q(999, 1000))]),
           ((Q(3, 10), Q(2, 5), Q(3, 5), 1), ["00", "01", "10", "11", "11"]))

    ps = [(Q(3, 4), Q(3, 4), Q(1, 4)), (Q(1, 2),) * 3]
    report("GM-E08 likelihoods", tuple(map(prod, ps)), (Q(9, 64), Q(1, 8)))
    assert nll(ps[0]) < nll(ps[1])
    print(f"GM-E08 winner A, NLLs: {nll(ps[0]):.10f}, {nll(ps[1]):.10f}")

    target = (Q(1, 5), Q(4, 5))
    ignored = (Q(1, 2), Q(1, 2))
    errors = tuple(abs(a - b) for a, b in zip(target, ignored))
    report("GM-E09 pooled marginals and conditional errors",
           (sum(target) / 2, sum(ignored) / 2, errors, sum(errors) / 2),
           (Q(1, 2), Q(1, 2), (Q(3, 10), Q(3, 10)), Q(3, 10)))

    paired = dict(zip(WORDS, (Q(1, 2), Q(0), Q(0), Q(1, 2))))
    marginals = [tuple(sum(model[w] for w in WORDS if w[i] == "1") for i in range(2))
                 for model in (UNIFORM, paired)]
    report("GM-E10 marginals, support coverage, TV",
           (marginals, Q(sum(v > 0 for v in paired.values()), len(WORDS)), distance(UNIFORM, paired)),
           ([(Q(1, 2), Q(1, 2))] * 2, Q(1, 2), Q(1, 2)))

    untrained = (Q(1), Q(0))
    smooth = tuple(Q(4, 5) * p + Q(1, 5) * Q(1, 2) for p in untrained)
    report("GM-E11 original NLL, smoothed probabilities, likelihood",
           (nll(untrained), smooth, prod(smooth)), (inf, (Q(9, 10), Q(1, 10)), Q(9, 100)))
    assert isclose(nll(smooth), log(Q(100, 9)) / 2)
    print(f"GM-E11 smoothed NLL: {nll(smooth):.10f}")

    datasets = ((3, 1, 2, 2), (4, 0, 0, 4))
    metrics = [(distance(UNIFORM, dict(zip(WORDS, (Q(k, sum(c)) for k in c)))),
                sum(k > 0 for k in c), len(c)) for c in datasets]
    report("GM-E12 empirical TV, observed categories, reference categories",
           metrics, [(Q(1, 8), 4, 4), (Q(1, 2), 2, 4)])

    day = {"": Q(2, 5), "0": Q(2, 3), "1": Q(1, 4)}
    day_joint = {word: mass(word, day) for word in WORDS}
    report("Project day, pooled and ignored-condition TV",
           (tuple(day_joint.values()), {w: (day_joint[w] + night_joint[w]) / 2 for w in WORDS},
            (distance(day_joint, UNIFORM), distance(night_joint, UNIFORM))),
           ((Q(1, 5), Q(2, 5), Q(3, 10), Q(1, 10)), UNIFORM, (Q(1, 5), Q(1, 5))))

    for name, rows, joint in (("day", day, day_joint), ("night", night, night_joint)):
        def sequential(a, b):
            prefix = "1" if a < rows[""] else "0"
            return prefix + ("1" if b < rows[prefix] else "0")

        grid = tuple(Q(i, 60) for i in range(60))
        seq_counts = Counter(sequential(a, b) for a, b in product(grid, repeat=2))
        cdf_counts = Counter(draw(joint, u) for u in grid)
        assert all(Q(seq_counts[w], 3600) == joint[w] == Q(cdf_counts[w], 60) for w in WORDS)
        for seed in (17, 29):
            rng = Random(seed)
            draws = Counter(sequential(grid[rng.randrange(60)], grid[rng.randrange(60)])
                            for _ in range(300))
            frequencies = {w: Q(draws[w], 300) for w in WORDS}
            print(f"Project {name}, seed {seed}: {dict(draws)}, TV = {distance(joint, frequencies)}, empirical NLL = {nll(joint[w] for w, v in draws.items() for _ in range(v)):.6f}")


if __name__ == "__main__":
    main()
