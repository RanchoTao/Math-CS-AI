"""Recompute animation exercises with exact time steps and independent endpoint checks."""

import cmath
from fractions import Fraction as Q
from itertools import product
import math


def check(label, got, expected):
    if got != expected:
        raise AssertionError(f"{label}: expected {expected!r}; got {got!r}")
    print(f"{label}: {got}")


def round_tuple(values, places=8):
    return tuple(round(value, places) + 0.0 for value in values)


def lerp(a, b, u):
    return (1 - u) * a + u * b


def inverse(length_1, length_2, x, y):
    if x == y == 0 and length_1 == length_2:
        return None  # Infinitely many shoulders with the same folded elbow.
    cosine = Q(x * x + y * y - length_1 * length_1 - length_2 * length_2,
               2 * length_1 * length_2)
    if abs(cosine) > 1:
        return []
    bend = math.acos(cosine)
    elbow_angles = (bend,) if abs(cosine) == 1 else (bend, -bend)
    out = []
    for elbow in elbow_angles:
        unturned = complex(length_1 + length_2 * math.cos(elbow), length_2 * math.sin(elbow))
        shoulder = math.atan2(y, x) - cmath.phase(unturned)
        out.append((shoulder, elbow))
    return out


def forward(length_1, length_2, shoulder, elbow):
    joint = cmath.rect(length_1, shoulder)
    endpoint = joint + cmath.rect(length_2, shoulder + elbow)
    return joint, endpoint


def angles(solution, places=4):
    return [round_tuple(map(math.degrees, pair), places) for pair in solution]


def integrate(x, v, step, count, acceleration, symplectic):
    samples = []
    for _ in range(count):
        next_v = v + step * acceleration(x)
        x += step * (next_v if symplectic else v)
        v = next_v
        samples.append((x, v))
    return samples


def energy(state):
    x, v = state
    return v * v / Q(2) + 2 * x * x


