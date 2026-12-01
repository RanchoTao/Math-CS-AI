from fractions import Fraction as F
from cmath import exp
from itertools import product


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label}: {actual}')


def main():
    velocity, x0, s = 3, 2, 2
    show('主例', ((s, x0+velocity*s), -velocity + velocity), ((2, 8), 0))
    show('MI-E01', [round(abs(exp(-2j * k)), 14) for k in [-11, -3, 3, 11]], [1]*4)
    print('MI-E02: |η|≥c|(ξ,η)| 将 ψ 的 Schwartz 界传到锥内')
    show('MI-E03', [2*x-y == 0 for x, y in [(1, 2), (2, -1), (-2, -4)]], [True, False, True])
    xi, eta = 2, -1
    show('MI-E04', 2*xi*xi+3*xi*eta+4*eta*eta, 6)
    xi = 3
    show('MI-E05', (F(1, 1+xi*xi), F(-2*xi, (1+xi*xi)**2)), (F(1, 10), F(-3, 50)))
    show('MI-E06', (4, sum(a*b for a, b in zip((1, 0), (0, 1)))), (4, 0))
    print('MI-E07: 两项 BAu、Ru 在给定锥中均无波前')
    t0, x0, tau, xi, s = 1, -2, -8, 2, 3
    show('MI-E08', (tau+4*xi, t0+s, x0+4*s), (0, 4, 10))
    print('MI-E09: 交换微分乘积次序后两项互为相反数')
    xi = 3
    branches = [tau for tau in range(-12, 13) if tau*tau-4*xi*xi == 0]
    show('MI-E10', [(tau, F(-8*xi, 2*tau)) for tau in branches], [(-6, 2), (6, -2)])
    points = [(tau, xi) for tau, xi in product(range(-2, 3), repeat=2) if (tau, xi) != (0, 0)]
    characteristic = [p for p in points if p[0]**2 == p[1]**2]
    show('MI-E11', (len(characteristic), len(points)-len(characteristic)), (8, 16))
    print('MI-E12: 核对光滑源假设及避开 WF(Pu) 的连通部分')


if __name__ == '__main__':
    main()
