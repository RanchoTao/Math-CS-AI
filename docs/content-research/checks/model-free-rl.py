"""Recompute the synthetic sorting environment and MF-E01–MF-E12."""

import json
from collections import Counter, deque
from fractions import Fraction
from itertools import product
from math import exp, isclose
from pathlib import Path
from typing import NamedTuple


F = Fraction
GAMMA = F(3, 4)
ALPHA = F(1, 2)
LEGAL = {"W": ("send",), "J": ("blue", "red"), "T": ()}
INITIAL_V = {"W": 1, "J": 2}
INITIAL_Q = {("W", "send"): 1, ("J", "blue"): 4, ("J", "red"): -1}


class Transition(NamedTuple):
    state: str
    action: str
    reward: int
    next_state: str
    terminated: bool


SEND = Transition("W", "send", 2, "J", False)
END = {
    "blue": Transition("J", "blue", 6, "T", True),
    "red": Transition("J", "red", -2, "T", True),
}


def mean(values):
    values = tuple(values)
    return F(sum(values), len(values))


def discounted_returns(rewards, gamma=GAMMA):
    result = []
    future = F(0)
    for reward in reversed(rewards):
        future = reward + gamma * future
        result.append(future)
    return result[::-1]


def mc_visits(episodes, state, *, first_only, gamma):
    samples = []
    for states, rewards in episodes:
        returns = discounted_returns(rewards, gamma)
        for visited, observed in zip(states, returns, strict=True):
            if visited == state:
                samples.append(observed)
                if first_only:
                    break
    return samples


def toward(old, target, alpha=ALPHA):
    return old + alpha * (target - old)


def td_target(step, table, gamma=GAMMA):
    return step.reward if step.terminated else step.reward + gamma * table[step.next_state]


def control_target(step, table, *, next_action=None, greedy=False, gamma=GAMMA):
    if step.terminated:
        return step.reward
    if greedy:
        future = max(table[step.next_state, action] for action in LEGAL[step.next_state])
    else:
        future = table[step.next_state, next_action]
    return step.reward + gamma * future


def update_control(step, table, *, next_action=None, greedy=False, alpha=ALPHA):
    key = step.state, step.action
    target = control_target(step, table, next_action=next_action, greedy=greedy)
    table[key] = toward(table[key], target, alpha)
    return table[key]


def prediction_trace(actions):
    values = INITIAL_V.copy()
    for action in actions:
        for step in (SEND, END[action]):
            values[step.state] = toward(values[step.state], td_target(step, values))
    return values["W"], values["J"]


def control_trace(actions, *, greedy):
    table = INITIAL_Q.copy()
    start_values = []
    for action in actions:
        start_values.append(update_control(SEND, table, next_action=action, greedy=greedy, alpha=1))
        update_control(END[action], table, greedy=greedy, alpha=1)
    return start_values