def main():
    result = inverse(4, 3, 4, 3)
    check("主例：肩肘角（度）", angles(result), [(0, 90), (73.7398, -90)])
    forward_pairs = [forward(4, 3, *pair) for pair in result]
    formatted = [(round_tuple((joint.real, joint.imag)), round_tuple((tip.real, tip.imag)))
                 for joint, tip in forward_pairs]
    check("主例：肘位及末端", formatted, [((4, 0), (4, 3)), ((1.12, 3.84), (4, 3))])
    x, y = Q(28, 25) + Q(72, 25), Q(96, 25) - Q(21, 25)
    check("主例：第二支精确分数核对", (x, y, Q(28, 25)**2 + Q(96, 25)**2,
          Q(72, 25)**2 + Q(21, 25)**2), (4, 3, 16, 9))

    cases = 0
    for first, second, x, y in product(range(1, 5), range(1, 5), range(-6, 7), range(-6, 7)):
        result = inverse(first, second, x, y)
        reachable = abs(first - second) ** 2 <= x * x + y * y <= (first + second) ** 2
        assert (result != []) == reachable
        if result is None:
            for shoulder in (0, 0.7, 2.2):
                assert abs(forward(first, second, shoulder, math.pi)[1]) < 1e-12
        else:
            for shoulder, bend in result:
                assert abs(forward(first, second, shoulder, bend)[1] - complex(x, y)) < 1e-12
        cases += 1
    check("推导：长度和整数目标的组合数", cases, 2704)

    parameters = [(time - 1) / 4 for time in (Q(5, 2), Q(5))]
    check("AN-E01：插值参数和位置", (parameters, [lerp(2, 10, u) for u in parameters]),
          ([Q(3, 8), Q(1)], [5, 10]))
    u = Q(1, 4)
    ease = 3*u*u - 2*u*u*u
    velocity = [48 * x * (1 - x) for x in (0, 1)]
    check("AN-E02：缓动系数、缓动与线性位置、两端速度",
          (ease, 8 * ease, 8 * u, velocity, [8, 8]), (Q(5, 32), Q(5, 4), 2, [0, 0], [8, 8]))
    a, b = 170, -170
    delta = (b - a + 180) % 360 - 180
    check("AN-E03：角差、短弧中点、直接中点", (delta, a + Q(delta, 2), Q(a + b, 2)), (20, 180, 0))
    q, r = [0, 0, 0, 1], [0, 0, 0, -1]
    dot = sum(a * b for a, b in zip(q, r))
    midpoint = [Q(a + b, 2) for a, b in zip(q, r)]
    corrected = [Q(a - b, 2) if dot < 0 else Q(a + b, 2) for a, b in zip(q, r)]
    check("AN-E04：普通平均、内积、修正结果及长度平方",
          (midpoint, dot, corrected, sum(c*c for c in corrected)), ([0]*4, -1, [0, 0, 0, 1], 1))

    joint, end = forward(2, 1, math.pi / 2, -math.pi / 2)
    check("AN-E05：肘和末端", (round_tuple((joint.real, joint.imag)), round_tuple((end.real, end.imag))),
          ((0, 2), (1, 2)))
    targets = [(0, 0), (2, 0), (0, 4), (3, 3)]
    solutions = [inverse(3, 1, *point) for point in targets]
    check("AN-E06：平方距离、可达和边界肘角", ([x*x + y*y for x, y in targets],
          [bool(pair) for pair in solutions], [angles(s)[0][1] for s in solutions if s]),
          ([0, 4, 16, 18], [False, True, True, False], [180, 0]))
    solutions = inverse(1, 1, 1, 1)
    check("AN-E07：两解、肘位、末端与不可达",
          (angles(solutions), [[round_tuple((z.real, z.imag)) for z in forward(1, 1, *pair)] for pair in solutions],
           inverse(1, 1, 3, 0)), ([(0, 90), (90, -90)], [[(1, 0), (1, 1)], [(0, 1), (1, 1)]], []))

    blend = [lerp(a, b, Q(1, 4)) for a, b in zip((2, 3), (6, 1))]
    moved = [lerp(a + 3, b + 3, Q(1, 4)) for a, b in zip((2, 3), (6, 1))]
    check("AN-E08：混合顶点及统一平移", (blend, [a - b for a, b in zip(moved, blend)]),
          ([3, Q(5, 2)], [3, 3]))
    initial = (Q(1), Q(0))
    spring = lambda x: -4*x
    explicit = integrate(*initial, Q(1, 4), 1, spring, False)[0]
    symplectic = integrate(*initial, Q(1, 4), 1, spring, True)[0]
    check("AN-E09：初能量及两方法的一步状态和能量",
          (energy(initial), explicit, energy(explicit), symplectic, energy(symplectic)),
          (2, (1, -1), Q(5, 2), (Q(3, 4), -1), Q(13, 8)))

    gravity = lambda _y: -10
    run = integrate(Q(0), Q(5), Q(1, 10), 3, gravity, True)
    t = Q(3, 10)
    exact = 5*t - 5*t*t
    check("AN-E10：位置、速度、解析位置及有符号误差",
          ([x for x, _ in run], [v for _, v in run], exact, run[-1][0] - exact),
          ([Q(2, 5), Q(7, 10), Q(9, 10)], [4, 3, 2], Q(21, 20), Q(-3, 20)))
    before = -1
    trial = Q("0.04") + Q("0.1") * before
    after = -Q(1, 2) * before
    check("AN-E11：试探位置、投影状态以及动能比", (trial, (max(trial, 0), after), (after / before)**2),
          (Q(-3, 50), (0, Q(1, 2)), Q(1, 4)))
    fine = integrate(Q(0), Q(5), Q(1, 20), 6, gravity, True)
    coarse_error, fine_error = abs(run[-1][0] - exact), abs(fine[-1][0] - exact)
    check("AN-E12：细步速度终点、粗细误差及比值",
          ([v for _, v in fine], fine[-1][0], coarse_error, fine_error, coarse_error / fine_error),
          ([Q(9, 2), 4, Q(7, 2), 3, Q(5, 2), 2], Q(39, 40), Q(3, 20), Q(3, 40), 2))

    xmax = 0
    for u in (Q(i, 10) for i in range(11)):
        target = lerp(2, 4, u), lerp(0, 3, u)
        for pair in inverse(4, 3, *target):
            point = forward(4, 3, *pair)[1]
            xmax = max(xmax, abs(point - complex(*target)))
    check("项目：11 个插值触点末端误差达标，远目标拒绝", (xmax < 1e-12, inverse(4, 3, 8, 0)), (True, []))
    for h in (Q(1, 4), Q(1, 8)):
        steps = int(1/h)
        sample = integrate(*initial, h, steps, spring, True)
        print(f"项目：t=1，步长 {h}，终态 {sample[-1]}，终能量 {energy(sample[-1])}")


if __name__ == "__main__":
    main()
