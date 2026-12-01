from fractions import Fraction as F
from math import exp, isclose, log, sqrt


def exact_hedge(losses, initial=None):
    weights = [F(1)]*len(losses[0]) if initial is None else list(initial)
    trace = []
    for row in losses:
        p = tuple(w/sum(weights) for w in weights)
        trace.append((p,sum(q*ell for q,ell in zip(p,row))))
        weights = [w*F(1,2)**ell for w,ell in zip(weights,row)]
    return trace, tuple(weights)


def floating_hedge(losses, eta):
    scores = [0.0]*len(losses[0])
    trace = []
    for row in losses:
        maximum = max(scores)
        weights = [exp(s-maximum) for s in scores]
        p = [w/sum(weights) for w in weights]
        trace.append((p,sum(q*ell for q,ell in zip(p,row))))
        scores = [s-eta*ell for s,ell in zip(scores,row)]
    return trace


losses = ((1,0),(0,1),(0,1),(1,0))
trace, weights = exact_hedge(losses)
distributions = tuple(p for p,_ in trace)
costs = tuple(c for _,c in trace)
expert = tuple(sum(col) for col in zip(*losses))
total = sum(costs)
regret = total-min(expert)
assert distributions == ((F(1,2),F(1,2)),(F(1,3),F(2,3)),(F(1,2),F(1,2)),(F(2,3),F(1,3)))
assert costs == (F(1,2),F(2,3),F(1,2),F(2,3))
assert (weights,total,expert,regret)==((F(1,4),F(1,4)),F(7,3),(2,2),F(1,3))
print('主例',trace,weights,total,regret)

data = ((0,1,F(1,2)),(1,0,F(1,2)),(1,1,0))
expert = tuple(sum(col) for col in zip(*data))
round_cost = tuple(F(sum(row),len(row)) for row in data)
total_cost = sum(round_cost)
dynamic = sum(min(row) for row in data)
assert round_cost==(F(1,2),F(1,2),F(2,3)) and expert==(2,2,1)
assert (total_cost,total_cost-min(expert),dynamic)==(F(5,3),F(2,3),0)
print('OL-E01',round_cost,expert,total_cost,total_cost-min(expert),dynamic)

sequence = ((1,0),(0,1))*4
past = [0,0]
ftl = []
for row in sequence:
    leader = min(range(len(past)),key=past.__getitem__)
    ftl.append((leader,row[leader]))
    past = [old+loss for old,loss in zip(past,row)]
ftl_total = sum(loss for _,loss in ftl)
assert [i for i,_ in ftl]==[0,1]*4
assert ftl_total==8 and past==[4,4] and ftl_total-min(past)==4
print('OL-E02',ftl,ftl_total,ftl_total-min(past))

n, rounds = 4,200
chosen = sqrt(2*log(n)/rounds)
bound = lambda eta:log(n)/eta+eta*rounds/2
chosen_bound = bound(chosen)
fixed_bound = bound(0.2)
assert isclose(chosen,0.117741,abs_tol=5e-7)
assert isclose(chosen_bound,23.5482,abs_tol=5e-5)
assert isclose(fixed_bound,26.9315,abs_tol=5e-5)
assert isclose(chosen_bound,sqrt(2*rounds*log(n))) and chosen_bound<fixed_bound
print('OL-E03',chosen,chosen_bound,fixed_bound)

single,new_weights = exact_hedge(((1,0),),(F(1),F(3)))
expected_loss = single[0][1]
ratio = F(sum(new_weights),4)
chord = 1-(1-F(1,2))*expected_loss
assert (expected_loss,new_weights,ratio,chord)==(F(1,4),(F(1,2),3),F(7,8),F(7,8))
print('OL-E04',expected_loss,new_weights,ratio,chord)

approx = floating_hedge(losses,log(2))
for exact, numerical in zip(trace,approx):
    e_p,e_loss=exact
    n_p,n_loss=numerical
    assert sum(e_p)==1 and isclose(sum(n_p),1)
    assert all(isclose(a,b) for a,b in zip(n_p,e_p)) and isclose(n_loss,e_loss)
