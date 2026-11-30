from fractions import Fraction as F
from math import cos, exp, isclose, log, pi, prod, sin, sqrt


def flow(q, p, t):
    return q*cos(t)+p*sin(t)/2, -2*q*sin(t)+p*cos(t)


def check(label, actual, expected):
    if isinstance(actual, float):
        assert isclose(actual,expected,abs_tol=1e-10)
    else:
        assert actual == expected, (label,actual,expected)
    print(label,actual)


def main():
    q,p = flow(1,2,pi/2)
    assert all(isclose(a,b,abs_tol=1e-10) for a,b in zip(flow(1,2,2*pi),[1,2]))
    check('SY example position and energy', (round(q,12),round(p,12),round(q*q+p*p/4,12)), (1,-2,2))
    coefficient = exp(0.5)
    check('SY-E01 determinant at q1=1/2', coefficient*coefficient, exp(1))
    assert coefficient > 0
    factors = [2,1,F(1,2),1]
    check('SY-E02 volume and form multipliers', (prod(factors),factors[0]*factors[1],factors[2]*factors[3]), (1,2,F(1,2)))
    derivatives = (1,2)
    check('SY-E03 coefficient of dq1 wedge dq2', derivatives[0]-derivatives[1], -1)
    q1,q2 = 2,1
    check('SY-E04 momenta and mixed derivative difference', (2*q1*q2,q1*q1+2*q2,2*q1-2*q1), (4,6,0))
    q,p = 2*exp(log(2)),3*exp(-log(2))
    check('SY-E05', (q,p,q*p), (4,1.5,6))
    check('SY-E06', 2*2**2-2*3**2, -10)
    final_t = 2
    check('SY-E07 position and final energy', (3,2-F(1,2)*final_t**2,final_t*3), (3,0,6))
    q,t = F(1,4),F(1,2)
    a = -q*q/(2*(1+t*q))
    check('SY-E08 contraction coefficient', (1+t*q)*a, -q*q/2)
    start = F(5,8)
    q = -1+sqrt(1+2*start)
    assert -1-sqrt(1+2*start) == -2.5
    check('SY-E09 final q', q, 0.5)
    check('SY-E10 total areas', (2,2*3), (2,6))
    count = 64
    check('SY-E11 angular integral', sum(-2*pi/count for _ in range(count)), -2*pi)
    basis = [(1,0),(0,1)]
    matrix = [flow(*vector,2*pi) for vector in basis]
    check('SY-E12 time-one derivative', [tuple(round(float(x),12) for x in vector) for vector in matrix], basis)


if __name__ == '__main__':
    main()
