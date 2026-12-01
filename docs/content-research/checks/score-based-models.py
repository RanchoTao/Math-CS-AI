from fractions import Fraction as F
from math import isclose, sqrt


def score(x, mean, variance):
    return -(x-mean)/variance


def transport(x, start, stop):
    return x*sqrt((1+3*stop)/(1+3*start))


def check(label, actual, expected):
    if isinstance(actual, float):
        assert isclose(actual,expected,abs_tol=1e-9)
    else:
        assert actual == expected, (label,actual,expected)
    print(label,actual)


def main():
    check('SB example transport', transport(6,1,0), 3)
    check('SB-E01', tuple(score(F(x),2,4) for x in [-2,6]), (1,-1))
    a = F(1,3)
    objective = lambda a: -a + 3*a*a/2
    assert all(objective(a) < objective(b) for b in [0,a-F(1,100),a+F(1,100)])
    check('SB-E02 objective', objective(a), F(-1,6))
    posterior_mean = F(2,2+3)*5
    check('SB-E03', (posterior_mean,score(F(5),posterior_mean,3)), (2,-1))
    variances = [s*s for s in [F(1,2),F(2)]]
    energy = [1/v for v in variances]
    check('SB-E04', (energy,[u*v for u,v in zip(energy,variances)]), ([4,F(1,4)],[1,1]))
    h, x = F(1,4), F(2)
    next_position = lambda z: x+h*score(x,0,1)+sqrt(2*h)*z
    mean = next_position(0)
    variance = (next_position(1)-mean)**2
    assert isclose(variance,0.5)
    check('SB-E05 conditional mean', mean, 1.5)
    check('SB-E06 stationary variance', 2*h/(1-(1-h)**2), F(8,7))
    h, x, t = F(1,4), F(4), 1
    drift = -3*score(x,0,1+3*t)
    check('SB-E07 reverse step', (x-h*drift,3*h), (F(13,4),F(3,4)))
    f, g_squared, s = 2, 4, F(-1,2)
    check('SB-E08 clock-adjusted drift', (f-g_squared*s,-f+g_squared*s), (4,-4))
    x, v = F(3), F(4)
    density_second_over_density = (x/v)**2 - 1/v
    flow_speed_derivative = F(3,2)/v
    negative_flux_derivative = -flow_speed_derivative - flow_speed_derivative*x*score(x,0,v)
    check('SB-E09 flux check divided by density', negative_flux_derivative, F(3,2)*density_second_over_density)
    approx = 6+F(-1,2)*F(3,2)*6/4
    assert approx == F(39,8)
    check('SB-E10 Euler error', approx-transport(6,1,0.5), 0.131583509747431)
    factor = transport(1,1,0)
    check('SB-E11 variance mismatch', 9*factor**2-1, 1.25)
    totals = [abs(F(mean,100))+abs(F(var,100)-1) for mean,var in [(2,110),(-1,98)]]
    check('SB-E12', totals, [F(3,25),F(3,100)])


if __name__ == '__main__':
    main()