uniform_shift_test, _ = exact_hedge(((1,1),(0,0)),(F(1),F(3)))
assert uniform_shift_test[0][0]==uniform_shift_test[1][0]==(F(1,4),F(3,4))
print('OL-E05',approx,F(7,3),F(1,3),'相同损失的归一概率不变')

eta, x = F(3,4),F(0)
queries, actual_losses = [],[]
slopes = (2,-1,-2)
for g in slopes:
    queries.append(x)
    actual_losses.append(x*g)
    x = min(1,max(-1,x-eta*g))
total = sum(actual_losses)
best = min(sum(slopes)*u for u in (-1,1))
assert (queries,actual_losses,x)==([0,-1,F(-1,4)],[0,1,F(1,2)],1)
assert (total,best,total-best)==(F(3,2),-1,F(5,2))
print('OL-E06',queries,actual_losses,x,total,best,total-best)

d,g,t = 2,3,25
step = F(d,g*5)
terms = lambda h:(F(d*d,2)/h,h*t*g*g/2)
assert step==F(2,15) and terms(step)==(15,15)
assert sum(terms(F(1,10)))==F(125,4)
print('OL-E07',step,terms(step),sum(terms(step)),sum(terms(F(1,10))))

prob = (F(1,4),F(3,4))
loss = (1,F(1,2))
outcomes = tuple(ell/p for ell,p in zip(loss,prob))
expected = tuple(p*v for p,v in zip(prob,outcomes))
second = tuple(p*v*v for p,v in zip(prob,outcomes))
var = tuple(s-e*e for s,e in zip(second,expected))
assert outcomes==(4,F(2,3)) and expected==loss
assert second==(4,F(1,3)) and var==(3,F(1,12))
print('OL-E08',outcomes,expected,second,var)


def explore(weights,gamma):
    return tuple((1-gamma)*w/sum(weights)+gamma/len(weights) for w in weights)


gamma = F(1,5)
sample_probs = explore((F(3), F(1)), gamma)
estimated_loss = F(3,5)/sample_probs[1]
next_weights = (F(3),F(1,2)**(estimated_loss/2))
next_probs = explore(tuple(F(w) for w in next_weights),gamma)
assert sample_probs==(F(7,10),F(3,10)) and estimated_loss==2
assert next_weights==(3,F(1,2)) and next_probs==(F(11,14),F(3,14))
print('OL-E09',sample_probs,estimated_loss,next_weights,next_probs)

counts = (4,16)
means = (0.55,0.60)
ucb = tuple(m+sqrt(2*log(sum(counts))/q) for m,q in zip(means,counts))
assert isclose(ucb[0],1.774,abs_tol=5e-4) and isclose(ucb[1],1.212,abs_tol=5e-4)
assert ucb[0]>ucb[1]
print('OL-E10',ucb,'A')

means = (F(8,10),F(5,10),F(4,10))
gaps = tuple(max(means)-value for value in means)
count = (0,3,2)
pseudo = sum(n*gap for n,gap in zip(count,gaps))
assert gaps==(0,F(3,10),F(4,10)) and pseudo==F(17,10)
print('OL-E11',gaps,count,pseudo)

switch = ((0,1),)*4+((1,0),)*4
trace,_ = exact_hedge(switch)
cost = tuple(v for _,v in trace)
total = sum(cost)
best_fixed = min(sum(col) for col in zip(*switch))
best_split = sum(min(sum(col) for col in zip(*block)) for block in (switch[:4],switch[4:]))
assert cost==(F(1,2),F(1,3),F(1,5),F(1,9),F(16,17),F(8,9),F(4,5),F(2,3))
assert (total,best_fixed,total-best_fixed,best_split,total-best_split)==(F(151,34),4,F(15,34),0,F(151,34))
print('OL-E12',cost,total,best_fixed,total-best_fixed,best_split,total-best_split)
