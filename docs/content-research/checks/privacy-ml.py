"""Recompute every result using fixed synthetic inputs and exact arithmetic where possible."""
from fractions import Fraction as F
from math import exp, isclose, log, sqrt


def vector_sum(vectors):
    return tuple(map(sum, zip(*vectors)))


def norm(vector):
    squared = F(sum(x*x for x in vector))
    n = round(sqrt(squared.numerator))
    d = round(sqrt(squared.denominator))
    if n*n == squared.numerator and d*d == squared.denominator:
        return F(n, d)
    return sqrt(squared)


def clip(vector, threshold):
    length = norm(vector)
    scale = min(1, F(threshold)/length) if length else 1
    return tuple(x*scale for x in vector)


def release(grads, threshold, denominator, noise):
    clipped = [clip(g, threshold) for g in grads]
    total = vector_sum(clipped)
    noised = vector_sum((total, noise))
    return clipped, total, noised, tuple(F(x)/denominator for x in noised)


def report(label, *values):
    print(label, *values)


def main():
    c = F(2)
    noise = F(3, 10), -F(3, 5)
    clipped, total, noised, avg = release([(3, 4), (-1, 0), (0, 2)], c, 3, noise)
    updated = tuple(1-F(1, 5)*x for x in avg)
    assert clipped == [(F(6, 5), F(8, 5)), (-1, 0), (0, 2)]
    assert total == (F(1, 5), F(18, 5)) and noised == (F(1, 2), 3)
    assert avg == (F(1, 6), 1) and updated == (F(29, 30), F(4, 5))
    assert F(3, 2)*c == 3
    report('Example', clipped, total, noised, avg, updated)

    users = [[(3, 0), (3, 0)], [(-1, 0)]]
    record_sum = vector_sum(clip(row, c) for group in users for row in group)
    user_sum = vector_sum(clip(vector_sum(group), c) for group in users)
    absent_a = clip(vector_sum(users[1]), c)
    shifts = [norm(tuple(x-y for x, y in zip(total, absent_a))) for total in (record_sum, user_sum)]
    assert (record_sum, user_sum, shifts) == ((3, 0), (1, 0), [4, 2])
    report('PML-E01', record_sum, user_sum, shifts)

    sum_limits = [norm((3, 0)), norm((3-(-3), 0))]
    mean_limits = [F(limit, 10) for limit in sum_limits]
    noise_scales = [2*limit for limit in sum_limits]
    assert (sum_limits, mean_limits, noise_scales) == ([3, 6], [F(3, 10), F(3, 5)], [6, 12])
    report('PML-E02', sum_limits, mean_limits, noise_scales)

    clipped, total, noised, avg = release([(0, 0), (2, 0), (0, -3)], 1, 4, (F(1, 5), -F(1, 5)))
    assert clipped == [(0, 0), (1, 0), (0, -1)] and noised == (F(6, 5), -F(6, 5))
    assert avg == (F(3, 10), -F(3, 10))
    report('PML-E03', clipped, total, noised, avg)

    def rdp(alpha, sensitivity, noise_sd):
        return F(alpha)*sensitivity**2/(2*F(noise_sd)**2)

    rdp4 = rdp(4, 1, 2)
    epsilon4 = 3*rdp4 + log(100)/3
    assert (rdp4, 3*rdp4, round(epsilon4, 6)) == (F(1, 2), F(3, 2), 3.035057)
    report('PML-E04', rdp4, 3*rdp4, round(epsilon4, 6))

    epsilons = {a: 3*rdp(a, 1, 2)+log(100)/(a-1) for a in (2, 4, 8)}
    rounded = {a: round(e, 6) for a, e in epsilons.items()}
    assert rounded == {2: 5.355170, 4: 3.035057, 8: 3.657881} and min(epsilons, key=epsilons.get) == 4
    report('PML-E05', rounded)

    q, n, rounds = F(1, 50), 1000, 50
    sampling = n*q, rounds*q, float((1-q)**rounds)
    assert sampling[:2] == (20, 1) and round(sampling[-1], 6) == 0.364170
    report('PML-E06', *sampling)

    budgets = [(F('0.7'), F('0.000001')), (F('0.15'), F('0.000002')), (F('0.2'), F(0))]
    composed, postprocessed = vector_sum(budgets), vector_sum(budgets[:2])
    assert composed == (F('1.05'), F('0.000003')) and postprocessed == (F('0.85'), F('0.000003'))
    assert postprocessed[0] <= 1 < composed[0]
    report('PML-E07', composed, postprocessed)

    sizes = (60, 40)
    counts = [(54, 32), (51, 26)]
    overall = [F(sum(pair), sum(sizes)) for pair in counts]
    groups = [tuple(F(value, size) for value, size in zip(pair, sizes)) for pair in counts]
    losses = tuple(x-y for x, y in zip(*groups))
    gaps = [abs(g[0]-g[1]) for g in groups]
    assert overall == [F('0.86'), F('0.77')] and overall[0]-overall[1] == F('0.09')
    assert groups == [(F('0.9'), F('0.8')), (F('0.85'), F('0.65'))]
    assert losses == (F('0.05'), F('0.15')) and gaps == [F('0.1'), F('0.2')]
    report('PML-E08', overall, groups, losses, gaps)

    with_record, without = F(80, 100), F(20, 100)
    accuracy = (with_record + 1-without)/2
    assert (with_record, without, accuracy) == (F('0.8'), F('0.2'), F('0.8'))
    report('PML-E09', with_record, without, accuracy)

    bound = 2*F('0.1')+F('0.01')
    assert isclose(exp(log(2)), 2) and bound == F('0.21') < F('0.3')
    report('PML-E10', bound, 'violated')

    weights = (F('0.1'), F('0.2'), F('0.7'))
    c = F('1.5')
    bounds = [norm((w*(c-(-c)), 0)) for w in weights]
    equal = norm(((c-(-c))/3, 0))
    assert sum(weights) == 1 and (bounds[0], bounds[-1], equal) == (F('0.3'), F('2.1'), 1)
    report('PML-E11', bounds, equal)

    norms = [F(i, 2) for i in range(6)]
    sigma = F('1.2')
    clips = [F(sum(n > c for n in norms), len(norms)) for c in (1, 2)]
    scales = [sigma*c for c in (1, 2)]
    rdp_values = [rdp(4, c, s) for c, s in zip((1, 2), scales)]
    assert clips == [F(1, 2), F(1, 6)] and scales == [F('1.2'), F('2.4')]
    assert rdp_values[0] == rdp_values[1]
    report('PML-E12', clips, scales, rdp_values)


if __name__ == '__main__':
    main()
