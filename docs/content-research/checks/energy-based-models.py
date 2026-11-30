"""Independently check finite-state energy models and sampling calculations."""
from fractions import Fraction as F
from itertools import product
from math import exp, isclose, log, sqrt


def record(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def from_weights(weights):
    total = sum(weights)
    return total, tuple(w / total for w in weights)


def stable(energies):
    smallest = min(energies)
    z, probabilities = from_weights([exp(smallest - energy) for energy in energies])
    return log(z) - smallest, probabilities


def mh(weights, proposal):
    count = len(weights)
    transition = [[F(0)] * count for _ in weights]
    accepts = {}
    for i, j in product(range(count), repeat=2):
        if i != j and proposal[i][j]:
            ratio = weights[j] * proposal[j][i] / (weights[i] * proposal[i][j])
            accepts[i, j] = min(F(1), ratio)
            transition[i][j] = proposal[i][j] * accepts[i, j]
    for i in range(count):
        transition[i][i] = 1 - sum(transition[i])
    return accepts, transition


def advance(state, transition):
    return tuple(sum(weight * p for weight, p in zip(state, column)) for column in zip(*transition))


def loss_at(theta, values):
    logz, _ = stable([-theta * x for x in range(max(values) + 1)])
    return logz - theta * sum(values) / len(values)


data = [0, 1, 1]
z, p = from_weights([F(1), F(3)])
observed = F(sum(data), len(data))
gradient = p[1] - observed
eta = F(3, 5)
record("example Z, probability, empirical mean, gradient and parameter shift", (z, p[1], observed, gradient, eta * gradient), (4, F(3, 4), F(2, 3), F(1, 12), F(1, 20)))
theta = log(3)
nll = loss_at(theta, data)
updated = theta - float(eta * gradient)
assert isclose(nll, log(4) - 2 * log(3) / 3)
print("example NLL and updated theta:", nll, updated)

weights = [F(1), F(1, 2), F(1, 4)]
z, p = from_weights(weights)
record("EB-E01 Z and probabilities", (z, p), (F(7, 4), (F(4, 7), F(2, 7), F(1, 7))))
shifted_z, shifted_p = from_weights([w / 5 for w in weights])
record("EB-E02 shifted Z and probabilities", (shifted_z, shifted_p), (F(7, 20), p))
logz, p = stable([1000, 1002])
assert exp(-1000) == exp(-1002) == 0
record("EB-E03 rounded probabilities", tuple(round(value, 6) for value in p), (0.880797, 0.119203))
assert isclose(logz, log(1 + exp(-2)) - 1000)
print("EB-E03 stable log Z:", logz)

_, p = from_weights([F(1), F(2)])
optimum_weight = F(1, 4) / F(3, 4)
record("EB-E04 gradient, Hessian, optimal exp(theta)", (p[1] - F(1, 4), p[1] * (1 - p[1]), optimum_weight), (F(5, 12), F(2, 9), F(1, 3)))
print("EB-E04 optimal theta:", log(optimum_weight))

weights2 = {(v, h): 2**(v + 2 * h + v * h) for v, h in product(range(2), repeat=2)}
h_given_v = F(weights2[1, 1], weights2[1, 0] + weights2[1, 1])
v_given_h = F(weights2[1, 0], weights2[0, 0] + weights2[1, 0])
record("EB-E05 joint weights, partition, conditionals", (list(weights2.values()), sum(weights2.values()), h_given_v, v_given_h), ([1, 4, 2, 16], 23, F(8, 9), F(2, 3)))

weights = [F(1), F(1, 3)]
_, p = from_weights(weights)
acceptance, transition = mh(weights, [[F(0), F(1)], [F(1), F(0)]])
record("EB-E06 acceptance, transition, stationary distribution and flows", (acceptance, transition, advance(p, transition), (p[0] * transition[0][1], p[1] * transition[1][0])), ({(0, 1): F(1, 3), (1, 0): 1}, [[F(2, 3), F(1, 3)], [1, 0]], (F(3, 4), F(1, 4)), (F(1, 4), F(1, 4))))
acceptance, transition = mh(weights, [[F(1, 2), F(1, 2)], [F(1, 4), F(3, 4)]])
record("EB-E07 acceptances, transitions, and flows", (tuple(acceptance.values()), (transition[0][1], transition[1][0]), (p[0] * transition[0][1], p[1] * transition[1][0])), ((F(1, 6), 1), (F(1, 12), F(1, 4)), (F(1, 16), F(1, 16))))

_, transition = mh(weights, [[F(1, 2), F(1, 2)]] * 2)
state_one = advance((F(1), F(0)), transition)
state_two = advance(state_one, transition)
record("EB-E08 off-diagonal transitions, exact gradient, CD-1 and CD-2", ((transition[0][1], transition[1][0]), p[1], state_one[1], state_two[1]), ((F(1, 6), F(1, 2)), F(1, 4), F(1, 6), F(2, 9)))

x, h, xi = 6, F(1, 8), -1
score = -F(x - 2, 4)
mu = x + h * score
variance = 2 * h
sample = float(mu) + sqrt(variance) * xi
record("EB-E09 score, sample, mean, variance", (score, sample, mu, variance), (-1, F(43, 8), F(47, 8), F(1, 4)))

_, model = from_weights([F(1), F(3)])
new_data = sum(2 - x for x in data) / F(len(data))
new_model = sum(p_value * (2 - x) for x, p_value in enumerate(model))
record("EB-E10 shifted energy gradient terms and difference", (new_data, new_model, new_data - new_model), (F(4, 3), F(5, 4), F(1, 12)))

for rate, expected in [(F(1, 100), F("0.03881592")), (F(1, 4), F("0.46875"))]:
    chain = [[1 - rate, rate], [rate, 1 - rate]]
    state = (F(1), F(0))
    for _ in range(4):
        state = advance(state, chain)
    record(f"EB-E11 probability of state 1 at step 4, rate={rate}", state[1], expected)
    assert advance((F(1, 2), F(1, 2)), chain) == (F(1, 2), F(1, 2))

z, probabilities = from_weights([F(1), F(2), F(4)])
values = [0, 0, 2]
model = sum(i * weight for i, weight in enumerate(probabilities))
observed = F(sum(values), len(values))
exact = model - observed
record("EB-E12 Z, empirical mean, model mean, analytic gradient", (z, observed, model, exact), (7, F(2, 3), F(10, 7), F(16, 21)))
theta, h = log(2), 1e-5
difference = (loss_at(theta + h, values) - loss_at(theta - h, values)) / (2 * h)
assert abs(difference - float(exact)) < 1e-7
print("EB-E12 finite difference and absolute error:", difference, abs(difference - float(exact)))
