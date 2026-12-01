"""Recompute the synthetic card-sorting example and IL-E01–IL-E12."""

import json
from collections import Counter, defaultdict
from fractions import Fraction
from math import log, prod
from pathlib import Path


EXPERT = {"S": "A", "N": "A", "Q": "B"}
INITIAL_DATA = [("S", "A"), ("N", "A"), ("N", "A")]


def action_counts(dataset):
    counts = defaultdict(Counter)
    for state, action in dataset:
        counts[state][action] += 1
    return dict(counts)


def fit(dataset):
    policy = {"S": "Z", "N": "Z", "Q": "Z"}
    for state, counts in action_counts(dataset).items():
        policy[state] = counts.most_common(1)[0][0]
    return policy


def advance(state, action):
    cost = int(state == "Q" or action == "Z")
    if state == "Q":
        next_state = "N" if action == "B" else "Q"
    else:
        next_state = "Q" if action == "Z" else "N"
    return next_state, cost


def rollout(policy, horizon, force=False, overrides=None):
    trace = []
    state = "S"
    overrides = {} if overrides is None else overrides
    for time in range(1, horizon + 1):
        action = overrides.get(time, policy[state])
        if force and time == 1:
            action = "Z"
        next_state, cost = advance(state, action)
        trace.append((state, action, cost))
        state = next_state
    return trace, state


def labels_for(trace):
    return [(state, EXPERT[state]) for state, _, _ in trace]


def outcome(trace, terminal):
    errors = sum(action != EXPERT[state] for state, action, _ in trace)
    cost = sum(cost for _, _, cost in trace)
    return errors, cost, int(terminal == "Q")


def evaluate(policy, horizon, disturbance):
    clean = outcome(*rollout(policy, horizon))
    forced = outcome(*rollout(policy, horizon, force=True))
    errors, cost, terminal_q = (
        (1 - disturbance) * baseline + disturbance * changed
        for baseline, changed in zip(clean, forced, strict=True)
    )
    return errors / horizon, cost, terminal_q


def test_on_expert_states(policy, horizon, disturbance):
    states, _ = rollout(EXPERT, horizon)
    errors = []
    for time, (state, action, _) in enumerate(states, 1):
        predicted = policy[state]
        error = int(predicted != action)
        if time == 1:
            error = (1 - disturbance) * error + disturbance * (action != "Z")
        errors.append(error)
    return sum(errors) / horizon


def bounds(error_probabilities):
    horizon = len(error_probabilities)
    weighted = sum(
        (horizon - i) * error for i, error in enumerate(error_probabilities)
    )
    return weighted, horizon * sum(error_probabilities)


