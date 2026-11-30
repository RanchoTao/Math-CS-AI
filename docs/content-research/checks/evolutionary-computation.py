"""Verify the bit-string, population-selection, and search examples locally."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from random import Random
from statistics import mean


def check(label, got, expected):
    if got != expected:
        raise AssertionError(f"{label}: expected {expected!r}; got {got!r}")
    print(f"{label}: {got}")


def masks(bits, p):
    for mask in product((0, 1), repeat=len(bits)):
        changed = sum(mask)
        weight = p**changed * (1-p)**(len(bits)-changed)
        mutated = tuple(bit ^ flip for bit, flip in zip(bits, mask))
        yield mutated, changed, weight


def improve_probability(bits, p):
    return sum(w for after, _, w in masks(bits, p) if sum(after) > sum(bits))


def one_point(a, b, cut):
    return a[:cut] + b[cut:], b[:cut] + a[cut:]


def select(parent, offspring, plus):
    candidates = [("parent", parent)] if plus else []
    candidates.extend((f"child-{i}", v) for i, v in enumerate(offspring, 1))
    return max(candidates, key=lambda pair: pair[1])


def dominates(left, right):
    return all(a <= b for a, b in zip(left, right)) and any(a < b for a, b in zip(left, right))


def comparison_run(seed, budget, method, score, probability=Q(1, 8)):
    rng = Random(seed)
    current = rng.randrange(256)
    values = [score(current)]
    for _ in range(1, budget):
        if method == "random":
            candidate = rng.randrange(256)
        else:
            mask = sum((1 << bit) for bit in range(8)
                       if rng.randrange(probability.denominator) < probability.numerator)
            candidate = current ^ mask
        observed = score(candidate)
        if observed > values[-1]:
            current = candidate
        values.append(max(values[-1], observed))
    return values


def main():
    bits = (1, 0, 1, 0)
    axis = Counter()
    for after, _, weight in masks(bits, Q(1, 4)):
        up = sum(a == 0 and b == 1 for a, b in zip(bits, after))
        down = sum(a == 1 and b == 0 for a, b in zip(bits, after))
        axis[up, down] += weight
    cases = [axis[i] for i in ((1, 0), (2, 0), (2, 1))]
    exact = improve_probability(bits, Q(1, 4))
    bound = 2 * Q(1, 4) * Q(3, 4)**3
    check("主例：三类掩码、单子概率、三子概率及下界",
          (cases, exact, 1-(1-exact)**3, 1-(1-bound)**3),
          ([Q(54, 256), Q(9, 256), Q(6, 256)], Q(69, 256),
           Q(10_238_013, 16_777_216), Q(1_066_851, 2_097_152)))
    verified = 0
    for length in range(1, 7):
        for parent in product((0, 1), repeat=length):
            for p in (Q(1, 5), Q(1, 3), Q(4, 5)):
                probability = improve_probability(parent, p)
                q = parent.count(0) * p * (1-p)**(length-1)
                for offspring_count in (1, 2, 4):
                    assert 1-(1-probability)**offspring_count >= 1-(1-q)**offspring_count
                    verified += 1
    check("推导：枚举掩码验证概率下界的参数组合", verified, 1134)

    candidates = ["011", "101", "110"]
    numbers = [int(s, 2) for s in candidates]
    scores = [-(x-5)**2 for x in numbers]
    check("EC-E01：解码、分数和最佳编码", (numbers, scores, candidates[scores.index(max(scores))]),
          ([3, 5, 6], [-4, 0, -1], "101"))
    weights = [2, 3, 5]
    draw = [Q(w, sum(weights)) for w in weights]
    two_draw = sum(draw[a] * draw[b] for a, b in product(range(3), repeat=2) if 2 in (a, b))
    check("EC-E02：单次概率和两次至少一中", (draw, two_draw), ([Q(1, 5), Q(3, 10), Q(1, 2)], Q(3, 4)))
    choices = list(combinations([1, 3, 6, 8], 2))
    winners = Counter(map(max, choices))
    check("EC-E03：配对数与两个目标的获胜概率", (len(choices), [Q(winners[i], len(choices)) for i in (8, 6)]),
          (6, [Q(1, 2), Q(1, 3)]))
    children = one_point("10110", "01001", 2)
    check("EC-E04：交叉后代与计数", (children, [s.count("1") for s in children]), (("10001", "01110"), [2, 3]))

    law = Counter()
    for _, flipped, probability in masks((0, 1, 0, 1, 1), Q(1, 5)):
        law[flipped] += probability
    check("EC-E05：零翻转、一翻转、期望和归一化", (law[0], law[1], sum(t*p for t, p in law.items()), sum(law.values())),
          (Q(1024, 3125), Q(256, 625), 1, 1))
    outcomes = [select(7, choices, plus) for choices in ([5, 6, 4], [6, 7, 5]) for plus in (True, False)]
    check("EC-E06：不同替换和同分时的来源", outcomes,
          [("parent", 7), ("child-2", 6), ("parent", 7), ("child-2", 7)])
    parent = (2, -1)
    proposals = [tuple(x+Q(z, 2) for x, z in zip(parent, noise)) for noise in [(-2, 0), (0, 2), (1, 1)]]
    def bowl(point):
        return sum(v*v for v in point)
    check("EC-E07：实值候选、分数、最小者",
          (proposals, list(map(bowl, proposals)), min([parent, *proposals], key=bowl)),
          ([(1, -1), (2, 0), (Q(5, 2), Q(-1, 2))], [2, 4, Q(13, 2)], (1, -1)))
    parent = (1, 1, 1, 1)
    equal = sum(w for after, _, w in masks(parent, Q(1, 4)) if after == parent)
    check("EC-E08：最优状态的严格改进、等分、加号得分",
          (improve_probability(parent, Q(1, 4)), equal, select(4, [2, 3, 1], True)[1]), (0, Q(81, 256), 4))

    trap = {(0, 0): 2, (0, 1): 1, (1, 0): 1, (1, 1): 3}
    changes = list(masks((0, 0), Q(1, 4)))
    neighbors = [trap[point] for point, count, _ in changes if count == 1]
    exit_rate = sum(w for point, _, w in changes if trap[point] > 2)
    check("EC-E09：单翻候选分、双翻概率、期望", (neighbors, exit_rate, 1/exit_rate), ([1, 1], Q(1, 16), 16))
    population = ["000", "001", "011", "111"]
    distances = [sum(a != b for a, b in zip(x, y)) for x, y in combinations(population, 2)]
    collapsed = [sum(a != b for a, b in zip(x, y)) for x, y in combinations(["000"]*4, 2)]
    check("EC-E10：距离和两个群体均值", (distances, mean(map(Q, distances)), mean(collapsed)),
          ([1, 2, 3, 1, 2, 1], Q(5, 3), 0))
    points = {"A": (1, 5), "B": (2, 4), "C": (3, 6), "D": (4, 2), "E": (2, 4)}
    front = [label for label, v in points.items() if not any(dominates(x, v) for x in points.values())]
    check("EC-E11：非支配标签与不同向量数", (front, len({points[i] for i in front})), (["A", "B", "D", "E"], 3))
    observations = ([1, 3, 0, 4], [2, 2, 1, 1])
    numbers = [(mean(map(Q, group)), Q(group.count(0), len(group))) for group in observations]
    check("EC-E12：两个方法的均值与命中率", numbers, [(2, Q(1, 4)), (Q(3, 2), 0)])

    def barrier(value):
        ones = value.bit_count()
        return 10 if ones == 8 else 7 - ones

    for score, optimum in [(int.bit_count, 8), (barrier, 10)]:
        assert max(map(score, range(256))) == optimum
        for method in ("plus", "random"):
            trajectories = [comparison_run(seed, 48, method, score) for seed in (3, 7, 11, 19)]
            assert all(len(run) == 48 and all(y >= x for x, y in zip(run, run[1:])) for run in trajectories)
            finals = [run[-1] for run in trajectories]
            print(f"项目：目标={score.__name__}，方法={method}，终值={finals}，命中={finals.count(optimum)}/4")
    for probability in (Q(1, 8), Q(1, 2)):
        trace = comparison_run(11, 48, "plus", barrier, probability)
        assert len(trace) == 48 and all(b >= a for a, b in zip(trace, trace[1:]))
        print(f"项目：同一初值下 p={probability}，障碍目标起点分数={trace[0]}，终值={trace[-1]}")


if __name__ == "__main__":
    main()
