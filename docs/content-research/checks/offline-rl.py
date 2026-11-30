from fractions import Fraction as F
from itertools import product
from math import exp, isclose, log
from statistics import mean


def estimates(behavior, target, rewards, gamma):
    weights = []
    weighted_rewards = []
    discounted_rewards = []
    weight = F(1)
    for t, (mu, pi, r) in enumerate(zip(behavior, target, rewards, strict=True)):
        if mu <= 0 or mu > 1 or pi < 0 or pi > 1:
            raise ValueError(f't={t}: invalid probability or missing support')
        weight *= pi/mu
        weights.append(weight)
        discounted_rewards.append(gamma**t*r)
        weighted_rewards.append(weight*discounted_rewards[-1])
    return tuple(weights), sum(weighted_rewards), weight*sum(discounted_rewards)


gamma = F(1,2)
logs = [
    ((F(1,2),F(1,4)), (F(3,4),F(1,2)), (2,4)),
    ((F(1,2),F(3,4)), (F(1,4),F(1,2)), (0,2)),
]
main = tuple(estimates(*log_entry,gamma) for log_entry in logs)
assert main == (((F(3,2),3),9,12), ((F(1,2),F(1,3)),F(1,3),F(1,3)))
results = (mean(x[1] for x in main), mean(x[2] for x in main))
assert results == (F(14,3),F(37,6))
print('主例', main, results)

counts = (8,2,0)
policy = (F(1,2),F(1,4),F(1,4))
unsupported = sum(p for n,p in zip(counts,policy) if not n)
active = sum(p for n,p in zip(counts,policy) if n)
restricted = tuple(p/active if n else 0 for n,p in zip(counts,policy))
assert unsupported==F(1,4) and restricted==(F(2,3),F(1,3),0)
print('OR-E01', unsupported,restricted)

environment_a = {'A':2,'B':-1}
environment_b = {'A':2,'B':3}
observed = tuple(e['A'] for e in (environment_a,environment_b))
counterfactuals = tuple(e['B'] for e in (environment_a,environment_b))
assert observed == (2,2) and counterfactuals == (-1,3)
print('OR-E02', observed,counterfactuals)

candidates = (2,9)
normal_backup, constrained_backup = (1+F(9,10)*v for v in (max(candidates),candidates[0]))
assert (normal_backup,constrained_backup,normal_backup-constrained_backup) == (F(91,10),F(14,5),F(63,10))
print('OR-E03', normal_backup,constrained_backup,normal_backup-constrained_backup)

batch = ('A','A','A','B')
p_mle = F(batch.count('A'),len(batch))
def clone_loss(p):
    return -mean(log(p if a=='A' else 1-p) for a in batch)
mle, uniform = clone_loss(p_mle), clone_loss(F(1,2))
assert p_mle == F(3,4) and mle < uniform
assert isclose(mle,0.562335,abs_tol=5e-7) and isclose(uniform,0.693147,abs_tol=5e-7)
print('OR-E04', (p_mle,1-p_mle),mle,uniform)


def tv(left,right):
    return sum(abs(a-b) for a,b in zip(left,right))/2


behavior = (F(9,10),F(1,10))
candidate = (F(2,5),F(3,5))
mass_b = [F(i,10) for i in range(11)]
feasible = [(1-p,p) for p in mass_b if tv(behavior,(1-p,p))<=F(1,5)]
expect_value = lambda probs: sum(p*q for p,q in zip(probs,(1,4)))
chosen = max(feasible,key=expect_value)
assert tv(behavior,candidate) == F(1,2)
assert chosen == (F(7,10),F(3,10))
assert expect_value(chosen)==F(19,10) and expect_value(behavior)==F(13,10)
print('OR-E05', tv(behavior,candidate),chosen,expect_value(chosen),expect_value(behavior))

def conservative(a,b):
    return log(exp(a)+exp(b))-a


a,b = 0.0,log(3)
eps = 1e-5
penalty = conservative(a,b)
grad = (
    (conservative(a+eps,b)-conservative(a-eps,b))/(2*eps),
    (conservative(a,b+eps)-conservative(a,b-eps))/(2*eps),
)
assert isclose(penalty,log(4),abs_tol=1e-14)
assert all(isclose(x,y,abs_tol=1e-8) for x,y in zip(grad,(-0.75,0.75)))
print('OR-E06', penalty,grad)

try:
    estimates((F(0),),(F(1),),(1,),gamma)
except ValueError as exc:
    assert 't=0' in str(exc)
    print('OR-E07', tuple(x[0] for x in main),results,str(exc))
else:
    raise AssertionError('zero mu was accepted')

weights, returns = tuple(map(F,(1,1,4))), (2,4,5)
weighted = sum(w*g for w,g in zip(weights,returns))
is_estimate, wis = weighted/len(weights), weighted/sum(weights)
ess = sum(weights)**2/sum(w*w for w in weights)
clipped = tuple(min(w,2) for w in weights)
clipped_sum = sum(w*g for w,g in zip(clipped,returns))
clipped_wis = F(clipped_sum,sum(clipped))
assert (weighted,is_estimate,wis,ess)==(26,F(26,3),F(13,3),2)
assert (clipped_sum,sum(clipped),clipped_wis)==(16,4,4)
print('OR-E08', is_estimate,wis,ess,clipped_wis)

mu,pi = (F(1,2),F(1,2)),(F(1,4),F(3,4))
rewards, estimated = (1,4),(2,3)
direct = sum(p*r for p,r in zip(pi,estimated))
ratios = tuple(p/m for p,m in zip(pi,mu))
is_b = ratios[1]*rewards[1]
dr = tuple(direct+w*(r-est) for w,r,est in zip(ratios,rewards,estimated))
expected = sum(m*g for m,g in zip(mu,dr))
assert direct==F(11,4) and ratios==(F(1,2),F(3,2)) and is_b==6
assert dr==(F(9,4),F(17,4)) and expected==sum(p*r for p,r in zip(pi,rewards))==F(13,4)
print('OR-E09', direct,is_b,dr,expected)

terminal_q = (2,4)
expected = sum(p*q for p,q in zip(pi,terminal_q))
earlier = 1+F(4,5)*expected
maximized = 1+F(4,5)*max(terminal_q)
assert (expected,earlier,maximized)==(F(7,2),F(19,5),F(21,5))
print('OR-E10', expected,earlier,maximized)

worlds = [(F(1,2),u,u,u) for u in (0,1)]
behavior_prob_one = sum(p for p,u,a,r in worlds if a==1)
conditional_reward = sum(p*r for p,u,a,r in worlds if a==1)/behavior_prob_one
interventional = sum(p*u for p,u,a,r in worlds)
ipw = sum(p*(a/behavior_prob_one)*r for p,u,a,r in worlds)
assert (behavior_prob_one,conditional_reward,interventional,ipw) == (F(1,2),1,F(1,2),1)
assert sum(p for p,u,a,r in worlds if u==0 and a==1)==0
print('OR-E11', behavior_prob_one,conditional_reward,interventional,ipw)

paired = tuple(map(F,(-2,1,1,2)))
sample_mean = mean(paired)
bootstrap_sums = [sum(paired[i] for i in drawn) for drawn in product(range(len(paired)),repeat=len(paired))]
non_positive = sum(total<=0 for total in bootstrap_sums)
prob = F(non_positive,len(bootstrap_sums))
assert (sample_mean,non_positive,len(bootstrap_sums),prob)==(F(1,2),67,256,F(67,256))
print('OR-E12', sample_mean,non_positive,len(bootstrap_sums),prob)
