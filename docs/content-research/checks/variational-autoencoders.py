"""Reproduce VAE example, objectives, and finite-difference gradients."""
from fractions import Fraction as F
from math import exp, isclose, log, pi, prod


def log_normal(x, mean, var):
    return -(x-mean)**2/(2*var)-log(2*pi*var)/2


def normal_kl(means, variances):
    return sum(v+m*m-1-log(v) for m,v in zip(means,variances))/2


def discrete_kl(q, p):
    return sum(float(a)*log(a/b) for a,b in zip(q,p) if a)


def gaussian_elbo(x, mean, var):
    expected_log_likelihood = log_normal(x,mean,1)-var/2
    penalty = normal_kl((mean,), (var,))
    return expected_log_likelihood, penalty, expected_log_likelihood-penalty


def sample(mu, log_variance, eps):
    return mu+exp(log_variance/2)*eps


def label(n, *items):
    print(f'VA-E{n:02d}', *items)


def main():
    x, prior_precision, obs_precision = 2, 1, 1
    var = F(1, prior_precision+obs_precision)
    mean = var*x*obs_precision
    expected, penalty, lower = gaussian_elbo(x, mean, var)
    evidence = log_normal(x,0,2)
    assert (mean,var) == (1,F(1,2))
    assert isclose(expected,-F(3,4)-log(2*pi)/2)
    assert isclose(penalty,F(1,4)+log(2)/2)
    assert round(lower,6) == -2.265512 and isclose(lower,evidence)
    print('Example', (mean,var), expected, penalty, lower, evidence, evidence-lower)

    weights = [F(3,4),F(1,4)]
    conditional = [F(1,5),F(4,5)]
    joint = [p*y for p,y in zip(weights,conditional)]
    marginal = sum(joint)
    posterior = [p/marginal for p in joint]
    q = [F(1,2),F(1,2)]
    elbo = sum(w*log(j/w) for w,j in zip(q,joint))
    gap = log(marginal)-elbo
    assert joint == [F(3,20),F(1,5)] and marginal == F(7,20)
    assert posterior == [F(3,7),F(4,7)] and isclose(elbo,log(F(3,25))/2)
    assert isclose(gap,discrete_kl(q,posterior)) and round(gap,6) == .010310
    label(1, joint, marginal, posterior, elbo, gap)
    probabilities = [F('.8'),F('.3')]
    x = (1,0)
    likelihood = prod(p if y else 1-p for y,p in zip(x,probabilities))
    gaussian_nll = -log_normal(3,1,4)
    assert likelihood == F('.56') and isclose(gaussian_nll,F(1,2)+log(8*pi)/2)
    label(2, likelihood, -log(likelihood), gaussian_nll)
    kl = normal_kl((1,-2),(4,F(1,4)))
    assert isclose(kl,F(29,8))
    label(3, kl)

    mu, ell, eps = 1, log(4), -F(1,2)
    z = sample(mu,ell,eps)
    dz = (1, exp(ell/2)*eps/2)
    derivative = tuple((z-3)*a+b for a,b in zip(dz,(mu,(exp(ell)-1)/2)))

    def objective(m, l):
        return (sample(m,l,eps)-3)**2/2+normal_kl((m,),(exp(l),))

    h = 1e-5
    numeric = ((objective(mu+h,ell)-objective(mu-h,ell))/(2*h),
               (objective(mu,ell+h)-objective(mu,ell-h))/(2*h))
    assert z == 0 and dz == (1,-F(1,2)) and derivative == (-2,3)
    assert all(isclose(a,b,abs_tol=1e-8) for a,b in zip(derivative,numeric))
    label(4, z, dz, derivative, numeric)
    zs = [F(sample(1,log(4),e)) for e in (-1,0,1)]
    losses = [(1-value)**2/2 for value in zs]
    exact = (F(1-1)**2+4)/2
    assert zs == [-1,1,3] and losses == [2,0,2]
    assert sum(losses)/len(losses) == F(4,3) and exact == 2
    label(5, zs, losses, sum(losses)/len(losses), exact)
    totals = [r+k for r,k in zip((2,6),(F(1,2),F(3,2)))]
    assert totals == [F(5,2),F(15,2)] and sum(totals)/len(totals) == 5
    double = totals*2
    assert sum(double)/len(double) == 5
    label(6, totals, sum(totals)/len(totals), sum(double)/len(double))
    zs = [sample(m,l,F(1,2)) for m,l in ((-1,log(4)),(0,0))]
    decoder = [2*z+1 for z in zs]
    assert zs == [0,F(1,2)] and decoder == [1,2]
    label(7, zs, decoder)
    uniform = [F(1,2)]*2
    penalty = discrete_kl(uniform,uniform)
    losses = [-log(1/2)+penalty for _ in (0,1)]
    assert penalty == 0 and isclose(sum(losses),2*log(2))
    label(8, penalty, sum(losses)/len(losses), sum(losses))
    conditionals = [(1,0),(0,1)]
    aggregate = [F(sum(col),2) for col in zip(*conditionals)]
    cond_kl = sum(discrete_kl(c,uniform) for c in conditionals)/2
    agg_kl = discrete_kl(aggregate,uniform)
    mutual = sum(-p*log(p) for p in uniform)
    assert aggregate == uniform and isclose(cond_kl,log(2))
    assert agg_kl == 0 and isclose(cond_kl-agg_kl,mutual)
    label(9, aggregate, cond_kl, agg_kl, mutual)
    a,b = (-2,1),(2,3)
    path = [tuple((1-t)*u+t*v for u,v in zip(a,b)) for t in (0,F(1,4),F(1,2),1)]
    outputs = [2*u-v for u,v in path]
    assert path == [(-2,1),(-1,F(3,2)),(0,2),(2,3)]
    assert outputs == [-5,-F(7,2),-2,1]
    label(10, path, outputs)
    rates = [(F('.02'),F('.04'),F('.40')),(F('.15'),F('.12'),F('.30'))]
    counts = [sum(v>F('.1') for v in group) for group in rates]
    rate_totals = [sum(group) for group in rates]
    assert counts == [1,3] and rate_totals == [F('.46'),F('.57')]
    label(11, counts, rate_totals)
    expected, penalty, lower = gaussian_elbo(2,0,1)
    gap = evidence-lower
    assert penalty == 0 and isclose(expected,-F(5,2)-log(2*pi)/2)
    assert isclose(gap,F(3,2)-log(2)/2) and round(gap,6) == 1.153426
    displacement = (0-mean)**2/var
    ratio = 1/var
    posterior_kl = (ratio+displacement-1-log(ratio))/2
    assert isclose(gap,posterior_kl)
    label(12, lower, evidence, gap, posterior_kl)


if __name__ == '__main__':
    main()
