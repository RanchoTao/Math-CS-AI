from bisect import bisect_right
from fractions import Fraction as F
from itertools import accumulate
from math import isclose, sqrt
from statistics import mean, variance


def moment(probabilities, values, order=1):
    return sum(p * x**order for p, x in zip(probabilities, values))


def mh(weights, proposal):
    rows = []
    for i, row in enumerate(proposal):
        new_row = [
            min(q, weights[j] * proposal[j][i] / weights[i]) if i != j and q else F(0)
            for j, q in enumerate(row)
        ]
        new_row[i] = 1 - sum(new_row)
        rows.append(tuple(new_row))
    return tuple(rows)


def advance(distribution, matrix):
    return tuple(sum(x * y for x, y in zip(distribution, col)) for col in zip(*matrix))


def trace_b(matrix, n):
    state = (F(1), F(0))
    trace = []
    for _ in range(n):
        state = advance(state, matrix)
        trace.append(state[1])
    return tuple(trace)


w = tuple(map(F, (1, 2, 3)))
q = ((0, F(3, 4), F(1, 4)), (F(1, 2), 0, F(1, 2)), (F(1, 4), F(3, 4), 0))
p = mh(w, q)
pi = tuple(x / sum(w) for x in w)
expected = ((0, F(3, 4), F(1, 4)), (F(3, 8), F(1, 8), F(1, 2)), (F(1, 12), F(1, 3), F(7, 12)))
fluxes = tuple(pi[i] * p[i][j] for i, j in ((0, 1), (0, 2), (1, 2)))
assert p == expected and all(sum(row) == 1 for row in p)
assert all(pi[i] * p[i][j] == pi[j] * p[j][i] for i in range(3) for j in range(3))
assert advance(pi, p) == pi and fluxes == (F(1, 8), F(1, 24), F(1, 6))
assert moment(pi, (0, 1, 2)) == F(4, 3)
assert tuple(p[i][j] / q[i][j] for i, j in ((0, 1), (1, 0), (0, 2), (2, 0), (1, 2), (2, 1))) == (
    1, F(3, 4), 1, F(1, 3), 1, F(4, 9)
)
assert all(p[i][j] > 0 for i in range(3) for j in range(3) if i != j)
assert p[1][1] > 0
print('主例', p, pi, fluxes, 'E[f]', moment(pi, (0, 1, 2)))

coin = (F(4, 5), F(1, 5))
coin_mean = moment(coin, (0, 1))
mean_var = (moment(coin, (0, 1), 2) - coin_mean**2) / 100
assert coin_mean == F(1, 5) and mean_var == F(1, 625)
assert F(1, 25)**2 == mean_var and F(1, 50)**2 == mean_var / 4
print('MC-E01', coin_mean, mean_var, F(1, 25), 'n=400')

uniform_moment = lambda k: F(1, k + 1)
uniform_mean = uniform_moment(2)
uniform_var = uniform_moment(4) - uniform_mean**2
realization = mean(x*x for x in (F(1, 4), F(1, 2), F(3, 4)))
assert (uniform_mean, uniform_var, realization, abs(realization-uniform_mean)) == (F(1, 3), F(4, 45), F(7, 24), F(1, 24))
print('MC-E02', uniform_mean, uniform_var, realization, abs(realization-uniform_mean))

target = (F(1, 4), F(3, 4))
proposal = (F(1, 2), F(1, 2))
weights = tuple(t / r for t, r in zip(target, proposal))
values = (0, 2)
weighted = tuple(wi * x for wi, x in zip(weights, values))
is_mean = moment(proposal, weighted)
is_var = moment(proposal, weighted, 2) - is_mean**2
direct_var = moment(target, values, 2) - moment(target, values)**2
assert weights == (F(1, 2), F(3, 2)) and weighted == (0, 3)
assert is_mean == moment(target, values) == F(3, 2)
assert (is_var, direct_var, is_var/direct_var) == (F(9, 4), F(3, 4), 3)
print('MC-E03', weights, is_mean, is_var, direct_var)

poor_q, fixed_q = (1, 0), (F(9, 10), F(1, 10))
fair_target, indicator = (F(1, 2), F(1, 2)), (0, 1)
target_mean = moment(fair_target, indicator)
uncovered = sum(t*x for t, x, r in zip(fair_target, indicator, poor_q) if r == 0)
fixed_values = tuple(t*x/r for t, x, r in zip(fair_target, indicator, fixed_q))
fixed_mean = moment(fixed_q, fixed_values)
fixed_var = moment(fixed_q, fixed_values, 2) - fixed_mean**2
assert uncovered == target_mean == fixed_mean == F(1, 2)
assert fixed_values == (0, 5) and fixed_var == F(9, 4)
print('MC-E04', target_mean-uncovered, fixed_values, fixed_mean, fixed_var)

rej_target = (F(1, 5), F(4, 5))
ratios = tuple(t/r for t, r in zip(rej_target, proposal))
envelope = max(ratios)
conditional = tuple(a/envelope for a in ratios)
mass = tuple(r*a for r, a in zip(proposal, conditional))
rate = sum(mass)
assert envelope == F(8, 5) and conditional == (F(1, 4), 1)
assert mass == (F(1, 8), F(1, 2)) and rate == F(5, 8)
assert tuple(m/rate for m in mass) == rej_target
print('MC-E05', envelope, conditional, mass, rate, rej_target)

