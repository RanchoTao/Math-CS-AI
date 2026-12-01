from fractions import Fraction as F
from math import isclose, pi, sqrt, sin, cos


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f'{label}: {actual}')


def main():
    dimension, radius = 3, 2
    sectional = F(1, radius**2)
    show('主例', ((dimension - 1) * sectional, dimension * sectional), (F(1, 2), F(3, 4)))
    show('GA-E01', F(2, 4) + F(6, 9), F(7, 6))
    print('GA-E02: 检查无边界分部积分与连通性')
    hessian = [2, -2]
    show('GA-E03', (F(8 + 8, 2), sum(h*h for h in hessian), sum(hessian)), (8, 8, 0))
    show('GA-E04', 5 * F(8, 5 - 1), 10)
    print('GA-E05: 检查对 ε 的导数与测试函数分部积分')
    area = 5 * sqrt(1 + 2**2 + (-3)**2)
    assert isclose(area**2, 350)
    print(f'GA-E06: 5√14 = {area}, divergence = 0')
    x = 0
    show('GA-E07', 2 / (1 + 4*x*x)**1.5, 2)
    samples = 48
    theta = [pi * (j + 0.5) / samples for j in range(samples)]
    integral = sum((cos(x)*sin(2*y))**2 + (2*sin(x)*cos(2*y))**2 for x in theta for y in theta) / samples**2
    assert isclose(integral, 1.25)
    print(f'GA-E08: 5π²/4 = {integral*pi*pi}')
    n, r2, time = 2, 9, 1
    mcf = r2 - 2*n*time
    rcf = r2 - 2*(n-1)*time
    show('GA-E09', (mcf, F(r2, 2*n)), (5, F(9, 4)))
    show('GA-E10', (rcf, F(r2, 2*(n-1)), F(n, n-1)), (7, F(9, 2), 2))
    eigenvalue = F(n - 1, rcf)
    show('GA-E11', (n * eigenvalue, 2*n*eigenvalue**2, F(4, rcf**2)), (F(2, 7), F(4, 49), F(4, 49)))
    show('GA-E12', F(r2) - 2*(n-1)*F(9, 2), 0)


if __name__ == '__main__':
    main()