def check_numbering():
    root = Path(__file__).resolve().parents[3]
    page = json.loads((root / "content/pages/model-free-rl.json").read_text(encoding="utf-8"))
    assert len(page["exercises"]) == 12
    for number, exercise in enumerate(page["exercises"], 1):
        question, answer, check = exercise["description"].splitlines()
        assert question.startswith(f"MF-E{number:02d}｜题目：")
        assert answer.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_numbering()
    red_step = END["red"]
    targets = (
        discounted_returns((SEND.reward, red_step.reward))[0],
        td_target(SEND, INITIAL_V),
        control_target(SEND, INITIAL_Q, next_action="red"),
        control_target(SEND, INITIAL_Q, greedy=True),
    )
    assert targets == (F(1, 2), F(7, 2), F(5, 4), 5)
    assert tuple(toward(1, target) for target in targets) == (F(3, 4), F(9, 4), F(9, 8), 3)
    assert all(
        target == -2 for target in (
            discounted_returns((red_step.reward,))[0],
            td_target(red_step, INITIAL_V),
            control_target(red_step, INITIAL_Q),
            control_target(red_step, INITIAL_Q, greedy=True),
        )
    )
    print("lesson: MC/TD/SARSA/Q targets (1/2, 7/2, 5/4, 5); updates (3/4, 9/4, 9/8, 3)")

    episodes = [(("X", "Y", "X"), (2, 4, -2)), (("X",), (3,))]
    assert discounted_returns(episodes[0][1], F(1, 2)) == [F(7, 2), 3, -2]
    first = mc_visits(episodes, "X", first_only=True, gamma=F(1, 2))
    every = mc_visits(episodes, "X", first_only=False, gamma=F(1, 2))
    assert (mean(first), mean(every)) == (F(13, 4), F(3, 2))
    print("MF-E01: first-visit 13/4; every-visit 3/2")

    assert prediction_trace(("red", "blue")) == (F(17, 8), 3)
    assert prediction_trace(("blue", "red")) == (F(29, 8), 1)
    print("MF-E02: red then blue gives (17/8,3); blue then red gives (29/8,1)")

    bad_terminal_q = {**INITIAL_Q, ("T", "fake"): 12}
    assert update_control(red_step, bad_terminal_q, greedy=True) == F(-3, 2)
    erroneous_target = red_step.reward + GAMMA * bad_terminal_q["T", "fake"]
    assert erroneous_target == 7 and toward(-1, erroneous_target) == 3
    assert td_target(SEND, INITIAL_V) == F(7, 2)
    print("MF-E03: correct terminal update -3/2; incorrect 3; continuing TD target 7/2")

    epsilon = F(1, 2)
    p_red = epsilon / len(LEGAL["J"])
    p_blue = 1 - p_red
    assert (p_blue, p_red) == (F(3, 4), F(1, 4))
    next_value = p_blue * INITIAL_Q["J", "blue"] + p_red * INITIAL_Q["J", "red"]
    assert next_value == F(11, 4)
    expected_target = (
        p_blue * control_target(SEND, INITIAL_Q, next_action="blue")
        + p_red * control_target(SEND, INITIAL_Q, next_action="red")
    )
    assert expected_target == F(65, 16) and toward(1, expected_target) == F(81, 32)
    assert control_target(SEND, INITIAL_Q, greedy=True) - expected_target == F(15, 16)
    print("MF-E04: expected SARSA target 65/16, update 81/32; target gap 15/16")

    assert update_control(SEND, INITIAL_Q.copy(), next_action="red") == F(9, 8)
    assert update_control(SEND, INITIAL_Q.copy(), next_action="blue") == 3
    assert update_control(SEND, INITIAL_Q.copy(), greedy=True) == 3
    for greedy in (False, True):
        assert update_control(red_step, INITIAL_Q.copy(), greedy=greedy) == F(-3, 2)
    print("MF-E05: SARSA red/blue 9/8 and 3; Q-learning 3; terminal both -3/2")

    bandit_q = {"A": 1, "B": 0}
    rewards = {"A": 1, "B": 8}
    counts = Counter()
    for _ in range(4):
        action = max(bandit_q, key=bandit_q.get)
        counts[action] += 1
        bandit_q[action] = toward(bandit_q[action], rewards[action])
    assert (counts["A"], counts["B"]) == (4, 0) and bandit_q == {"A": 1, "B": 0}
    probability_b = F(1, 5) / len(bandit_q)
    assert probability_b == F(1, 10) and (1 - probability_b)**4 == F(6561, 10000)
    print("MF-E06: four A visits, zero B; no-B probability 6561/10000 under exploration")

    samples = list(product((-1, 3), (-2, 2)))
    assert tuple(map(mean, zip(*samples, strict=True))) == (1, 0)
    assert [max(values) for values in samples] == [-1, 2, 3, 3]
    assert mean(map(max, samples)) == F(7, 4)
    selections = [max(range(2), key=values.__getitem__) for values in samples]
    assert selections == [0, 1, 0, 0]
    assert mean(scores[index] for index, scores in product(selections, samples)) == F(3, 4)
    print("MF-E07: action means 1 and 0; max estimate 7/4; independent score 3/4")

    delta = 1 + F(1, 2) * 1 - F(1, 2)
    value_update = F(1, 2) + F(1, 4) * delta
    old_prob = F(1, 2)
    logit = F(1, 5) * delta * (1 - old_prob)
    probability = 1 / (1 + exp(-logit))
    assert (delta, value_update, logit) == (1, F(3, 4), F(1, 10))
    assert isclose(probability, 0.52497918747894, abs_tol=1e-14, rel_tol=0)
    print(f"MF-E08: delta 1, new value 3/4, logit 1/10, probability {probability:.8f}")

    buffer = deque(maxlen=2)
    buffer.extend((SEND, red_step, END["blue"]))
    assert tuple(buffer) == (red_step, END["blue"])
    assert mean(control_target(step, INITIAL_Q, greedy=True) for step in buffer) == 2
    assert all(step.state != "W" for step in buffer)
    print("MF-E09: replay keeps two terminal choices; uniform expected target 2; no W")

    before_eval = INITIAL_Q.copy()
    evaluation_actions = ["blue"] * 6 + ["red"] * 2
    greedy_action = max(LEGAL["J"], key=lambda a: INITIAL_Q["J", a])
    greedy_actions = [greedy_action] * len(evaluation_actions)
    returns = {
        name: discounted_returns((SEND.reward, step.reward))[0]
        for name, step in END.items()
    }
    assert returns == {"blue": F(13, 2), "red": F(1, 2)}
    greedy_mean = mean(returns[action] for action in greedy_actions)
    exploration_mean = mean(returns[action] for action in evaluation_actions)
    assert (greedy_mean, exploration_mean, greedy_mean - exploration_mean) == (F(13, 2), 5, F(3, 2))
    assert INITIAL_Q == before_eval
    print("MF-E10: frozen greedy mean 13/2, exploratory mean 5, gap 3/2; table unchanged")

    sequence = ("red", "blue", "red", "blue")
    assert control_trace(sequence, greedy=False) == [F(5, 4), 5, F(1, 2), F(13, 2)]
    assert control_trace(sequence, greedy=True) == [5, 5, F(13, 2), F(13, 2)]
    print("MF-E11: Q(W,send) traces (5/4,5,1/2,13/2) and (5,5,13/2,13/2)")

    worlds = ({"A": 2, "B": -5}, {"A": 2, "B": 7})
    logs = [[("A", world["A"])] * 8 for world in worlds]
    assert logs[0] == logs[1] and len(logs[0]) == 8
    best = [max(world.items(), key=lambda item: item[1]) for world in worlds]
    assert best == [("A", 2), ("B", 7)]
    print("MF-E12: identical A-only logs, true best actions A and B with returns 2 and 7")


if __name__ == "__main__":
    main()
