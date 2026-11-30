"""Recompute examples with analytic reference solutions and small numerical benchmarks."""
from cmath import exp as complex_exp
from fractions import Fraction as F
from math import e, exp, isclose, log, pi, sin, cos, sqrt


def mse(values):
    values = tuple(values)
    return F(sum(value*value for value in values), len(values))


def label(num, *values):
    print(f'SML-E{num:02d}', *values)


def mode(t, x, rate):
    value = exp(-rate*t)*sin(pi*x)
    return value, -rate*value, -pi*pi*value


def euler(kappa, steps, end=F(1, 2)):
    step = end/steps
    state = [F(3)]
    for _ in range(steps):
        state.append(state[-1]-step*kappa*state[-1])
    return state


def loss(kappa):
    return (euler(kappa, 2)[-1]-F(1, 2))**2/2


def main():
    kappa, t = 1/pi**2, log(2)
    val, ut, uxx = mode(t, F(1, 6), 1)
    bad_val, bad_ut, bad_xx = mode(t, F(1, 6), 2)
    assert isclose(val, 0.25) and isclose(ut, -0.25) and isclose(kappa*uxx, -0.25)
    assert isclose(ut-kappa*uxx, 0, abs_tol=1e-12)
    assert isclose(bad_val, 0.125) and isclose(bad_ut-kappa*bad_xx, -0.125)
    print('Example', val, ut, kappa*uxx, ut-kappa*uxx, bad_ut-kappa*bad_xx)

    vals = [mode(t, x, 2) for x in (0, F(1, 2), 1)]
    assert isclose(vals[0][0], 0) and isclose(vals[-1][0], 0, abs_tol=1e-12)
    assert isclose(mode(0, F(1, 2), 2)[0], 1)
    val, ut, uxx = vals[1]
    assert isclose(val, 0.25) and isclose(ut-kappa*uxx, -0.25)
    label(1, val, ut-kappa*uxx)

    def hard(s, x):
        return s*x*(1-x)

    t2, x2 = F(1, 5), F(1, 2)
    h = F(1, 100)
    dt = (hard(t2+h, x2)-hard(t2-h, x2))/(2*h)
    dxx = (hard(t2, x2+h)+hard(t2, x2-h)-2*hard(t2, x2))/h**2
    assert hard(0, x2) == hard(t2, 0) == hard(t2, 1) == 0
    assert dxx == -2*t2 and dt-F(1, 10)*dxx == F(29, 100)
    label(2, dt, dxx, dt-F(1, 10)*dxx)

    errors = [(1, -2), (F(1, 2), 0), (0, -F(1, 2))]
    pieces = list(map(mse, errors))
    value = sum(w*v for w, v in zip((1, 4, 2), pieces))
    assert pieces == [F(5, 2), F(1, 8), F(1, 8)] and value == F(13, 4)
    label(3, pieces, value)

    def trial_loss(a):
        return mse((a, a/2))+(a-1)**2

    coef = mse((1, F(1, 2)))
    optimum = 1/(1+coef)
    assert coef == F(5, 8) and optimum == F(8, 13) and trial_loss(optimum) == F(5, 13)
    for a in (F(-1), F(0), F(1), F(7, 5)):
        assert trial_loss(a)-trial_loss(optimum) == (1+coef)*(a-optimum)**2
    label(4, coef, optimum, trial_loss(optimum))

    initial, observed, elapsed = 2, F(1, 2), 2
    gamma = -log(observed/initial)/(pi**2*elapsed)
    assert isclose(gamma, log(2)/pi**2)
    assert isclose(initial*exp(-gamma*pi*pi*elapsed), observed)
    assert all(isclose(sin(pi*x)*exp(-g*pi*pi*elapsed), 0, abs_tol=1e-12)
               for g in (0.1, 0.3) for x in (0, 1))
    label(5, observed/initial, gamma)

    steps, parameter, step = 2, F(2), F(1, 4)
    state = euler(parameter, steps)
    adjoint = state[-1]-F(1, 2)
    contributions = []
    for previous in reversed(state[:-1]):
        contributions.append(-step*previous*adjoint)
        adjoint *= 1-step*parameter
    gradient = sum(contributions)
    h = F(1, 1000)
    numerical = (loss(parameter+h)-loss(parameter-h))/(2*h)
    assert state == [3, F(3, 2), F(3, 4)] and loss(parameter) == F(1, 32)
    assert contributions == [-F(3, 32)]*2 and gradient == -F(3, 16)
    assert gradient/(state[-1]-F(1,2)) == -F(3, 4)
    assert abs(numerical-gradient) < F(1, 10**6)
    label(6, state, loss(parameter), contributions, gradient, float(numerical))

    continuous = 3/e, -3/(2*e)
    results = []
    for n in (2, 4):
        h = F(1, 2*n)
        factor = 1-parameter*h
        sensitivity = F(0)
        trajectory = euler(parameter, n)
        for previous in trajectory[:-1]:
            sensitivity = factor*sensitivity-h*previous
        results.append((trajectory[-1], sensitivity))
    assert results == [(F(3, 4), -F(3, 4)), (F(243, 256), -F(81, 128))]
    assert all(abs(v-c) < abs(u-c) for u, v, c in zip(results[0], results[1], continuous))
    label(7, results, continuous)

    dx = F(1, 10)
    state = tuple((-1)**i for i in range(8))
    for dt, expected_factor in [(F('0.08'), -F(3, 5)), (F('0.12'), -F(7, 5))]:
        ratio = F(1, 20)*dt/dx**2
        stepped = tuple((1-2*ratio)*u+ratio*(state[i-1]+state[(i+1) % len(state)])
                        for i, u in enumerate(state))
        assert tuple(v/u for u, v in zip(state, stepped)) == (expected_factor,)*8
        assert abs(expected_factor) == abs(1-4*ratio)
        label(8, ratio, expected_factor)

    initial_coeffs = (2, -1)
    coeffs = tuple(a*exp(-k*k*t) for k, a in enumerate(initial_coeffs, start=1))
    field = sum(a*sin(k*pi/4) for k, a in enumerate(coeffs, start=1))
    assert all(isclose(a, b) for a, b in zip(coeffs, (1, -1/16))) and isclose(field, sqrt(2)/2-1/16)
    label(9, coeffs, field)

    n = 8
    values = [1+2*cos(2*pi*j/n)+0.5*cos(6*pi*j/n) for j in range(n)]
    dft = [sum(u*complex_exp(-2j*pi*k*j/n) for j, u in enumerate(values))/n for k in range(n)]
    low = [dft[k] if min(k, n-k) <= 1 else 0j for k in range(n)]
    projected = [sum(a*complex_exp(2j*pi*k*j/n) for k, a in enumerate(low)) for j in range(n)]
    original_energy = sum(u*u for u in values)/n
    residual_energy = sum(abs(u-v)**2 for u, v in zip(values, projected))/n
    assert isclose(original_energy, 25/8) and isclose(residual_energy, 1/8)
    assert isclose(residual_energy/original_energy, 1/25) and isclose(sqrt(residual_energy), sqrt(2)/4)
    label(10, original_energy, residual_energy/original_energy, sqrt(residual_energy))

    pairs = [((3, 4), (F('2.7'), F('4.4'))), ((0, 0), (F('0.1'), 0))]
    errors = []
    for ref, estimate in pairs:
        absolute = sqrt(sum((u-v)**2 for u, v in zip(ref, estimate)))
        denominator = sqrt(sum(u*u for u in ref))
        errors.append((absolute, absolute/denominator if denominator else None))
    assert errors == [(0.5, 0.1), (0.1, None)]
    label(11, errors)

    def times(n):
        return 2*n, 90+F(1, 5)*n

    threshold = next(n for n in range(1, 101) if times(n)[1] < times(n)[0])
    assert threshold == 51 and times(50) == (100, 100)
    label(12, threshold, times(50), times(51))


if __name__ == '__main__':
    main()