def check_page_numbering():
    root = Path(__file__).resolve().parents[3]
    page = json.loads(
        (root / "content/pages/imitation-learning.json").read_text(encoding="utf-8")
    )
    assert len(page["exercises"]) == 12
    for number, exercise in enumerate(page["exercises"], 1):
        question, answer, check = exercise["description"].splitlines()
        assert question.startswith(f"IL-E{number:02d}｜题目：")
        assert answer.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_page_numbering()
    before = fit(INITIAL_DATA)
    forced_trace, _ = rollout(before, 5, force=True)
    queries = labels_for(forced_trace)
    after = fit(INITIAL_DATA + queries)
    q = Fraction(1, 5)
    assert test_on_expert_states(before, 5, q) == Fraction(1, 25)
    assert test_on_expert_states(after, 5, q) == Fraction(1, 25)
    assert bounds((q, 0, 0, 0, 0)) == (1, 1)
    assert evaluate(before, 5, q) == (Fraction(1, 5), 1, Fraction(1, 5))
    assert evaluate(after, 5, q) == (Fraction(1, 25), Fraction(2, 5), 0)
    print("lesson: expert-state error stays 1/25; mean cost 1 to 2/5; terminal Q 1/5 to 0")

    demos = {
        "u": [("S", "A"), ("N", "A")],
        "v": [("N", "A"), ("N", "Z")],
        "w": [("N", "A")],
    }
    counts = action_counts(pair for trace in demos.values() for pair in trace)
    assert counts == {"S": {"A": 1}, "N": {"A": 3, "Z": 1}}
    assert Fraction(counts["N"]["A"], sum(counts["N"].values())) == Fraction(3, 4)
    assert "Q" not in counts
    print("IL-E01: S:A=1; N:A=3/4 and Z=1/4; no Q labels")

    targets = ("A", "A", "Z")
    model_ps = {"A": Fraction(3, 4), "Z": Fraction(1, 4)}
    model_qs = {"A": Fraction(1, 2), "Z": Fraction(1, 2)}
    p = prod(model_ps[label] for label in targets)
    r = prod(model_qs[label] for label in targets)
    assert (p, r) == (Fraction(9, 64), Fraction(1, 8))
    assert -log(p) / len(targets) < -log(r) / len(targets)
    assert max(model_ps, key=model_ps.get) == max(model_qs, key=model_qs.get) == "A"
    print("IL-E02: likelihoods 9/64 and 1/8; p has smaller NLL")

    step_errors = (0, Fraction(1, 10), 0, Fraction(1, 5))
    assert sum(step_errors) / 4 == Fraction(3, 40)
    assert bounds(step_errors) == (Fraction(1, 2), Fraction(6, 5))
    print("IL-E03: mean error 3/40; weighted and coarse bounds 1/2 and 6/5")

    q_short = Fraction(1, 4)
    assert test_on_expert_states(before, 3, q_short) == Fraction(1, 12)
    assert test_on_expert_states(after, 3, q_short) == Fraction(1, 12)
    assert evaluate(before, 3, q_short) == (Fraction(1, 4), Fraction(3, 4), q_short)
    assert evaluate(after, 3, q_short) == (Fraction(1, 12), Fraction(1, 2), 0)
    print("IL-E04: mean cost 3/4 and 1/2; terminal Q 1/4 and 0")

    assert rollout(before, 5, force=True) == ([("S", "Z", 1)] + [("Q", "Z", 1)] * 4, "Q")
    assert rollout(after, 5, force=True) == (
        [("S", "Z", 1), ("Q", "B", 1)] + [("N", "A", 0)] * 3,
        "N",
    )
    print("IL-E05: forced traces SQQQQ and SQNNN, terminal Q and N")

    assert queries == [("S", "A")] + [("Q", "B")] * 4
    assert len(INITIAL_DATA + queries) == 8 and after == EXPERT
    print("IL-E06: appended one S:A and four Q:B, aggregate size 8")

    beta = Fraction(3, 5)
    visits_q = sum(
        takeover_probability * disturbance_probability
        for takeover, takeover_probability in ((True, beta), (False, 1 - beta))
        for disturbed, disturbance_probability in ((True, q), (False, 1 - q))
        if rollout(before, 2, force=(disturbed and not takeover))[0][1][0] == "Q"
    )
    assert visits_q == Fraction(2, 25) and visits_q / q == Fraction(2, 5)
    print("IL-E07: Q on step 2 with probability 2/25 in collection, 1/5 in test")

    weights = ((3, 1), (2, 3))
    old_rewards = [(2 * w1, w2) for w1, w2 in weights]
    new_rewards = [(w1, w2) for w1, w2 in weights]
    assert old_rewards == [(6, 1), (4, 3)] and new_rewards == [(3, 1), (2, 3)]
    assert [a > b for a, b in old_rewards] == [True, True]
    assert [a > b for a, b in new_rewards] == [True, False]
    print("IL-E08: both weight vectors select A before; A and B respectively afterward")

    coordinates = (-2, -2, 2, 2)
    mean = Fraction(sum(coordinates), len(coordinates))
    def mse(coordinate):
        squared_errors = sum((coordinate - target) ** 2 for target in coordinates)
        return Fraction(squared_errors, len(coordinates))

    assert mean == 0 and (mse(mean), mse(2)) == (4, 8)
    assert mean not in coordinates and 2 in coordinates
    print("IL-E09: mean coordinate 0 has MSE 4 and fails; coordinate 2 has MSE 8 and succeeds")

    logs = [
        (group, frame, label)
        for group, label in zip("uvw", "AZB", strict=True)
        for frame in range(4)
    ]
    seen = {group: label for group, frame, label in logs if frame < 2}
    train_groups = {group: label for group, _, label in logs if group != "w"}
    frame_test = [(group, label) for group, frame, label in logs if frame >= 2]
    group_test = [(group, label) for group, _, label in logs if group == "w"]
    assert len(frame_test) == 6 and len(group_test) == 4
    assert len(set(seen).intersection(group for group, _ in frame_test)) == 3
    assert not set(train_groups).intersection(group for group, _ in group_test)
    assert sum(seen.get(group, "A") == label for group, label in frame_test) == 6
    assert sum(train_groups.get(group, "A") == label for group, label in group_test) == 0
    print("IL-E10: frame split 6/6; whole-trajectory holdout 0/4")

    extra_expert = labels_for(rollout(EXPERT, 5)[0])
    assert len(extra_expert) == len(queries) == 5
    assert {state for state, _ in extra_expert} == {"S", "N"}
    assert {state for state, _ in queries} == {"S", "Q"}
    test_flags = [False] * 80 + [True] * 20
    results = []
    for extra in (extra_expert, queries):
        policy = fit(INITIAL_DATA + extra)
        outcomes = [outcome(*rollout(policy, 5, force)) for force in test_flags]
        _, costs, failures = map(sum, zip(*outcomes, strict=True))
        results.append((costs, failures))
    assert results == [(100, 20), (40, 0)]
    print("IL-E11: five new labels each; costs 100 and 40; terminal Q counts 20 and 0")

    late = outcome(*rollout(EXPERT, 5, overrides={5: "Z"}))
    early = outcome(*rollout(EXPERT, 5, overrides={1: "Z"}))
    assert late == (1, 1, 1) and early == (1, 2, 0)
    print("IL-E12: both error rates 1/5; costs 1 and 2; terminal Q and N")


if __name__ == "__main__":
    main()