c_to_b = p[2][1] / q[2][1]
result = tuple('B' if u < c_to_b else 'C' for u in (F(2, 5), F(1, 2)))
assert c_to_b == F(4, 9) and result == ('B', 'C')
assert mh((F(1), F(2)), ((0, 1), (0, 1))) == ((1, 0), (0, 1))
print('MC-E06', c_to_b, result, '主例矩阵与零反向提议均通过')

flip = ((0, 1), (1, 0))
two_step_p = mh((F(1), F(4)), flip)
stationary = (F(1, 5), F(4, 5))
assert two_step_p == ((0, 1), (F(1, 4), F(3, 4)))
assert advance(stationary, two_step_p) == stationary
assert trace_b(two_step_p, 2) == (1, F(3, 4))
print('MC-E07', two_step_p, stationary, trace_b(two_step_p, 2)[-1])

identity = ((1, 0), (0, 1))
assert advance(fair_target, identity) == advance(fair_target, flip) == fair_target
assert trace_b(identity, 3) == (0, 0, 0) and trace_b(flip, 3) == (1, 0, 1)
print('MC-E08', trace_b(identity, 3), trace_b(flip, 3))

states = ((0, 0), (0, 1), (1, 0), (1, 1))
joint = dict(zip(states, (F(1, 8), F(3, 8), F(2, 8), F(2, 8))))
keep_y = tuple(
    tuple(joint[a, b]/sum(joint[k, y] for k in (0, 1)) if b == y else F(0) for a, b in states)
    for x, y in states
)
keep_x = tuple(
    tuple(joint[a, b]/sum(joint[x, k] for k in (0, 1)) if a == x else F(0) for a, b in states)
    for x, y in states
)
joint_vector = tuple(joint.values())
result = advance(advance((1, 0, 0, 0), keep_y), keep_x)
assert keep_y[0][2] == F(2, 3) and keep_x[0][1] == F(3, 4) and keep_x[2][3] == F(1, 2)
assert result[3] == F(1, 3) and result[1] + result[3] == F(7, 12)
assert advance(joint_vector, keep_y) == advance(joint_vector, keep_x) == joint_vector
print('MC-E09', result[3], result[1] + result[3], '两坐标更新均保持联合分布')

sticky = ((F(4, 5), F(1, 5)), (F(1, 5), F(4, 5)))
signs = (-1, 1)
rho = moment(sticky[1], signs)
tau = 1 + 2*rho/(1-rho)
end_from_plus = (0, 1)
for lag in range(1, 6):
    end_from_plus = advance(end_from_plus, sticky)
    assert moment(end_from_plus, signs) == rho**lag
assert rho == F(3, 5) and tau == 4 and 400/tau == 100
assert isclose(sqrt(tau/400), 0.1) and isclose(sqrt(1/400), 0.05)
print('MC-E10', rho, tau, 400/tau, sqrt(tau/400), sqrt(1/400))

traces = tuple(tuple(map(F, t)) for t in ((-2,-1,-2,-1), (2,1,2,1)))
trace_means = tuple(map(mean, traces))
pooled = mean(trace_means)
within = mean(map(variance, traces))
n = len(traces[0])
between = n * variance(trace_means)
var_plus = F(n-1, n)*within + F(between, n)
r_squared = var_plus/within
assert trace_means == (F(-3, 2), F(3, 2)) and pooled == 0
assert (within, between, var_plus, r_squared) == (F(1, 3), 18, F(19, 4), F(57, 4))
print('MC-E11', trace_means, pooled, within, between, var_plus, sqrt(r_squared))

particles = (0, 0, 1, 1)
likelihood = (F(1, 4), F(3, 4))
raw = tuple(likelihood[x]/len(particles) for x in particles)
normalizer = sum(raw)
particle_weights = tuple(a/normalizer for a in raw)
cdf = tuple(accumulate(particle_weights))
points = tuple(F(1, 16)+F(i, len(particles)) for i in range(len(particles)))
ancestors = tuple(bisect_right(cdf, u) for u in points)
resampled = tuple(particles[i] for i in ancestors)
mass_one = moment(particle_weights, particles)
weight_ess = 1/sum(a*a for a in particle_weights)
assert raw == (F(1, 16), F(1, 16), F(3, 16), F(3, 16)) and normalizer == F(1, 2)
assert particle_weights == (F(1, 8), F(1, 8), F(3, 8), F(3, 8))
assert cdf == tuple(F(i, 16) for i in (2, 4, 10, 16))
assert points == tuple(F(i, 16) for i in (1, 5, 9, 13))
assert ancestors == (0, 2, 2, 3) and resampled == (0, 1, 1, 1)
assert mass_one == F(3,4) and weight_ess == F(16,5) and F(1, len(particles)) == F(1, 4)
print('MC-E12', raw, particle_weights, mass_one, weight_ess, tuple(i+1 for i in ancestors), resampled, F(1, 4))
