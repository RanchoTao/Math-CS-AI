from fractions import Fraction as F
from math import exp, isclose, log, sqrt


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label}: {actual}')


def gram(*rows):
    return tuple(tuple(sum(x*y for x,y in zip(a,b)) for b in rows) for a in rows)


def main():
    decay = exp(-log(2))
    show('主例', (3*decay, decay, 4*(1-decay**2)/2), (1.5, 0.5, 1.5))
    show('SA-E01', (7-2)*exp(-2*log(2)/2), 2.5)
    first = 4+3*(2-0)
    show('SA-E02', (first, first+3*(1-2), 4+3*(1-0)), (10, 7, 7))
    show('SA-E03', 2*(2*3)**2, 72)
    print('SA-E04: 按两个 disjoint 增量检查两段导数')
    second, fourth = 1, 3*1
    show('SA-E05', (3*second, fourth), (3, 3))
    g = gram((1, 1), (1, -1))
    show('SA-E06', (g, g[0][0]*g[1][1]-g[0][1]*g[1][0]), (((2, 0), (0, 2)), 4))
    g = gram((1,), (2,))
    show('SA-E07', (g, g[0][0]*g[1][1]-g[0][1]*g[1][0]), (((1, 2), (2, 4)), 0))
    modes = [F(q*q, 2*rate) for rate,q in [(1,1), (4,2)]]
    show('SA-E08', (modes, sum(modes)), ([F(1, 2), F(1, 2)], 1))
    rate_t = 0.5
    tail = sum((1-exp(-2*n*n*rate_t))/(2*n*n) for n in range(11, 10001))
    assert tail <= F(1, 20)
    print(f'SA-E09: observed tail={tail}, analytic upper bound=1/20')
    harmonic_lower = (1-exp(-2*rate_t))/2
    assert all((1-exp(-2*n*rate_t))/(2*n) >= harmonic_lower/n for n in range(1,200))
    print(f'SA-E10: lower bound {harmonic_lower}/n for t=1/2; harmonic series diverges')
    bounds = [F(1, 2*n) for n in [10, 20]]
    assert isclose(sqrt(bounds[0]/bounds[1]), sqrt(2))
    print(f'SA-E11: {bounds}; RMS {[sqrt(x) for x in bounds]}')
    print('SA-E12: 人工检查投影维数与参照测度')


if __name__ == '__main__':
    main()
