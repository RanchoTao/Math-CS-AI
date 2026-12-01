"""Recompute the stochastic-processes example and exercises."""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, exp, factorial, gcd, isclose, prod
from platform import python_version


def advance(law, transition):
    return tuple(
        sum(law[i] * transition[i][j] for i in range(len(law)))
        for j in range(len(law))
    )


def state_law(transition, start, steps):
    law = tuple(int(i == start) for i in range(len(transition)))
    for _ in range(steps):
        law = advance(law, transition)
    return law


def path_probability(transition, path):
    return prod(transition[i][j] for i, j in zip(path, path[1:]))


def reachable(transition, start):
    seen = {start}
    pending = [start]
    while pending:
        i = pending.pop()
        for j, probability in enumerate(transition[i]):
            if probability and j not in seen:
                seen.add(j)
                pending.append(j)
    return seen


def poisson_factor(mean, count):
    """Return the exact coefficient multiplying exp(-mean)."""
    return Q(mean) ** count / factorial(count)


def poisson_probability(mean, count):
    return float(poisson_factor(mean, count)) * exp(-float(mean))


def bernoulli_law(probability, length):
    q = 1 - probability
    return [
        (seq, prod(probability if value else q for value in seq))
        for seq in product((0, 1), repeat=length)
    ]


def weighted_moment(distribution, power):
    return sum(probability * value ** power for value, probability in distribution)


