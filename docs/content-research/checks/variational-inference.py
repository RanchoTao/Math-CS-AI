"""Reproduce exact comparisons, CAVI updates, and VI gradients."""
from fractions import Fraction as F
from math import exp, inf, isclose, log


def kl(q, p):
    if any(a and not b for a,b in zip(q,p)):
        return inf
    return sum(a*log(a/b) for a,b in zip(q,p) if a)


def elbo(q, joint):
    return sum(a*log(b/a) for a,b in zip(q,joint) if a)


def softmax(log_weights):
    peak = max(log_weights)
    values = [exp(x-peak) for x in log_weights]
    norm = sum(values)
    return [v/norm for v in values]


def update(rows, other):
    return softmax([sum(q*log(w) for q,w in zip(other,row)) for row in rows])


def product(a, b):
    return [x*y for x in a for y in b]


def diff(f, x, step=1e-5):
    return (f(x+step)-f(x-step))/(2*step)


def label(n, *items):
    print(f'VI-E{n:02d}', *items)


def main():
    rows = ((F(1,10),F(1,10)),(F(1,10),F(4,10)))
    joint = [m for row in rows for m in row]
    both = [F(1,2)]*2
    a = update(rows,both)
    initial = elbo(product(both,both),joint)
    after_a = elbo(product(a,both),joint)
    assert all(isclose(v,t) for v,t in zip(a,(F(1,3),F(2,3))))
    assert [round(x,6) for x in (initial,after_a,after_a-initial)] == [-.569717,-.510826,.058892]
    print('Example', a, initial, after_a, after_a-initial)

    terms = [F(x,20) for x in (3,6,1)]
    evidence = sum(terms)
    normalized = [w/evidence for w in terms]
    assert evidence == F(1,2) and normalized == [F(3,10),F(6,10),F(1,10)]
    assert isclose(elbo(normalized,terms),log(F(1,2))) and kl(normalized,normalized) == 0
    label(1, evidence,normalized,elbo(normalized,terms),0)
    p = [F(3,5),F(2,5)]
    reverse = [kl(q,p) for q in ((1,0),(0,1))]
    forward = [kl(p,q) for q in ((1,0),(0,1))]
    assert reverse[0] < reverse[1] and forward == [inf,inf]
    assert all(isclose(a,log(b)) for a,b in zip(reverse,(F(5,3),F(5,2))))
    label(2, reverse,forward)

    matrix = product([1,3],[2,5])
    norm = sum(matrix)
    ra = [F(sum(matrix[i:i+2]),norm) for i in (0,2)]
    rb = [F(sum(matrix[i::2]),norm) for i in (0,1)]
    normalized = [F(m,norm) for m in matrix]
    assert (matrix,norm,ra,rb) == ([2,5,6,15],28,[F(1,4),F(3,4)],[F(2,7),F(5,7)])
    assert product(ra,rb) == normalized and kl(product(ra,rb),normalized) == 0
    label(3, norm,ra,rb,normalized)
    precision = ((2,1),(1,2))
    (p00,p01),(p10,p11) = precision
    determinant = p00*p11-p01*p10
    covariance = ((F(p11,determinant),F(-p01,determinant)),
                  (F(-p10,determinant),F(p00,determinant)))
    diag = (F(1,p00),F(1,p11))
    assert covariance == ((F(2,3),F(-1,3)),(F(-1,3),F(2,3))) and diag == (F(1,2),)*2
    label(4, covariance,diag,(0,0))

    b = update(list(zip(*rows)),a)
    after_b = elbo(product(a,b),joint)
    assert round(b[1],6) == .715896 and after_b > after_a
    assert isclose(after_b-after_a,kl(both,b))
    label(5, b, after_b, after_b-after_a)
    terms = [F(x,8) for x in (1,3)]
    q = [F(1,2)]*2
    score = sum(v*log(w/v)*(label_index-q[1]) for label_index,(v,w) in enumerate(zip(q,terms)))
    centered = sum(v*(log(w/v)-3)*(label_index-q[1])
                   for label_index,(v,w) in enumerate(zip(q,terms)))

    def bernoulli_elbo(logit):
        p1 = 1/(1+exp(-logit))
        return elbo((1-p1,p1),terms)

    numeric = diff(bernoulli_elbo,0)
    assert isclose(score,log(3)/4) and isclose(score,centered) and isclose(score,numeric,abs_tol=1e-8)
    label(6, score,centered,numeric)
    mu,ell = 2,log(3)

    def gaussian_objective(m,l):
        return -(m*m+exp(2*l))/2+l

    gradient = (-mu,1-exp(2*ell))
    numeric = (diff(lambda m:gaussian_objective(m,ell),mu),
               diff(lambda l:gaussian_objective(mu,l),ell))
    assert all(isclose(a,b,abs_tol=1e-8) for a,b in zip(gradient,numeric))
    assert all(isclose(a,b) for a,b in zip(gradient,(-2,-8)))
    label(7, gradient,numeric)
    def log_transformed(y):
        return y-exp(y)

    assert log_transformed(0) == -1 and isclose(diff(log_transformed,0),0,abs_tol=1e-8)
    assert all(log_transformed(0)>log_transformed(y) for y in (-2,-1,1,2))
    label(8, 0,log_transformed(0), diff(log_transformed,0))

    sample = (1,3,-2,4)
    scale = F(1000,len(sample))
    data_gradient = scale*sum(sample)
    total = data_gradient-5
    assert (scale,data_gradient,total) == (250,1500,1495)
    label(9, scale,data_gradient,total)
    targets = [F(1,5),F(4,5)]
    averaged_logit = sum(log(p/(1-p)) for p in targets)/len(targets)
    optimum = 1/(1+exp(-averaged_logit))
    errors = [kl((1-optimum,optimum),(1-p,p)) for p in targets]
    local = [kl((1-p,p),(1-p,p)) for p in targets]
    assert isclose(optimum,.5) and all(isclose(err,log(F(5,4))) for err in errors) and local == [0,0]
    label(10, optimum,errors,local)
    evidence = -10
    endpoints = [-F('10.3'),-F('11.2')]
    gaps = [evidence-val for val in endpoints]
    improvement = endpoints[0]-endpoints[1]
    assert gaps == [F('.3'),F('1.2')] and improvement == F('.9')
    label(11, gaps,improvement)
    noise = F(1,4)
    true_var = sum(m for row in covariance for m in row)+noise
    mf_var = sum(diag)+noise
    assert (true_var,mf_var,mf_var-true_var) == (F(11,12),F(5,4),F(1,3))
    label(12, true_var,mf_var,mf_var-true_var)


if __name__ == '__main__':
    main()
