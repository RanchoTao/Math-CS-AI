"""Run the policy-gradient example, all exercises and a tabular project."""

from collections import Counter
from fractions import Fraction as Q
from math import exp, isclose
from random import Random
from statistics import mean


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError(f'{label}: expected {expected!r}, got {actual!r}')
    print(f'{label}: {actual}')


def weighted(values, probabilities):
    return sum(value * weight for value, weight in zip(values, probabilities, strict=True))


def two_action_scores(p_b):
    return -p_b, 1-p_b


def returns(rewards, gamma):
    future = 0
    reverse = []
    for reward in reversed(rewards):
        future = reward + gamma * future
        reverse.append(future)
    return list(reversed(reverse))


def td(old, reward, following_value, alpha, gamma):
    target = reward + gamma * following_value
    difference = target - old
    return target, difference, old + alpha * difference


def epsilon_greedy(values, epsilon):
    best = max(values)
    ties = sum(value == best for value in values)
    return [epsilon/len(values) + ((1-epsilon)/ties if value == best else 0)
            for value in values]


def q_update(q, sample, action_set, alpha, gamma):
    state, action, reward, next_state = sample
    next_value = 0
    if next_state is not None:
        next_value = max(q.get((next_state, candidate), 0) for candidate in action_set[next_state])
    _, _, result = td(q.get((state, action), 0), reward, next_value, alpha, gamma)
    q[state, action] = result
    return result


def optimal_action(q, state, actions):
    return max(actions[state], key=lambda action: q.get((state, action), 0))


def room_experiment(seed, epsilon):
    transitions = {('start', 'A'): (1, None, False), ('start', 'B'): (0, 'room', False),
                   ('room', 'A'): (4, None, True), ('room', 'B'): (0, None, False)}
    actions = {'start': ('A', 'B'), 'room': ('A', 'B')}
    random = Random(seed)
    visits = Counter()
    q = {}
    for _ in range(300):
        state = 'start'
        while state is not None:
            if random.random() < epsilon:
                action = random.choice(actions[state])
            else:
                action = optimal_action(q, state, actions)
            visits[state, action] += 1
            reward, following_state, _ = transitions[state, action]
            q_update(q, (state, action, reward, following_state), actions, Q(1, 2), Q(9, 10))
            state = following_state
    state = 'start'
    gained = []
    succeeded = False
    while state is not None:
        action = optimal_action(q, state, actions)
        reward, state, done = transitions[state, action]
        gained.append(reward)
        succeeded |= done
    return returns(gained, Q(9, 10))[0], succeeded, len(visits)


