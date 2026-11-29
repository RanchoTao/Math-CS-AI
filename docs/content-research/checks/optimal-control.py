"""Verify the synthetic optimal-control example and OC-E01–OC-E12."""

import json
from fractions import Fraction as F
from itertools import product
from math import inf
from pathlib import Path


def riccati(a, b, q, r, terminal_weight, horizon):
    a, b, q, r, terminal_weight = map(F, (a, b, q, r, terminal_weight))
    values = [F(0)] * horizon + [terminal_weight]
    gains = [F(0)] * horizon
    for stage in range(horizon - 1, -1, -1):
        future = values[stage + 1]
        hessian_half = r + b * b * future
        cross = a * b * future
        gains[stage] = cross / hessian_half
        values[stage] = q + a * a * future - cross * gains[stage]
    return values, gains


def feedback_rollout(a, b, initial, gains):
    states = [initial]
    actions = []
    for gain in gains:
        state = states[-1]
        action = -gain * state
        actions.append(action)
        states.append(a * state + b * action)
    return states, actions


def rollout_cost(states, actions, q, r, terminal_weight):
    stage = sum(q * x * x + r * u * u for x, u in zip(states[:-1], actions, strict=True))
    return stage + terminal_weight * states[-1]**2


def check_numbering():
    root = Path(__file__).resolve().parents[3]
    page = json.loads((root / "content/pages/optimal-control.json").read_text(encoding="utf-8"))
    assert len(page["exercises"]) == 12
    for number, exercise in enumerate(page["exercises"], 1):
        question, answer, check = exercise["description"].splitlines()
        assert question.startswith(f"OC-E{number:02d}｜题目：")
        assert answer.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_numbering()
    a, b, q, r, qf = F(1, 2), F(1), F(1), F(1), F(2)
    p, k = riccati(a, b, q, r, qf, 2)
    assert p == [F(59, 52), F(7, 6), 2]
    assert k == [F(7, 26), F(1, 3)]
    assert [r + b * b * future for future in p[1:]] == [F(13, 6), 3]
    states, actions = feedback_rollout(a, b, 4, k)
    assert states == [4, F(12, 13), F(2, 13)]
    assert actions == [F(-14, 13), F(-4, 13)]
    optimum = rollout_cost(states, actions, q, r, qf)
    baseline = rollout_cost([4, 2, 1], [0, 0], q, r, qf)
    assert optimum == 16 * p[0] == F(236, 13)
    assert baseline == 22 and baseline - optimum == F(50, 13)
    print("lesson: p0=59/52, gains 7/26 and 1/3; cost 236/13 vs 22")

    allowed = (0, 1, 2)
    end_values = {stock: 0 if stock == 2 else inf for stock in range(4)}
    next_values = [
        min(u * u + end_values.get(stock + u - 1, inf) for u in allowed)
        for stock in allowed
    ]
    assert next_values == [inf, 4, 1]
    pair_costs = {}
    for first, second in product(allowed, repeat=2):
        middle = 1 + first - 1
        end = middle + second - 1
        if middle in range(4) and end == 2:
            pair_costs[first, second] = first * first + second * second
    assert pair_costs == {(1, 2): 5, (2, 1): 5}
    assert max(0 + second - 1 for second in allowed) == 1
    print("OC-E01: Bellman last-stage values inf/4/1; two cost-5 sequences")

    p1, k1 = riccati(a, b, q, r, qf, 1)
    states1, actions1 = feedback_rollout(a, b, 4, k1)
    assert p1 == [F(7, 6), 2] and k1 == [F(1, 3)]
    assert states1 == [4, F(2, 3)] and actions1 == [F(-4, 3)]
    assert rollout_cost(states1, actions1, q, r, qf) == F(56, 3)
    assert abs(actions1[0]) > abs(actions[0])
    print("OC-E02: one-stage input -4/3, terminal 2/3, cost 56/3")

    h00, h01, h11 = 5, 2, 6
    determinant = h00 * h11 - h01 * h01
    rhs0, rhs1 = -6, -4
    stationary = [
        F(rhs0 * h11 - h01 * rhs1, determinant),
        F(h00 * rhs1 - rhs0 * h01, determinant),
    ]
    assert h00 > 0 and determinant == 26 and stationary == actions
    u0, u1 = stationary
    assert 5 * u0 + 2 * u1 + 6 == 2 * u0 + 6 * u1 + 4 == 0
    assert F(16) + u0**2 + (2 + u0)**2 + u1**2 + 2 * (1 + u0 / 2 + u1)**2 == optimum
    print("OC-E03: reduced Hessian determinant 26; stationary inputs -14/13 and -4/13")

    shifted = states[1] + F(1, 2)
    planned, corrected = actions[1], -shifted / 3
    endpoints = [a * shifted + action for action in (planned, corrected)]
    assert shifted == F(37, 26) and corrected == F(-37, 78)
    assert endpoints == [F(21, 52), F(37, 156)]
    costs = [rollout_cost([shifted, x], [u], q, r, qf)
             for x, u in zip(endpoints, (planned, corrected), strict=True)]
    assert costs[0] - costs[1] == 3 * (planned - corrected)**2 == F(1, 12)
    print("OC-E04: open-loop and feedback endpoints 21/52 and 37/156; cost gap 1/12")

    p3, k3 = riccati(a, b, q, r, qf, 3)
    states3, actions3 = feedback_rollout(a, b, 4, k3)
    assert p3 == [F(503, 444), F(59, 52), F(7, 6), 2]
    assert k3 == [F(59, 222), F(7, 26), F(1, 3)]
    assert states3 == [4, F(104, 111), F(8, 37), F(4, 111)]
    assert actions3 == [F(-118, 111), F(-28, 111), F(-8, 111)]
    assert rollout_cost(states3, actions3, q, r, qf) == 16 * p3[0] == F(2012, 111)
    print("OC-E05: three-stage terminal 4/111 and cost 2012/111")

    _, unbounded_gains = riccati(1, 1, 0, 1, 4, 2)
    _, free_actions = feedback_rollout(1, 1, 2, unbounded_gains)
    assert free_actions == [F(-8, 9)] * 2
    last = max(free_actions[1], F(-1, 4))
    true_first = -F(4, 5) * (2 + last)
    assert (last, true_first) == (F(-1, 4), F(-7, 5))
    assert 2 + free_actions[0] + last == F(31, 36)
    assert 2 + true_first + last == F(7, 20)
    clipped = free_actions[0]**2 + last**2 + 4 * (2 + free_actions[0] + last)**2
    constrained = true_first**2 + last**2 + 4 * (2 + true_first + last)**2
    assert constrained == F(201, 80) and clipped - constrained == F(529, 405)
    for tick in range(-4, 5):
        test_u1 = F(tick, 16)
        reduced = test_u1**2 + F(4, 5) * (2 + test_u1)**2
        assert reduced >= constrained
    print("OC-E06: constrained input (-7/5,-1/4), cost 201/80; clipping excess 529/405")

    def continuous_p(t):
        return 2 / (3 - 2 * t)

    for t in map(F, (0, F(1, 3), F(2, 3), 1)):
        p_at_t = continuous_p(t)
        derivative = 4 / (3 - 2 * t)**2
        state = 3 - 2 * t
        control = -p_at_t * state
        assert derivative == p_at_t**2 and control == -2
        assert control**2 + derivative * state**2 + 2 * p_at_t * state * control == 0
    assert continuous_p(F(1)) == 2 and continuous_p(F(0)) == F(2, 3)
    assert 3 - 2 == 1 and continuous_p(F(0)) * 9 == (-2)**2 + 2 * 1**2 == 6
    print("OC-E07: P(0)=2/3, control -2, terminal 1, verified cost 6")

    constant_control = F(3 * 2, 1 + 3)
    terminal = constant_control
    costate = 6 * (terminal - 2)
    assert constant_control == terminal == F(3, 2)
    assert costate == -3 and 2 * constant_control + costate == 0
    continuous_cost = constant_control**2 + 3 * (terminal - 2)**2
    assert continuous_cost == 3
    for mean in (F(0), F(1, 2), F(3, 2), F(5, 2)):
        assert mean**2 + 3 * (mean - 2)**2 == 4 * (mean - F(3, 2))**2 + 3
    print("OC-E08: p=-3, constant input and endpoint 3/2, cost 3")

    _, soft_gain = riccati(1, 1, 0, 2, 4, 1)
    soft_states, soft_actions = feedback_rollout(1, 1, 3, soft_gain)
    assert soft_actions == [-2] and soft_states == [3, 1]
    assert rollout_cost(soft_states, soft_actions, 0, 2, 4) == 12
    hard_input = -3
    assert 3 + hard_input == 0 and 2 * hard_input**2 == 18
    print("OC-E09: soft solution (-2,1,12); hard solution (-3,0,18)")

    measures = []
    for weight in (1, 4):
        _, gains = riccati(1, 1, 1, weight, 2, 1)
        s, u = feedback_rollout(1, 1, 3, gains)
        measures.append((u[0], s[-1], u[0]**2, s[-1]**2,
                         rollout_cost(s, u, 1, weight, 2), rollout_cost(s, u, 1, 1, 2)))
    assert measures == [(-2, 1, 4, 1, 15, 15), (-1, 2, 1, 4, 21, 18)]
    print("OC-E10: energy 4 vs 1; terminal error squared 1 vs 4; common objective 15 vs 18")

    p_scaled, k_scaled = riccati(a, b, 3 * q, 3 * r, 3 * qf, 2)
    assert p_scaled == [3 * value for value in p] and p_scaled[0] == F(177, 52)
    assert k_scaled == k and feedback_rollout(a, b, 4, k_scaled) == (states, actions)
    assert rollout_cost(states, actions, 3 * q, 3 * r, 3 * qf) == F(708, 13)
    print("OC-E11: gains unchanged, p0=177/52, cost 708/13")

    diagonal = (1, 2)
    direction = (1, 1)
    g = tuple(x * y for x, y in zip(diagonal, direction, strict=True))
    h = 1 + sum(x * y for x, y in zip(direction, g, strict=True))
    gain = tuple(F(z, h) for z in g)
    matrix = tuple(
        tuple((diagonal[i] if i == j else 0) - F(g[i] * g[j], h) for j in range(2))
        for i in range(2)
    )
    assert h == 4 and gain == (F(1, 4), F(1, 2))
    assert matrix == ((F(3, 4), F(-1, 2)), (F(-1, 2), 1))
    start = (2, 1)
    input_ = -sum(x * y for x, y in zip(gain, start, strict=True))
    endpoint = tuple(x + input_ * z for x, z in zip(start, direction, strict=True))
    direct = input_**2 + sum(w * x**2 for w, x in zip(diagonal, endpoint, strict=True))
    quadratic = sum(start[i] * matrix[i][j] * start[j] for i, j in product(range(2), repeat=2))
    assert input_ == -1 and endpoint == (1, 0) and direct == quadratic == 2
    print("OC-E12: H=4, gain (1/4,1/2), input -1, endpoint (1,0), cost 2")


if __name__ == "__main__":
    main()
