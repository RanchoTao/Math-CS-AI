"""Independently evaluate the ideal state vectors, probabilities, and query examples."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import asin, gcd, isclose, pi, sin, sqrt


def apply(matrix, vector):
    return tuple(sum(a*x for a, x in zip(row, vector)) for row in matrix)


def tensor(a, b):
    return tuple(x*y for x in a for y in b)


def inner(a, b):
    return sum(x.conjugate()*y for x, y in zip(a, b))


def probabilities(vector):
    return tuple(abs(x)**2 for x in vector)


def close(a, b, tolerance=1e-12):
    return all(abs(x-y) < tolerance for x, y in zip(a, b)) and len(a) == len(b)


def apply_both_h(vector):
    rows = [(1/sqrt(2), 1/sqrt(2)), (1/sqrt(2), -1/sqrt(2))]
    return apply([tensor(a, b) for a in rows for b in rows], vector)


def permute(vector, mapped):
    output = [0]*len(vector)
    for i, x in enumerate(vector):
        output[mapped(i)] = x
    return tuple(output)


def grover(amplitudes, marked):
    flipped = [-a if i in marked else a for i, a in enumerate(amplitudes)]
    twice_mean = F(2*sum(flipped), len(flipped))
    result = [twice_mean-a for a in flipped]
    assert sum(a*a for a in result) == sum(a*a for a in amplitudes)
    return result, twice_mean/2


def label(num, *items):
    print(f'QC-E{num:02d}', *items)


def main():
    n, target = 8, 5
    state = [F(1)]*n
    probs = [state[target]**2/n]
    means, marked_amplitude, unmarked_amplitude = [], [], []
    for _ in range(2):
        state, mean = grover(state, {target})
        means.append(mean)
        marked_amplitude.append(state[target])
        unmarked_amplitude.append(state[0])
        probs.append(state[target]**2/n)
    assert means == [F(3, 4), F(1, 8)]
    assert marked_amplitude == [F(5, 2), F(11, 4)] and unmarked_amplitude == [F(1, 2), -F(1, 4)]
    assert probs == [F(1, 8), F(25, 32), F(121, 128)]
    print('Example', means, marked_amplitude, unmarked_amplitude, probs)

    zero, one = (1, 0), (0, 1)
    state = 3/5, 4j/5
    shifted = tuple(1j*a for a in state)
    assert close(shifted, (3j/5, -4/5)) and isclose(inner(state, state).real, 1)
    assert close(probabilities(state), (9/25, 16/25)) and close(probabilities(state), probabilities(shifted))
    label(1, shifted, probabilities(state))

    h = ((1/sqrt(2), 1/sqrt(2)), (1/sqrt(2), -1/sqrt(2)))
    z = ((1, 0), (0, -1))
    minus_i = ((-1, 0), (0, -1))
    after_h = apply(h, zero)
    relative, global_shift = [apply(h, apply(g, after_h)) for g in (z, minus_i)]
    assert close(relative, one) and close(global_shift, (-1, 0))
    assert close(probabilities(relative), (0, 1)) and close(probabilities(global_shift), (1, 0))
    label(2, relative, global_shift)

    second = F(3, 5), F(4, 5)
    state = tensor(one, second)
    assert state == (0, 0, F(3, 5), F(4, 5)) and sum(x*x for x in state[2:]) == 1
    assert state[-1]**2 == F(16, 25) and state[2:] == second
    label(3, state, sum(x*x for x in state[2:]), state[-1]**2, second)

    after_h = tensor(apply(h, zero), one)
    bell = permute(after_h, lambda j: j ^ (j >> 1))
    assert close(bell, (0, 1/sqrt(2), 1/sqrt(2), 0))
    p = probabilities(bell)
    margins = (p[0]+p[1], p[2]+p[3]), (p[0]+p[2], p[1]+p[3])
    det = bell[0]*bell[3]-bell[1]*bell[2]
    assert all(close(marg, (0.5, 0.5)) for marg in margins)
    assert p[2]/(p[2]+p[3]) == 1 and isclose(det, -0.5)
    label(4, bell, margins, det)

    plus = apply(h, zero)
    before = abs(inner(tensor(zero, zero), tensor(plus, zero)))
    after = abs(inner(tensor(zero, zero), tensor(plus, plus)))
    assert isclose(before, 1/sqrt(2)) and isclose(after, 0.5) and not isclose(before, after)
    label(5, before, after)

    for sign, desired in ((1, (0.5, 0, 0, 0.5)), (-1, (0, 0.5, 0.5, 0))):
        state = 1/sqrt(2), 0, 0, sign/sqrt(2)
        direct = probabilities(state)
        rotated = probabilities(apply_both_h(state))
        assert close(direct, (0.5, 0, 0, 0.5)) and close(rotated, desired)
        label(6, sign, direct, rotated)

    marked = {1, 4, 9, 14}
    state, mean = grover([F(1)]*16, marked)
    assert mean == F(1, 2)
    actual = tuple(a/4 for a in state)
    assert all(a == (F(1, 2) if j in marked else 0) for j, a in enumerate(actual))
    assert sum(a*a for a in actual) == 1
    label(7, mean, actual, tuple(a*a for a in actual))

    state = [F(1)]*16
    amplitudes, success = [], []
    for k in range(1, 5):
        state, _ = grover(state, {0})
        if k >= 2:
            amplitudes.append(state[0])
            success.append(state[0]**2/16)
            assert isclose(success[-1], sin((2*k+1)*asin(1/4))**2)
    assert amplitudes == [F(61, 16), F(251, 64), F(781, 256)]
    assert success == [F(3721, 4096), F(63001, 65536), F(609961, 1048576)]
    assert success[1] == max(success)
    label(8, amplitudes, success)

    minus = 1/sqrt(2), -1/sqrt(2)
    state = tensor((3/5, 4/5), minus)
    result = permute(state, lambda j: j ^ int((j >> 1) == 0))
    assert close(result, tensor((-3/5, 4/5), minus))
    p = probabilities(result)
    assert close((sum(p[:2]), sum(p[2:])), (9/25, 16/25))
    label(9, result, (sum(p[:2]), sum(p[2:])))

    n = 4
    qft = [[exp(2j*pi*k*x/n)/sqrt(n) for x in range(n)] for k in range(n)]
    cols = list(zip(*qft))
    assert all(abs(inner(a, b)-int(i == j)) < 1e-12 for i, a in enumerate(cols) for j, b in enumerate(cols))
    v1, v3 = cols[1], cols[3]
    period = apply(qft, (0, 1/sqrt(2), 0, 1/sqrt(2)))
    assert close(v1, (0.5, 0.5j, -0.5, -0.5j))
    assert close(v3, (0.5, -0.5j, -0.5, 0.5j))
    assert close(period, (1/sqrt(2), 0, -1/sqrt(2), 0))
    assert close(probabilities(period), (0.5, 0, 0.5, 0))
    label(10, v1, v3, period, probabilities(period))

    pows = [pow(2, k, 21) for k in range(7)]
    r = pows[1:].index(1)+1
    midpoint = pow(2, r//2, 21)
    factors = gcd(midpoint-1, 21), gcd(midpoint+1, 21)
    assert pows == [1, 2, 4, 8, 16, 11, 1] and r == 6 and midpoint == 8
    assert factors == (7, 3) and factors[0]*factors[1] == 21
    label(11, pows, r, midpoint, factors)

    p = F(2, 3)
    masses = [
        p**sum(bits)*(1-p)**(5-sum(bits))
        for bits in product((0, 1), repeat=5) if sum(bits) >= 3
    ]
    assert sum(masses) == F(64, 81)
    label(12, sum(masses))


if __name__ == '__main__':
    main()
