"""Check the MDP page with exact transition tables and enumerated short paths."""

from fractions import Fraction as F
from itertools import product
from random import Random


def edge(successor, probability, reward):
    return successor, F(probability), F(reward)


def certain(successor, reward):
    return [edge(successor, 1, reward)]


def check_model(model):
    for actions in model.values():
        for transitions in actions.values():
            assert sum(p for _, p, _ in transitions) == 1
            assert all(state in model and 0 <= p <= 1 for state, p, _ in transitions)


def action_value(transitions, discount, old_values):
    return sum(p * (reward + discount * old_values[state]) for state, p, reward in transitions)


def finite_tables(model, discount, horizon):
    check_model(model)
    values = [{state: F(0) for state in model}]
    policies = [{}]
    for _ in range(horizon):
        old = values[-1]
        new, decisions = {}, {}
        for state, actions in model.items():
            if not actions:
                new[state] = F(0)
                continue
            candidates = {a: action_value(row, discount, old) for a, row in actions.items()}
            decisions[state] = max(candidates, key=candidates.get)
            new[state] = candidates[decisions[state]]
        values.append(new)
        policies.append(decisions)
    return values, policies


def discounted_return(rewards, discount):
    return sum(discount**i * reward for i, reward in enumerate(rewards))


def enumerate_paths(model, policy, start, horizon):
    """Independent check by returning each complete path's mass and reward sequence."""
    if horizon == 0 or not model[start]:
        yield F(1), ()
        return
    for next_state, p, reward in model[start][policy[horizon][start]]:
        for next_p, tail_rewards in enumerate_paths(model, policy, next_state, horizon - 1):
            yield p * next_p, (reward, *tail_rewards)


def exact_policy_return(model, policy, start, horizon, discount):
    paths = list(enumerate_paths(model, policy, start, horizon))
    assert sum(p for p, _ in paths) == 1
    return sum(p * discounted_return(rewards, discount) for p, rewards in paths)


def brute_force_max(model, start, horizon, discount):
    states = [state for state, actions in model.items() if actions]
    slots = [(h, state) for h in range(1, horizon + 1) for state in states]
    results = []
    for chosen in product(*(model[state] for _, state in slots)):
        policy = [{} for _ in range(horizon + 1)]
        for (h, state), action in zip(slots, chosen, strict=True):
            policy[h][state] = action
        results.append(exact_policy_return(model, policy, start, horizon, discount))
    return max(results)


half = F(1, 2)
lesson = {
    'S': {'sell': certain('T', 2), 'prepare': [edge('B', F(3, 4), 0), edge('T', F(1, 4), 1)]},
    'B': {'finish': certain('T', 6), 'wait': certain('B', 1)},
    'T': {},
}
lesson_values, lesson_policy = finite_tables(lesson, half, 2)
assert lesson_values[1] == {'S': 2, 'B': 6, 'T': 0}
assert lesson_values[2] == {'S': F(5, 2), 'B': 6, 'T': 0}
assert [lesson_policy[h]['S'] for h in (1, 2)] == ['sell', 'prepare']
assert [brute_force_max(lesson, 'S', h, half) for h in (1, 2)] == [F(2), F(5, 2)]
lesson_paths = [(p, discounted_return(rewards, half)) for p, rewards in enumerate_paths(lesson, lesson_policy, 'S', 2)]
assert lesson_paths == [(F(3, 4), F(3)), (F(1, 4), F(1))]
print(f'Lesson: exhaustive policies agree with DP, values S 2 and 5/2, paths {lesson_paths}')


pending = 1 - F(1, 2) - F(1, 3)
line = [edge('B', half, 2), edge('S', F(1, 3), -1), edge('T', pending, 4)]
immediate = action_value(line, half, {'B': 0, 'S': 0, 'T': 0})
assert pending == F(1, 6) and immediate == F(4, 3)
assert sum(p for _, p, _ in line) == 1
print(f'MD-E01: missing probability {pending}, immediate expectation {immediate}')


stop_given_temperature = {'hot': F(3, 4), 'cold': F(1, 4)}
markov_gap = stop_given_temperature['hot'] - stop_given_temperature['cold']
assert markov_gap == half
print(f'MD-E02: stop probabilities from same recorded state differ by {markov_gap}')