def main():
    print("Python", python_version())
    a, b = Q(1, 5), Q(2, 5)
    transition = ((1 - a, a), (b, 1 - b))
    stationary = (Q(2, 3), Q(1, 3))
    assert advance(stationary, transition) == stationary
    for q0 in (Q(0), Q(1, 2), Q(1)):
        law = (1 - q0, q0)
        for n in range(12):
            expected = stationary[1] + (1 - a - b) ** n * (q0 - stationary[1])
            assert law[1] == expected
            law = advance(law, transition)
    observed = [state_law(transition, 1, n)[1] for n in (1, 2, 3)]
    path_total = sum(
        path_probability(transition, (1, 1, middle, 1)) for middle in (0, 1)
    )
    assert observed == [Q(3, 5), Q(11, 25), Q(47, 125)]
    assert path_total == observed[0] * observed[1] == Q(33, 125)
    for i, j, k in product((0, 1), repeat=3):
        shifted = advance(advance(stationary, transition), transition)[i]
        assert (
            stationary[i] * transition[i][j] * state_law(transition, j, 2)[k]
            == shifted * transition[i][j] * state_law(transition, j, 2)[k]
        )
    print("主例", "平稳", *stationary, "前三步", *observed, "联合", path_total)

    p = ((Q(1, 2), Q(1, 3), Q(1, 6)), (Q(1, 4), Q(1, 2), Q(1, 4)), (0, 0, 1))
    paths = [path_probability(p, (0, j, 2)) for j in range(3)]
    two_steps = state_law(p, 0, 2)[2]
    assert paths == [Q(1, 12), Q(1, 12), Q(1, 6)] and two_steps == sum(paths) == Q(1, 3)
    first_in_two = sum(paths[:2])
    assert first_in_two == two_steps - p[0][2] == Q(1, 6)
    print("SP-E01", *paths, "两步", two_steps, "首达", first_in_two)

    p = ((0, Q(1, 4), Q(3, 4)), (0, 1, 0), (0, 0, 1))
    connected = [reachable(p, start) for start in range(3)]
    assert connected == [{0, 1, 2}, {1}, {2}]
    classes = {
        frozenset(j for j in connected[i] if i in connected[j]) for i in range(3)
    }
    closed = {cls for cls in classes if all(connected[j] <= cls for j in cls)}
    assert classes == {frozenset((0,)), frozenset((1,)), frozenset((2,))}
    assert closed == {frozenset((1,)), frozenset((2,))}
    for weight in (Q(0), Q(1, 5), Q(2, 5), Q(3, 5), Q(4, 5), Q(1)):
        candidate = (0, weight, 1 - weight)
        assert advance(candidate, p) == candidate
    from_a = state_law(p, 0, 3)
    assert from_a == (0, Q(1, 4), Q(3, 4))
    print("SP-E02", "闭类 B、C，平稳 (0,w,1-w)，三步", *from_a)

    cycle = ((0, 1, 0), (0, 0, 1), (1, 0, 0))
    uniform = (Q(1, 3),) * 3
    assert advance(uniform, cycle) == uniform
    return_times = [n for n in range(1, 13) if state_law(cycle, 0, n)[0]]
    assert return_times == [3, 6, 9, 12] and gcd(*return_times) == 3
    observed = [state_law(cycle, 0, n) for n in range(6)]
    visits = [law.index(1) for law in observed]
    assert visits == [0, 1, 2, 0, 1, 2] and Counter(visits) == {0: 2, 1: 2, 2: 2}
    print("SP-E03", "周期", gcd(*return_times), "平稳", *uniform, "访问", visits)

    p = ((Q(1, 2), Q(1, 4), Q(1, 4)), (Q(1, 4), Q(1, 4), Q(1, 2)), (0, 0, 1))
    # Solve the system from the two nonabsorbing rows by Cramer's rule.
    a11, a12 = 1 - p[0][0], -p[0][1]
    a21, a22 = -p[1][0], 1 - p[1][1]
    determinant = a11 * a22 - a12 * a21
    u, v = (a22 - a12) / determinant, (a11 - a21) / determinant
    assert (u, v) == (Q(16, 5), Q(12, 5))
    for i, expected in enumerate((u, v)):
        law = tuple(int(k == i) for k in range(3))
        tail_sum = 0
        for n in range(40):
            tail = 1 - law[2]
            assert tail <= Q(3, 4) ** n
            tail_sum += tail
            law = advance(law, p)
        assert tail_sum <= expected <= tail_sum + 4 * Q(3, 4) ** 40
    print("SP-E04", u, v, "统一上界", 1 / (1 - Q(3, 4)))

    pattern_law = [((z0, z0, z1), Q(1, 4)) for z0, z1 in product((-1, 1), repeat=2)]
    probabilities = [
        sum(weight for triple, weight in pattern_law if triple[i] == triple[i + 1])
        for i in (0, 1)
    ]
    covariances = [
        sum(weight * triple[i] * triple[i + 1] for triple, weight in pattern_law)
        for i in (0, 1)
    ]
    one_point = [
        sum(weight for triple, weight in pattern_law if triple[i] == 1)
        for i in range(3)
    ]
    assert one_point == [Q(1, 2)] * 3
    assert probabilities == [1, Q(1, 2)] and covariances == [1, 0]
    print("SP-E05", "相等概率", *probabilities, "协方差", *covariances)

    even = [(-1, Q(1, 2)), (1, Q(1, 2))]
    odd = [(-2, Q(1, 8)), (0, Q(3, 4)), (2, Q(1, 8))]
    assert [weighted_moment(law, 1) for law in (even, odd)] == [0, 0]
    assert [weighted_moment(law, 2) for law in (even, odd)] == [1, 1]
    for law1, law2 in product((even, odd), repeat=2):
        assert sum(x * y * p1 * p2 for (x, p1), (y, p2) in product(law1, law2)) == 0
    zeros = [sum(weight for value, weight in law if value == 0) for law in (even, odd)]
    assert zeros == [0, Q(3, 4)]
    print("SP-E06", "均值 0，方差 1，跨期协方差 0，零值概率", *zeros)

    a, b = Q(1, 4), Q(1, 2)
    p = ((1 - a, a), (b, 1 - b))
    stationary = (b / (a + b), a / (a + b))
    cov = []
    joint = []
    for lag in (1, 2):
        joint.append(stationary[1] * state_law(p, 1, lag)[1])
        cov.append(joint[-1] - stationary[1] ** 2)
        assert cov[-1] == stationary[0] * stationary[1] * (1 - a - b) ** lag
    assert stationary[1] == Q(1, 3) and cov == [Q(1, 18), Q(1, 72)] and joint[-1] == Q(1, 8)
    print("SP-E07", "协方差", *cov, "两步联合", joint[-1])

    means = [2 * length for length in (Q(1, 2), Q(1))]
    event_coefficient = poisson_factor(means[0], 1) * poisson_factor(means[1], 2)
    total_coefficient = poisson_factor(sum(means), 3)
    conditional = event_coefficient / total_coefficient
    numeric_product = poisson_probability(means[0], 1) * poisson_probability(means[1], 2)
    assert means == [1, 2] and event_coefficient == 2 and total_coefficient == Q(27, 6)
    assert conditional == Q(4, 9) and isclose(numeric_product, 2 * exp(-3), rel_tol=1e-14)
    print("SP-E08", "联合", event_coefficient, "* exp(-3)，条件", conditional)

    rate, elapsed, extra = Q(3, 2), Q(2, 3), Q(4, 3)
    original_exponents = (-rate * (elapsed + extra), -rate * elapsed)
    conditional_exponent = original_exponents[0] - original_exponents[1]
    assert original_exponents == (-3, -1) and conditional_exponent == -2
    numeric = exp(float(original_exponents[0])) / exp(float(original_exponents[1]))
    assert isclose(numeric, exp(-2), rel_tol=1e-14)
    assert 1 / rate == Q(2, 3)
    print("SP-E09", "exp(-2)，期望", 1 / rate)

    mean, mark = 4 * Q(1, 2), Q(1, 4)
    mean_a, mean_b = mean * mark, mean * (1 - mark)
    two_counts = poisson_factor(mean_a, 1) * poisson_factor(mean_b, 2)
    mark_coefficient = comb(3, 1) * mark * (1 - mark) ** 2
    via_total = poisson_factor(mean, 3) * mark_coefficient
    assert (mean_a, mean_b, mark_coefficient) == (Q(1, 2), Q(3, 2), Q(27, 64))
    assert two_counts == via_total == Q(9, 16)
    print("SP-E10", "参数", mean_a, mean_b, "联合", two_counts, "* exp(-2)")

    distribution = Counter()
    for bits, weight in bernoulli_law(Q(2, 3), 5):
        positions = 0
        count = 0
        for bit in bits:
            positions += 1 + 2 * bit
            if positions > 4:
                break
            count += 1
        distribution[count] += weight
    assert distribution == {1: Q(4, 9), 2: Q(14, 27), 3: Q(2, 81), 4: Q(1, 81)}
    assert sum(distribution.values()) == 1
    expectation = sum(count * weight for count, weight in distribution.items())
    mean_interval = 1 * Q(1, 3) + 3 * Q(2, 3)
    assert expectation == Q(130, 81) and mean_interval == Q(7, 3) and 1 / mean_interval == Q(3, 7)
    print("SP-E11", [str(distribution[i]) for i in range(1, 5)], expectation, 1 / mean_interval)

    interval_mean = Q(1 + 3, 2)
    interval_variance = Q((1 - interval_mean) ** 2 + (3 - interval_mean) ** 2, 2)
    assert (interval_mean, interval_variance) == (2, 1)
    upper_bound = 125 * interval_variance / (125 * interval_mean - 200) ** 2
    lower_bound = 80 * interval_variance / (200 - 80 * interval_mean) ** 2
    assert (upper_bound, lower_bound) == (Q(1, 20), Q(1, 20))
    assert 1 - upper_bound - lower_bound == Q(9, 10)
    # S_n = n+2B_n, where B_n is a Binomial(n,1/2) count.
    high_exact = Q(sum(comb(125, k) for k in range((200 - 125) // 2 + 1)), 2 ** 125)
    low_exact = Q(sum(comb(80, k) for k in range((200 - 80) // 2 + 1, 81)), 2 ** 80)
    assert high_exact <= upper_bound and low_exact <= lower_bound
    assert 1 - high_exact - low_exact >= Q(9, 10)
    print("SP-E12", "各尾上界", upper_bound, lower_bound, "区间下界 9/10，独立二项核对通过")


if __name__ == "__main__":
    main()
