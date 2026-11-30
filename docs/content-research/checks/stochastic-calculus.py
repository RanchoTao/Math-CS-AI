from fractions import Fraction as F
from math import exp, isclose, pi, sqrt


def check(label, actual, expected):
    if isinstance(actual, float):
        assert isclose(actual,expected,abs_tol=1e-9), (label,actual,expected)
    else:
        assert actual == expected, (label,actual,expected)
    print(label,actual)


def normal_exponential_moment(theta, variance, location=0):
    return exp(theta*location+theta*theta*variance/2)


def main():
    t = F(3,2)
    variance = 2**2*t
    check('SC example second moment and correction', (t*t+variance,variance), (F(33,4),6))
    w = [F(2),F(-1)]
    dw = [F(1,4),F(-3,4)]
    check('SC-E01 sample and variance', (sum(a*b for a,b in zip(w,dw)),sum(a*a*F(1,2) for a in w)), (F(5,4),F(5,2)))
    x = [F(0),F(1,2),F(-1,2)]
    dw = [b-a for a,b in zip(x,x[1:])]
    left, right = [sum(a*b for a,b in zip(w,dw)) for w in (x[:-1],x[1:])]
    check('SC-E02 endpoint sums and quadratic variation', (left,right,sum(d*d for d in dw)), (F(-1,2),F(3,4),right-left))
    h = F(2,64)
    mean_q = 64*h
    var_q = 64*(3*h*h-h*h)
    check('SC-E03', (mean_q,var_q,var_q/F(1,2)**2), (2,F(1,8),F(1,2)))
    covariance = sum(h*k*dt for h,k,dt in zip([1,2],[-1,3],[F(1,4),F(3,4)]))
    check('SC-E04', covariance, F(17,4))
    t = 2
    n = 4096
    integral = sum(3*((i+0.5)*t/n)**2 for i in range(n))*t/n
    assert isclose(integral,t**3,rel_tol=1e-7)
    check('SC-E05 variance via integral of the fourth Gaussian moment', t**3, 8)
    expectation = normal_exponential_moment(1,9*t,-3*t)
    check('SC-E06', expectation, exp(F(3,2)*t))
    check('SC-E07 covariation and drift coefficient at U=0', (2*(-3)*F(1,2),0+2*(-3)), (-3,-6))
    increment_moments = [1,1]
    check('SC-E08 variance with adaptive weight', 1*increment_moments[0]+increment_moments[0]*increment_moments[1], 2)
    theta, t = F(1,2), 2
    correction = theta**2*t/2
    check('SC-E09 correction', correction, F(1,4))
    check('SC-E09 density mean', exp(-correction)*normal_exponential_moment(theta,t), 1)
    width = 0.002
    grid = [(i+0.5)*width for i in range(-8000,8000)]
    weighted = [exp(-x*x/(2*t)+theta*x-correction)/sqrt(2*pi*t)*width for x in grid]
    location = sum(x*w for x,w in zip(grid,weighted))
    variance = sum((x-location)**2*w for x,w in zip(grid,weighted))
    check('SC-E10 tilted mass', sum(weighted), 1)
    check('SC-E10 tilted mean', location, 1)
    check('SC-E10 tilted variance', variance, 2)
    new_drift = 3*theta-2
    check('SC-E11 moments', (new_drift*t,3**2*t), (-1,18))
    rms = [sqrt(F(2,n)) for n in [16,64]]
    check('SC-E12 RMS ratio', rms[0]/rms[1], 2)


if __name__ == '__main__':
    main()