rewards = (-2, 5, 8)
returns = [discounted_return(rewards, discount) for discount in (half, F(1))]
assert returns == [F(5, 2), F(11)]
print(f'MD-E03: discounted and undiscounted returns {returns}')


exchange = {
    'U': {'cash': certain('T', 4), 'send': [edge('W', F(2, 3), 0), edge('T', F(1, 3), 1)]},
    'W': {'collect': certain('T', 9)},
    'T': {},
}
threshold = (4 - F(1, 3)) / 6
assert threshold == F(11, 18)
exchange_values = []
for discount in (half, threshold, F(3, 4)):
    values, decisions = finite_tables(exchange, discount, 2)
    send = action_value(exchange['U']['send'], discount, values[1])
    exchange_values.append((send, values[2]['U']))
assert exchange_values == [(F(10, 3), 4), (F(4), 4), (F(29, 6), F(29, 6))]
print(f'MD-E04: equality discount {threshold}; (send, best) at three settings {exchange_values}')


outcomes = (F(1, 4), F(3, 4))
actions = [(4, 0), (0, 4)]
pre = [sum(p * r for p, r in zip(outcomes, action, strict=True)) for action in actions]
post = sum(p * max(r_set) for p, r_set in zip(outcomes, zip(*actions, strict=True), strict=True))
assert pre == [F(1), F(3)] and post == 4
print(f'MD-E05: best before observing {max(pre)}, after observing {post}')


random_policy_model = {
    'A': {'leave': certain('T', 2), 'go': certain('B', 1)},
    'B': {'advance': [edge('A', half, 0), edge('T', half, 4)]},
    'T': {},
}
random_policy = {'A': {'leave': half, 'go': half}, 'B': {'advance': F(1)}}
check_model(random_policy_model)
active_states = ('A', 'B')
transition, expected_reward = {}, {}
for state in active_states:
    weighted = [
        (successor, prob * p, reward)
        for action, prob in random_policy[state].items()
        for successor, p, reward in random_policy_model[state][action]
    ]
    expected_reward[state] = sum(weight * reward for _, weight, reward in weighted)
    for target in active_states:
        transition[state, target] = sum(weight for successor, weight, _ in weighted if successor == target)
a = 1 - half * transition['A', 'A']
b = -half * transition['A', 'B']
c = -half * transition['B', 'A']
d = 1 - half * transition['B', 'B']
det = a * d - b * c
rhs_a, rhs_b = (expected_reward[state] for state in active_states)
values = {'A': (rhs_a * d - b * rhs_b) / det, 'B': (a * rhs_b - rhs_a * c) / det, 'T': F(0)}
q_go = action_value(random_policy_model['A']['go'], half, values)
assert values == {'A': F(32, 15), 'B': F(38, 15), 'T': 0} and q_go == F(34, 15)
assert (q_go + 2) / 2 == values['A']
print(f'MD-E06: solved two-state system {values}; Q(A,go)={q_go}')


loop_model = {
    'S': {'move': certain('W', 1), 'quit': certain('T', 3)},
    'W': {'stay': certain('W', 2), 'quit': certain('T', 2)},
    'T': {},
}
loop_values, _ = finite_tables(loop_model, F(3, 4), 3)
loop_rows = [(row['S'], row['W']) for row in loop_values[1:]]
assert loop_rows == [(3, 2), (3, F(7, 2)), (F(29, 8), F(37, 8))]
for horizon, row in enumerate(loop_rows, 1):
    assert tuple(brute_force_max(loop_model, state, horizon, F(3, 4)) for state in ('S', 'W')) == row
print(f'MD-E07: synchronous rounds {loop_rows}, each checked by enumeration')


one_state = {'L': {'stay': certain('L', 1), 'quit': certain('T', F(3, 2))}, 'T': {}}
one_values, one_policy = finite_tables(one_state, half, 4)
assert [row['L'] for row in one_values[1:4]] == [F(3, 2), F(7, 4), F(15, 8)]
assert all(row['T'] == 0 for row in one_values)
assert [row['L'] for row in one_policy[1:4]] == ['quit', 'stay', 'stay']
print(f'MD-E08: L values {[row["L"] for row in one_values[1:4]]}, terminal always zero')


