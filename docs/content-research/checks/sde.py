from fractions import Fraction as F
from math import exp, isclose, log, sin


def ou_transition(t, start, rate, location, noise, initial_variance=0):
    decay = exp(-rate*t)
    return (location+(start-location)*decay,
            decay**2*initial_variance+noise**2*(1-decay**2)/(2*rate))


def euler(initial, step, increments):
    path = [initial]
    for noise in increments:
        path.append((1-step)*path[-1]+2*noise)
    return path


def check(label, actual, expected):
    if isinstance(actual, tuple):
        assert len(actual)==len(expected) and all(isclose(a,b,abs_tol=1e-10) for a,b in zip(actual,expected))
    elif isinstance(actual, float):
        assert isclose(actual,expected,abs_tol=1e-10)
    else:
        assert actual == expected, (label,actual,expected)
    print(label,actual)


def main():
    interval = log(2)/2
    check('SD example', (*ou_transition(interval,3,2,1,2),2**2/(2*2)), (2,0.75,1))
    increments = [F(1,2),F(-1,4)]
    check('SD-E01 constant integral test', sum(2*dw for dw in increments), 2*sum(increments))
    positions = [0,0.5,0.25]
    reflected = [-x for x in positions]
    check('SD-E02 reflected increments example', [b-a for a,b in zip(reflected,reflected[1:])], [-0.5,0.25])
    b = lambda x: -2*x+3
    sigma = lambda x: 1+0.5*sin(x)
    sample = [-3,-1,0,1,3]
    assert all(abs(b(x))+abs(sigma(x)) <= F(9,2)*(1+abs(x)) for x in sample)
    assert all(abs(sigma(x)-sigma(y)) <= F(1,2)*abs(x-y) for x in sample for y in sample)
    check('SD-E03 drift difference test', abs(b(1)-b(-1))/2, 2)
    start = F(2)
    remaining = 1/start
    assert 1/(1/start-F(49,100)) == 100
    check('SD-E04 blow-up time', remaining, F(1,2))
    mean, variance = ou_transition(interval,3,2,1,2)
    check('SD-E05', ou_transition(interval,mean,2,1,2,variance), (1.5,0.9375))
    for t in [0,0.25,1]:
        check('SD-E06 stationary moments', ou_transition(t,-1,3,-1,6**0.5,1), (-1,1))
    x = 2
    check('SD-E07 generator of square', 2*x*(2*x)+(F(1,2)*3**2)*2, 25)
    x = F(2)
    # Use p(x)=x^3 to test differentiating both products in the displayed operator.
    p, d1, d2 = x**3, 3*x**2, 6*x
    check('SD-E08 operator on test function x^3', p+x*d1+(2*p+4*x*d1+x*x*d2)/2, 14*x**3)
    v = F(2,3)
    p = exp(-float(x*x/(2*v)))
    check('SD-E09 stationary flux at x=2', -3*x*p-F(1,2)*4*(-x/v*p), 0)
    fine = euler(F(1),F(1,4),increments)
    coarse = euler(F(1),F(1,2),[sum(increments)])
    check('SD-E10 fine, coarse and difference', (fine[-1],coarse[-1],abs(fine[-1]-coarse[-1])), (F(13,16),1,F(3,16)))
    h = F(1,2)
    stationary = 4*h/(1-(1-h)**2)
    check('SD-E11 equilibrium and bias', (stationary,stationary-2), (F(8,3),F(2,3)))
    reference, approximate = [0,2],[1,1]
    paired = F(sum(abs(a-r) for r,a in zip(reference,approximate)),len(reference))
    weak = F(abs(sum(a*a-r*r for r,a in zip(reference,approximate))),len(reference))
    check('SD-E12 mean absolute and absolute moment errors', (paired,weak), (1,1))


if __name__ == '__main__':
    main()
