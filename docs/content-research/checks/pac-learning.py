from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil, comb, exp, isclose, log


n, epsilon, delta = 5, F(1,20), F(1,50)
h_count = 2**n
raw_exponential = log(h_count/delta)/epsilon
raw_power = log(h_count/delta)/(-log(1-epsilon))
exponential_budget = ceil(raw_exponential)
power_budget = next(m for m in range(exponential_budget+1) if h_count*(1-epsilon)**m<=delta)
assert (exponential_budget,power_budget)==(148,144)
assert h_count*(1-epsilon)**(power_budget-1)>delta>=h_count*(1-epsilon)**power_budget
assert h_count*exp(-epsilon*(exponential_budget-1))>delta>=h_count*exp(-epsilon*exponential_budget)
assert isclose(raw_exponential,147.555,abs_tol=5e-4) and isclose(raw_power,143.835,abs_tol=5e-4)
print('主例',h_count,raw_exponential,exponential_budget,raw_power,power_budget,
      float(h_count*(1-epsilon)**143),float(h_count*(1-epsilon)**144))

risks = (F(3,100),F(1,5),F(1,20))
prob = (F(5,8),F(1,8),F(1,4))
success = sum(p for p,r in zip(prob,risks) if r<=F(1,20))
assert sum(prob)==1 and success==F(7,8) and 1-success==F(1,8)
print('PAC-E01',success,1-success)

no_misses = (1-F(1,4))**6
copied = 1-F(1,4)
assert (no_misses,copied)==(F(729,4096),F(3,4))
print('PAC-E02',no_misses,copied)

scenarios = ((100,F(1,10)),(200,F(1,10)),(100,F(1,20)))
thresholds = tuple(log(h/F(1,100))/eps for h,eps in scenarios)
budgets = tuple(ceil(n) for n in thresholds)
assert budgets==(93,100,185)
assert all(h*exp(-eps*(m-1))>0.01>=h*exp(-eps*m) for (h,eps),m in zip(scenarios,budgets))
print('PAC-E03',thresholds,budgets)

h_count = 8
radius = F(1,10)
risk_budget = ceil(log(2*h_count/F(1,20))/(2*radius**2))
assert risk_budget==289 and radius*2==F(1,5)
assert 2*h_count*exp(-2*(risk_budget-1)*radius**2)>0.05>=2*h_count*exp(-2*risk_budget*radius**2)
print('PAC-E04',radius,risk_budget,2*h_count*exp(-2*risk_budget*radius**2))


def threshold_patterns(n):
    return {tuple(int(x>=t) for x in range(n)) for t in range(n+1)}


assert threshold_patterns(1)=={(0,),(1,)}
assert (1,0) not in threshold_patterns(2)
assert len(threshold_patterns(5))==6
print('PAC-E05',sorted(threshold_patterns(5)))


def interval_patterns(n):
    points = range(n)
    return {tuple(int(i<=x<=j) for x in points) for i in points for j in range(i,n)}|{(0,)*n}


assert interval_patterns(2)==set(product((0,1),repeat=2))
assert (1,0,1) not in interval_patterns(3)
assert len(interval_patterns(5))==16
print('PAC-E06',len(interval_patterns(2)),len(interval_patterns(3)),len(interval_patterns(5)))


def conjunction(selected, bits):
    return int(all(bits[i] for i in selected))


dimension = 3
rows = tuple(tuple(int(i!=j) for i in range(dimension)) for j in range(dimension))
literal_masks = list(product((0,1),repeat=dimension))
signatures = {
    tuple(conjunction([i for i,flag in enumerate(mask) if flag],bits) for bits in rows)
    for mask in literal_masks
}
assert rows==((0,1,1),(1,0,1),(1,1,0))
assert len(signatures)==2**dimension and signatures==set(literal_masks)
assert tuple(conjunction((1,),r) for r in rows)==(1,0,1)
print('PAC-E07',rows,sorted(signatures))


def fit_conjunction(examples,n):
    selected = set(range(n))
    for bits,label in examples:
        if len(bits)!=n or any(b not in (0,1) for b in bits) or label not in (0,1):
            raise ValueError('input must be a correctly sized binary example')
        if label==1:
            selected.intersection_update(i for i,b in enumerate(bits) if b)
    if any(conjunction(selected,bits)!=label for bits,label in examples):
        raise ValueError('inconsistent monotone conjunction data')
    return tuple(sorted(selected))


def bits(text):
    return tuple(map(int,text))


examples = [(bits(s),y) for s,y in [('1101',1),('0111',1),('1111',1),('0100',0),('1011',0)]]
selected = fit_conjunction(examples,4)
test_outputs = tuple(conjunction(selected,bits(s)) for s in ('0101','1110'))
assert tuple(i+1 for i in selected)==(2,4) and test_outputs==(1,0)
assert all(conjunction(selected,x)==y for x,y in examples)
print('PAC-E08', tuple(i+1 for i in selected),test_outputs)

truth = (0,1)
models = ((0,0),(1,1),(0,1))
risks = tuple(F(sum(a!=b for a,b in zip(truth,m)),len(truth)) for m in models)
assert risks==(F(1,2),F(1,2),0)
print('PAC-E09',risks)

patterns = sum(comb(10,k) for k in range(3))
all_patterns = 2**10
assert (patterns,all_patterns)==(56,1024)
print('PAC-E10',patterns,all_patterns)

size,m = 10,3
all_samples = tuple(product(range(size),repeat=m))
unseen_count = sum(size-len(set(draw)) for draw in all_samples)
mean_risk = F(unseen_count,2*size*len(all_samples))
assert mean_risk==F(1,2)*F(9,10)**3==F(729,2000)
print('PAC-E11',len(all_samples),unseen_count,mean_risk,float(mean_risk))

domain = tuple(range(4))
targets = tuple(x>=2 for x in domain)
threshold_risks = tuple(F(sum((x>=h)!=targets[x] for x in domain),len(domain)) for h in range(5))
assert threshold_risks[:3]==(F(1,2),F(1,4),0)
for m in (4,8):
    distribution = Counter()
    for draw in product(domain,repeat=m):
        smallest = next(h for h in range(5) if all((x>=h)==targets[x] for x in draw))
        distribution[threshold_risks[smallest]]+=1
    n_fail = sum(count for risk,count in distribution.items() if risk>F(1,5))
    prob = F(n_fail,len(domain)**m)
    assert prob==F(3,4)**m=={4:F(81,256),8:F(6561,65536)}[m]
    print('PAC-E12',m,dict(sorted(distribution.items())),prob)