def main():
    def sigmoid(value):
        return 1 / (1 + exp(-value))

    def objective(value):
        return 2 + 3 * sigmoid(value)

    step = 1e-5
    assert isclose((objective(step)-objective(-step))/(2*step), 0.75, abs_tol=1e-9)
    rewards = (2, 5)
    probabilities = (Q(1, 2), Q(1, 2))
    scores = two_action_scores(probabilities[1])
    gradients = [score * result for score, result in zip(scores, rewards)]
    with_baseline = [(result - Q(7, 2)) * score for score, result in zip(scores, rewards)]
    gradient_mean = weighted(gradients, probabilities)
    variances = [weighted([(g - gradient_mean)**2 for g in values], probabilities)
                 for values in (gradients, with_baseline)]
    check('Lesson | score mean, exact gradient, two samples with/without baseline and variances',
          (weighted(scores, probabilities), gradient_mean, gradients, with_baseline, variances),
          (0, Q(3, 4), [-1, Q(5, 2)], [Q(3, 4), Q(3, 4)], [Q(49, 16), 0]))

    check('RL-E01 | discounted returns', returns([-1, 4, 2], Q(1, 2)), [Q(3, 2), 5, 2])

    episodes = [[3, 1], [5]]
    check('RL-E02 | first/every visit estimates',
          (mean(episode[0] for episode in episodes), mean(value for episode in episodes for value in episode)),
          (4, 3))

    check('RL-E03 | nonterminal and terminal target, error and new estimate',
          (td(1, 2, 4, Q(1, 4), Q(3, 4)), td(1, 2, 0, Q(1, 4), Q(3, 4))),
          ((5, 4, 2), (2, 1, Q(5, 4))))

    check('RL-E04 | Sarsa and Q-learning next value targets and updates',
          (td(2, 0, 1, Q(1, 2), Q(1, 2)), td(2, 0, 5, Q(1, 2), Q(1, 2))),
          ((Q(1, 2), Q(-3, 2), Q(5, 4)), (Q(5, 2), Q(1, 2), Q(9, 4))))

    distribution = epsilon_greedy([1, 4, 4], Q(3, 10))
    check('RL-E05 | epsilon-greedy probabilities and sum', (distribution, sum(distribution)),
          ([Q(1, 10), Q(9, 20), Q(9, 20)], 1))

    actions = {'s': ('a',), 't': ('a', 'b')}
    samples = [('s', 'a', 2, 't'), ('t', 'b', 4, None), ('s', 'a', 2, 't')]
    table = {}
    check('RL-E06 | three ordered updates',
          [q_update(table, experience, actions, Q(1, 2), Q(1, 2)) for experience in samples],
          [1, 2, 2])
    check('RL-E06 | final table', table, {('s', 'a'): 2, ('t', 'b'): 2})

    p = Q(3, 4)
    scores = two_action_scores(p)
    probs = (1-p, p)
    result = weighted([score*reward for score, reward in zip(scores, (5, 1))], probs)
    check('RL-E07 | expected score and gradient',
          (scores, weighted(scores, probs), result, (1-5)*p*(1-p)),
          ((Q(-3, 4), Q(1, 4)), 0, Q(-3, 4), Q(-3, 4)))

    alpha = Q(1, 5)
    check('RL-E08 | theta after B and A samples', (alpha*gradients[1], alpha*gradients[0]),
          (Q(1, 2), Q(-1, 5)))

    x = (2, -1)
    w = (1, 0)
    value = sum(a*b for a, b in zip(x, w))
    d = tuple((value-3)*coordinate for coordinate in x)
    moved = tuple(coordinate - Q(1, 10)*derivative for coordinate, derivative in zip(w, d))
    updated = sum(a*b for a, b in zip(x, moved))
    check('RL-E09 | old prediction, gradient, parameters and new prediction',
          (value, d, moved, updated), (2, (-2, 1), (Q(6, 5), Q(-1, 10)), Q(5, 2)))

    first, second = (2, 8, 5), (6, 4, 8)
    differences = [b-a for a, b in zip(first, second)]
    check('RL-E10 | means, paired differences, paired mean',
          (mean(first), mean(second), differences, mean(differences)), (5, 6, [4, -4, 3], 1))

    traces = [((0, 0, 4), True), ((1, 1, 1, 1, 1), False)]
    check('RL-E11 | recorded reward and completion',
          [(returns(rewards, 1)[0], completed) for rewards, completed in traces], [(4, True), (5, False)])

    models = [{'L': 2, 'R': 0}, {'L': 2, 'R': 4}]
    check('RL-E12 | same logged rewards and different optimal actions',
          [({'L': model['L']}, max(model, key=model.__getitem__)) for model in models],
          [({'L': 2}, 'L'), ({'L': 2}, 'R')])

    for eps, expected_project in [(0.0, (Q(1), False, 1)), (0.25, (Q(18, 5), True, 4))]:
        samples = [room_experiment(seed, eps) for seed in (11, 23, 47)]
        check(f'Project | eps={eps}, (discounted return, completion, actions observed) over 3 seeds',
              samples, [expected_project]*3)
    print('PASS: policy-gradient lesson, 12 exercises and paired deterministic project example')


if __name__ == '__main__':
    main()
