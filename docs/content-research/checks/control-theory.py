"""Recompute control-theory examples with exact 2-by-2 algebra and state simulation."""

from fractions import Fraction as Q
from itertools import product
from math import exp, isclose, log


def check(label, got, expected):
    if got != expected:
        raise AssertionError(f"{label}: expected {expected!r}; got {got!r}")
    print(f"{label}: {got}")


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def matrix_vector(matrix, vector):
    return tuple(dot(row, vector) for row in matrix)


def determinant(matrix):
    (a, b), (c, d) = matrix
    return a*d - b*c


def rank(matrix):
    return 2 if determinant(matrix) != 0 else int(any(x for row in matrix for x in row))


def trace(matrix):
    return matrix[0][0] + matrix[1][1]


def polynomial(matrix):
    return -trace(matrix), determinant(matrix)


def columns(first, second):
    return (first[0], second[0]), (first[1], second[1])


def subtract_outer(matrix, column, row):
    return tuple(tuple(a - b * k for a, k in zip(r, row)) for r, b in zip(matrix, column))


def place_2x2(a, b, alpha, beta):
    transform = columns(b, matrix_vector(a, b))
    det = determinant(transform)
    if det == 0:
        raise ValueError("Non-invertible reachability basis")
    (r, s), (t, u) = transform
    k1 = trace(a) + alpha
    k2 = beta - determinant(a) + trace(a) * k1
    return Q(k1*u - k2*t, det), Q(-k1*s + k2*r, det)


def exact_slide(t):
    return 3 * exp(-2*t) - 2 * exp(-3*t), -6 * exp(-2*t) + 6 * exp(-3*t)


def first_four(kappa, reference=0, initial=4, cap=None):
    x = Q(initial)
    states = [x]
    actions = []
    for _ in range(4):
        action = kappa * (reference - x)
        if cap is not None:
            action = min(cap, max(-cap, action))
        x += action
        states.append(x)
        actions.append(action)
    return states, actions


def slide(step, controller, cap=None):
    p, v = 1.0, 0.0
    estimate_p, estimate_v = 0.0, 0.0
    trace_rows = []
    for _ in range(round(1 / step)):
        if controller == "open":
            command = 0.0
        elif controller == "full":
            command = -6*p - 5*v
        else:
            command = -6*estimate_p - 5*estimate_v
        actual = command if cap is None else min(cap, max(-cap, command))
        residual = p - estimate_p
        estimate_p += step * (estimate_v + 9*residual)
        estimate_v += step * (actual + 20*residual)
        p, v = p + step*v, v + step*actual
        trace_rows.append((p, v, p - estimate_p, v - estimate_v, actual, command != actual))
    return trace_rows


