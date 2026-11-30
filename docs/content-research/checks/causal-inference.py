"""Exact arithmetic checks for the Causal Inference lesson."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(label, actual, flush=True)


def estimate(rows):
    # Per stratum: treated count, treated successes, control count, control successes.
    total = sum(n1 + n0 for n1, _, n0, _ in rows)
    if any(n1 <= 0 or n0 <= 0 for n1, _, n0, _ in rows):
        raise ValueError("A stratum has no support for one of the treatments")
    standardized, weighted, crude_means = [], [], []
    for arm in range(2):
        offset = 2 * arm
        standardized.append(sum(F(r[0] + r[2], total) * F(r[offset+1], r[offset]) for r in rows))
        weighted.append(sum(F(r[offset+1], F(r[offset], r[0] + r[2])) for r in rows) / total)
        crude_means.append(F(sum(r[offset+1] for r in rows), sum(r[offset] for r in rows)))
    return tuple(standardized), tuple(weighted), tuple(crude_means)


def main():
    reminder = [(450, 225, 150, 60), (100, 90, 300, 240)]
    standard, weighted, raw = estimate(reminder)
    check("Example (standardized, weighted, crude risks, crude difference)",
          (standard, weighted, raw, raw[0] - raw[1]),
          ((F(33, 50), F(14, 25)), (F(33, 50), F(14, 25)), (F(63, 110), F(2, 3)), F(-31, 330)))
    check("Example (weighted totals, adjusted difference, decimal crude difference)",
          (tuple(x * 1000 for x in weighted), standard[0] - standard[1], round(float(raw[0]-raw[1]), 5)),
          ((660, 560), F(1, 10), -0.09394))

    potential = [(0,1), (0,1), (1,1), (1,0), (0,0), (0,0)]
    assigned = [1,0,1,0,1,0]
    effects = tuple(y1 - y0 for y0, y1 in potential)
    check("CI-E01", (effects, F(sum(effects), len(potential)),
                      tuple(p[a] for a, p in zip(assigned, potential))),
          ((1,1,0,-1,0,0), F(1,6), (1,0,1,1,0,0)))

    for model in (lambda a, u: a, lambda a, u: u):
        counts = Counter((u, model(u, u)) for u in (0, 1))
        assert counts == {(0, 0): 1, (1, 1): 1}
    effect_a = F(sum(1 for u in (0,1)) - sum(0 for u in (0,1)), 2)
    effect_u = F(sum(u for u in (0,1)) - sum(u for u in (0,1)), 2)
    check("CI-E02 (observational joint law, two causal effects)",
          ({p: F(n,2) for p,n in counts.items()}, (effect_a, effect_u)),
          ({(0,0): F(1,2), (1,1): F(1,2)}, (1,0)))
    print("CI-E03: condition on L to block the fork; conditioning on C opens the collider path")

    bounds = sorted(F(1,2)*F(1,5) + F(1,2)*(F(3,5)-q) for q in (0,1))
    check("CI-E04", bounds, [F(-1,10), F(2,5)])
    t, c = F(48,80), F(32,80)
    check("CI-E05", (t,c,t-c,t/c), (F(3,5),F(2,5),F(1,5),F(3,2)))

    second = [(10,6,40,16), (40,32,10,7)]
    standard, weighted, raw = estimate(second)
    check("CI-E06", (standard, standard[0]-standard[1], raw, raw[0]-raw[1]),
          ((F(7,10),F(11,20)), F(3,20), (F(19,25),F(23,50)), F(3,10)))
    chance = F(1,2)*F(1,100)
    w = 1/F(1,100)
    check("CI-E07", (chance, w, chance*w, chance*w*w-(chance*w)**2),
          (F(1,200),100,F(1,2),F(199,4)))

    select = [(a,u) for a,u in product((0,1), repeat=2) if a or u]
    conditional = []
    for arm in (1,0):
        ys = [u for a,u in select if a == arm]
        conditional.append(F(sum(ys), len(ys)))
    randomized = tuple(F(sum(u for u in range(2)), 2) for _ in range(2))
    check("CI-E08", (len(select), tuple(conditional), conditional[0]-conditional[1], randomized),
          (3,(F(1,2),1),F(-1,2),(F(1,2),F(1,2))))

    latent = next(u for u in (0,1) if 0 ^ u == 1)
    y1 = 1 ^ latent
    xor_ate = F(sum((1 ^ u) - (0 ^ u) for u in (0,1)), 2)
    check("CI-E09", (latent, y1, xor_ate), (1,0,0))

    distribution = ((0, F(3,4)), (1, F(1,4)))
    means = [sum(prob*(a ^ u) for u,prob in distribution) for a in (0,1)]
    for m in (0,1):
        fixed = [sum(prob*m for _,prob in distribution) for _ in (0,1)]
        assert fixed[1] - fixed[0] == 0
    check("CI-E10", (means, means[1] - means[0]), ([F(1,4),F(3,4)], F(1,2)))

    for case in (reminder, second):
        std, ipw, _ = estimate(case)
        assert std == ipw
    try:
        estimate([(40,12,0,0)])
    except ValueError:
        rejected = True
    else:
        rejected = False
    check("CI-E11 (second example, zero support rejected)", (weighted, rejected),
          ((F(7,10), F(11,20)), True))

    counts = [600,400]
    allocation = [tuple([n//2]*2) for n in counts]
    groups = [F(n,sum(counts)) for n in counts]
    check("CI-E12", (allocation, groups, [F(a,n) for (a,b),n in zip(allocation,counts)]),
          ([(300,300),(200,200)], [F(3,5), F(2,5)], [F(1,2), F(1,2)]))


if __name__ == "__main__":
    main()
