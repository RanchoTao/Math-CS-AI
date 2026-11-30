"""Recompute the analytic, geometric, and Monte Carlo lesson results."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, isclose, pi, sqrt
from random import Random
from statistics import variance


def moments(outcomes):
    assert sum(p for _, p in outcomes) == 1
    average = sum(y*p for y, p in outcomes)
    return average, sum(p*(y-average)**2 for y, p in outcomes)


def importance(values, probabilities):
    return [(value/p, p) for value, p in zip(values, probabilities)]


def dot(u, v):
    return sum(x*y for x, y in zip(u, v))


def label(num, *items):
    print(f'RE-E{num:02d}', *items)


def main():
    rho, incident = F(2, 5), 3
    truth = rho*incident
    brdf = float(rho)/pi
    cosine = [(brdf*incident*mu)/(mu/pi) for mu in (0.1, 0.5, 0.9)]
    uniform = [2*truth*mu for mu in (F(1, 4), F(3, 4))]
    assert truth == F(6, 5) and uniform == [F(3, 5), F(9, 5)]
    assert all(isclose(x, truth) for x in cosine) and sum(uniform)/len(uniform) == truth
    print('Example', truth, cosine, uniform)

    intensity, radius, angle = 24, 2, F(3, 4)
    irradiance = intensity*angle/radius**2
    assert irradiance == F(9, 2)
    label(1, irradiance)

    origin, direction, radius_squared = (0, 1, -5), (0, 0, 2), 5
    a, b, c = dot(direction, direction), 2*dot(origin, direction), dot(origin, origin)-radius_squared
    discriminant = b*b-4*a*c
    roots = tuple(F(-b+sign*int(sqrt(discriminant)), 2*a) for sign in (-1, 1))
    assert roots == (F(3, 2), F(7, 2)) and all(a*t*t+b*t+c == 0 for t in roots)
    closest = min(t for t in roots if t > F(1, 1000))
    hit = tuple(o+closest*d for o, d in zip(origin, direction))
    normal = tuple(float(coord)/sqrt(radius_squared) for coord in hit)
    distance = closest*sqrt(dot(direction, direction))
    assert hit == (0, 1, -2) and isclose(distance, 3) and isclose(dot(normal, normal), 1)
    label(2, roots, hit, distance, normal)

    cosine_integral = 2*pi*(1/2)
    reflects = [float(k)*cosine_integral/pi for k in (F(2, 3), F(3, 2))]
    assert isclose(reflects[0], 2/3) and isclose(reflects[1], 1.5)
    assert isclose(1-reflects[0], 1/3) and 0 <= reflects[0] <= 1 < reflects[1]
    label(3, reflects, 1-reflects[0])

    p_area, radius, cosine = F(1, 2), 3, F(3, 5)
    jacobian = cosine/radius**2
    p_solid = p_area/jacobian
    assert p_solid == F(15, 2) and p_solid*jacobian == p_area
    label(4, p_area, jacobian, p_solid, 'occluded contribution = 0')

    masses = (1, 3)
    u = importance(masses, (F(1, 2), F(1, 2)))
    p = importance(masses, (F(1, 4), F(3, 4)))
    assert [v for v, _ in u] == [2, 6] and [v for v, _ in p] == [4, 4]
    assert moments(u) == (4, 4) and moments(p) == (4, 0)
    label(5, u, p, moments(u), moments(p))

    weight = 2*truth
    exact_variance = weight**2*(F(1, 3)-F(1, 2)**2)
    mean_variance = exact_variance/64
    rng = Random(211)
    simulated_means = [float(weight)*sum(rng.random() for _ in range(64))/64 for _ in range(4096)]
    empirical = variance(simulated_means)
    assert exact_variance == F(12, 25) and mean_variance == F(3, 400)
    assert isclose(sqrt(mean_variance), sqrt(3)/20) and isclose(empirical, mean_variance, rel_tol=0.12)
    label(6, exact_variance, mean_variance, sqrt(mean_variance), empirical)

    probabilities_a = (F(1, 4), F(3, 4))
    probabilities_b = (F(1, 2), F(1, 2))
    visible = (6, 4*0)
    outcomes_a, outcomes_b = (importance(visible, p) for p in (probabilities_a, probabilities_b))
    assert [v for v, _ in outcomes_a] == [24, 0] and [v for v, _ in outcomes_b] == [12, 0]
    assert moments(outcomes_a) == (6, 108) and moments(outcomes_b) == (6, 36)
    label(7, outcomes_a, moments(outcomes_a), outcomes_b, moments(outcomes_b))

    beta = F(1)
    cumulative = [beta*1]
    for weight, emission in [(F(3, 5), 0), (F(1, 2), 8)]:
        beta *= weight
        cumulative.append(beta*emission)
    assert beta == F(3, 10) and cumulative == [1, 0, F(12, 5)] and sum(cumulative) == F(17, 5)
    label(8, beta, cumulative, sum(cumulative))

    q, reference = F(3, 5), 5
    roulette = [(reference/q, q), (0, 1-q)]
    mean, var = moments(roulette)
    second = sum(x*x*p for x, p in roulette)
    no_weight = [(reference, q), (0, 1-q)]
    assert roulette[0][0] == F(25, 3) and second == F(125, 3)
    assert (mean, var, moments(no_weight)[0]-reference) == (5, F(50, 3), -2)
    label(9, roulette, mean, second, var, moments(no_weight)[0]-reference)

    densities = [(F(3, 4), F(1, 4)), (F(1, 4), F(3, 4))]
    outcomes = Counter()
    for a, b in product(range(2), repeat=2):
        value = 0
        for strategy, sample in enumerate((a, b)):
            density = densities[strategy][sample]
            balance = density/sum(row[sample] for row in densities)
            value += balance*masses[sample]/density
        outcomes[value] += densities[0][a]*densities[1][b]
    assert outcomes == {2: F(3, 16), 4: F(10, 16), 6: F(3, 16)}
    assert moments(list(outcomes.items())) == (4, F(3, 2))
    label(10, sorted(outcomes.items()), moments(list(outcomes.items())))

    p = F(1, 10)
    assert moments([(10, p), (0, 1-p)]) == (1, 9)
    for count, expected in ((100, F(3, 10)), (400, F(3, 20))):
        outcomes = [(F(10*k, count), comb(count, k)*p**k*(1-p)**(count-k)) for k in range(count+1)]
        mu, var = moments(outcomes)
        assert mu == 1 and var == expected**2
        label(11, count, mu, var, expected)

    ratio = F(1, 2)
    full = 2/(1-ratio)
    truncated = sum(2*ratio**k for k in range(4))
    assert (full, truncated, truncated-full) == (4, F(15, 4), -F(1, 4))
    assert 2*ratio**4/(1-ratio) == full-truncated
    label(12, full, truncated, truncated-full)


if __name__ == '__main__':
    main()