def main():
    a, b = ((0, 1), (0, 0)), (0, 1)
    k = place_2x2(a, b, 5, 6)
    closed = subtract_outer(a, b, k)
    check("主例：可控基行列式、反馈和闭环多项式", (determinant(columns(b, matrix_vector(a, b))), k,
          polynomial(closed)), (-1, (6, 5), (5, 6)))
    check("主例：位置组合系数及两个初值", (3, -2, 3 - 2, -2*3 - 3*(-2)), (3, -2, 1, 0))
    for t in (0.0, 0.25, 0.5, 1, 2):
        state = exact_slide(t)
        derivative = (state[1], 12 * exp(-2*t) - 18 * exp(-3*t))
        assert all(isclose(f, g, abs_tol=1e-12) for f, g in zip(matrix_vector(closed, state), derivative))
        print(f"主例：t={t}，位置={state[0]:.8f}，速度={state[1]:.8f}")

    cases = 0
    for w, x, y, z, p, q in product(range(-1, 2), repeat=6):
        ma, vb = ((w, x), (y, z)), (p, q)
        if determinant(columns(vb, matrix_vector(ma, vb))) == 0:
            continue
        for alpha, beta in ((5, 6), (0, 4), (-3, -2)):
            gain = place_2x2(ma, vb, alpha, beta)
            assert polynomial(subtract_outer(ma, vb, gain)) == (alpha, beta)
            cases += 1
    print(f"推导：{cases} 组实系数与可控整矩阵均匹配")

    t = log(2) / 2
    check("CO-E01：平衡、指定时刻状态与斜率", (Q(4, 2), 2-exp(-2*t), 2*exp(-2*t)),
          (2, 1.5, 1))
    h = [Q(1), Q(1, 2)]
    euler = [1 - 3*step for step in h]
    exact = [exp(-3*step) for step in h]
    check("CO-E02：欧拉乘数与稳定判定", (euler, [abs(v) < 1 for v in euler], [0 < v < 1 for v in exact]),
          ([-2, Q(-1, 2)], [False, True], [True, True]))
    print(f"CO-E02：精确采样乘子 {exact}")

    a = ((1, 1), (0, 1))
    vectors = [(0, 1), (1, 0)]
    controllability = [columns(b, matrix_vector(a, b)) for b in vectors]
    check("CO-E03：可控矩阵与秩", (controllability, list(map(rank, controllability))),
          ([((0, 1), (1, 1)), ((1, 1), (0, 0))], [2, 1]))
    observability = [(r, tuple(dot(r, col) for col in zip(*a))) for r in [(1, 0), (0, 1)]]
    check("CO-E04：可观矩阵秩和两个不可区分输出的初导",
          (list(map(rank, observability)), [matrix_vector(observability[1], x) for x in ((1, 0), (3, 0))]),
          ([2, 1], [(0, 0), (0, 0)]))
    b = (0, 1)
    k = place_2x2(a, b, 3, 2)
    check("CO-E05：K 和闭环多项式", (k, polynomial(subtract_outer(a, b, k))), ((6, 5), (3, 2)))
    r, d, gain = 2, -1, 3
    equilibrium = Q(gain*r + d, 1 + gain)
    check("CO-E06：P 控制的极点、稳态及静差", (-1-gain, equilibrium, r-equilibrium), (-4, Q(5, 4), Q(3, 4)))

    ideal_a, c = ((0, 1), (0, 0)), (1, 0)
    dual_a = tuple(zip(*ideal_a))
    observer = place_2x2(dual_a, c, 9, 20)
    check("CO-E07：L 和误差多项式", (observer, polynomial(subtract_outer(ideal_a, observer, c))),
          ((9, 20), (9, 20)))
    r, w, p, i = 2, -1, 2, 2
    pi_matrix = ((-1-p, i), (-1, 0))
    x_eq = r
    z_eq = Q(x_eq - w - p * (r - x_eq), i)
    u_eq = p * (r - x_eq) + i * z_eq
    check("CO-E08：PI 的多项式、平衡与原式残差", (polynomial(pi_matrix), (x_eq, z_eq, u_eq), -x_eq+u_eq+w),
          ((3, 2), (2, Q(3, 2), 3), 0))
    t = log(2)
    check("CO-E09：零输入的隐藏模态和常值输入示例的输出",
          (0, exp(t), Q(3) * (1 - exp(-t))), (0, 2, 1.5))

    loss = lambda u: (3 + u)**2 + 2*u*u
    optimum = -Q(6, 2*3)
    check("CO-E10：最优控制、次态及三种代价", (optimum, 3+optimum, loss(optimum), loss(0), loss(-3)),
          (-1, 2, 6, 9, 18))
    kappas = [Q(1, 2), Q(5, 2)]
    check("CO-E11：两个轨迹及稳定判定", ([first_four(k)[0] for k in kappas], [abs(1-k) < 1 for k in kappas]),
          ([[4, 2, 1, Q(1, 2), Q(1, 4)], [4, -6, 9, Q(-27, 2), Q(81, 4)]], [True, False]))

    records = []
    for cap in (None, 1):
        states, actions = first_four(Q(1, 2), reference=3, initial=0, cap=cap)
        hit = next(i for i, state in enumerate(states) if abs(3 - state) <= Q(1, 4))
        records.append((states, hit, abs(3 - states[-1]), max(map(abs, actions))))
    check("CO-E12：轨迹、首次击中、第四步误差和控制峰值", records,
          [([0, Q(3, 2), Q(9, 4), Q(21, 8), Q(45, 16)], 4, Q(3, 16), Q(3, 2)),
           ([0, 1, 2, Q(5, 2), Q(11, 4)], 4, Q(1, 4), 1)])

    exact_p = exact_slide(1)[0]
    err = []
    for step in (0.05, 0.025):
        uncontrolled = slide(step, "open")
        full = slide(step, "full")
        output = slide(step, "observer")
        limited = slide(step, "full", cap=1)
        assert uncontrolled[-1][:2] == (1.0, 0.0)
        assert abs(output[-1][2]) < 1.0
        assert any(row[-1] for row in limited) and all(abs(row[4]) <= 1 for row in limited)
        err.append(abs(full[-1][0] - exact_p))
        print(f"项目：h={step}，开环/全状态/观测器末位置 "
              f"{uncontrolled[-1][0]:.8f}/{full[-1][0]:.8f}/{output[-1][0]:.8f}，"
              f"全状态位置误差 {err[-1]:.8f}，限幅步数 {sum(row[-1] for row in limited)}")
    check("项目：减半步长减小这个样例的终点误差", err[1] < err[0], True)


if __name__ == "__main__":
    main()