v, bv = one_values[3:5]
residual = max(abs(bv[s] - v[s]) for s in one_state)
error_bound = residual / (1 - half)
fixed = F(1) / (1 - half)
assert fixed == max(action_value(row, half, {'L': fixed, 'T': 0}) for row in one_state['L'].values())
assert (bv['L'], residual, error_bound, fixed - v['L']) == (F(31, 16), F(1, 16), F(1, 8), F(1, 8))
print(f'MD-E09: residual {residual}, error bound {error_bound}, exact value {fixed}')


one_reward = [1] * 5
finite_return = discounted_return(one_reward, F(1))
discount = F(3, 4)
infinite_return = F(1) / (1 - discount)
assert finite_return == 5 and infinite_return == 4
for h in (1, 5, 12):
    assert discounted_return([1] * h, discount) == infinite_return * (1 - discount**h)
    assert discounted_return([1] * h, F(1)) == h
print(f'MD-E10: finite undiscounted {finite_return}, infinite discounted {infinite_return}')


def probe_model(success):
    return {
        'S': {'safe': certain('T', 2), 'probe': [edge('W', success, -1), edge('T', 1 - success, -1)]},
        'W': {'finish': certain('T', 10)},
        'T': {},
    }


plan_probability, test_probability = F(4, 5), F(2, 5)
design = probe_model(plan_probability)
test = probe_model(test_probability)
design_values, design_policy = finite_tables(design, half, 2)
test_values, test_policy = finite_tables(test, half, 2)
transferred = exact_policy_return(test, design_policy, 'S', 2, half)
assert (design_policy[2]['S'], test_policy[2]['S']) == ('probe', 'safe')
assert (design_values[2]['S'], test_values[2]['S'], transferred) == (3, 2, 1)
assert test_values[2]['S'] - transferred == 1
seed = Random(38)
uniforms = [seed.random() for _ in range(1000)]
successes = [sum(u < float(p) for u in uniforms) for p in (plan_probability, test_probability)]
averages = [F(4 * s - (len(uniforms) - s), len(uniforms)) for s in successes]
print(f'MD-E11: probe 3/1, safe 2, regret 1; seeds give success counts {successes}, empirical probe means {averages}')


terminal_test = {'S': {'end': certain('T', 3)}, 'T': {}}
terminal_values, _ = finite_tables(terminal_test, discount, 2)
assert [row['S'] for row in terminal_values[1:]] == [3, 3]
assert all(row['T'] == 0 for row in terminal_values)
wrong = action_value(terminal_test['S']['end'], discount, {'S': 0, 'T': 3})
assert wrong == F(21, 4) and wrong - terminal_values[2]['S'] == F(9, 4)
print(f'MD-E12: correct value 3, forced terminal value creates {wrong}, bias {wrong-3}')


def stock_model(success):
    return {
        'I': {'wait': certain('I', 0), 'restock': [edge('H', success, -1), edge('I', 1 - success, -1)]},
        'H': {'deliver': certain('T', 5), 'keep': certain('H', 1)},
        'T': {},
    }


baseline_stock = stock_model(F(3, 4))
shifted_stock = stock_model(F(1, 4))
stock_values, stock_policy = finite_tables(baseline_stock, half, 3)
shift_values, shift_policy = finite_tables(shifted_stock, half, 3)
old_policy_score = exact_policy_return(shifted_stock, stock_policy, 'I', 3, half)
stock_rows = [(row['I'], row['H']) for row in stock_values[1:]]
assert stock_rows == [(0, 5), (F(7, 8), 5), (F(63, 64), 5)]
assert [row['I'] for row in stock_policy[1:]] == ['wait', 'restock', 'restock']
assert [row['I'] for row in shift_policy[1:]] == ['wait', 'wait', 'wait']
assert old_policy_score == F(-33, 64) and shift_values[3]['I'] == 0
assert brute_force_max(baseline_stock, 'I', 3, half) == stock_values[3]['I']
assert brute_force_max(shifted_stock, 'I', 3, half) == shift_values[3]['I']
print(f'Project: stock values {stock_rows}, transferred policy {old_policy_score}, shifted optimum 0')
