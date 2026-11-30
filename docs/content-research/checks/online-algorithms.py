from collections import OrderedDict
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product


def rent_buy(day, purchase, rate, price):
    return day*rate if day < purchase else (purchase-1)*rate+price


def optimum(day, rate, price):
    return min(day*rate,price)


def worst(purchase, rate, price, end):
    return max(F(rent_buy(d,purchase,rate,price),optimum(d,rate,price)) for d in range(1,end+1))


rows = [
    (d,rent_buy(d,7,1,7),optimum(d,1,7),F(rent_buy(d,7,1,7),optimum(d,1,7)))
    for d in (3,7,11)
]
assert rows==[(3,3,3,1),(7,13,7,F(13,7)),(11,13,7,F(13,7))]
assert (worst(5,1,7,20),worst(9,1,7,20))==(F(11,5),F(15,7))
assert F(rent_buy(8,9,1,7),optimum(8,1,7))==F(8,7)
print('主例',rows,worst(5,1,7,20),worst(9,1,7,20))

ratios = tuple(worst(k,2,9,30) for k in (3,4,5,6))
assert ratios==(F(13,6),F(15,8),F(17,9),F(19,9))
assert min((worst(k,2,9,30),k) for k in range(1,30))==(F(15,8),4)
print('OA-E01', ratios,'阈值 4')

worsts = [(k,worst(k,1,8,20)) for k in range(1,13)]
best_ratio = min(ratio for _,ratio in worsts)
best_days = [k for k,ratio in worsts if ratio==best_ratio]
achievers = [d for d in range(1,21) if F(rent_buy(d,8,1,8),optimum(d,1,8))==best_ratio]
assert best_ratio==F(15,8) and best_days==[8] and achievers==list(range(8,21))
assert all(worst(k,1,8,20)==worst(k,1,8,100) for k in range(1,13))
print('OA-E02', best_ratio,best_days,achievers)

random_costs = [F(sum(rent_buy(d,k,1,4) for k in (3,4)),2) for d in range(1,20)]
random_ratios = [cost/optimum(d,1,4) for d,cost in enumerate(random_costs,1)]
assert random_costs[:4]==[1,2,F(9,2),F(13,2)]
assert random_costs[3:]==[F(13,2)]*(len(random_costs)-3)
assert random_ratios[:4]==[1,1,F(3,2),F(13,8)]
assert max(random_ratios)==F(13,8)<worst(4,1,4,20)==F(7,4)
print('OA-E03',random_costs[:4],random_ratios[:4],worst(4,1,4,20))


def loads(jobs, assignment, m):
    load = [0]*m
    for j,machine in zip(jobs,assignment):
        load[machine] += j
    return tuple(load)


def list_schedule(jobs,m):
    load=[0]*m
    trace=[]
    for job in jobs:
        machine=min(range(m),key=load.__getitem__)
        load[machine]+=job
        trace.append(tuple(load))
    return trace


def optimum_makespan(jobs,m):
    return min(max(loads(jobs,assignment,m)) for assignment in product(range(m),repeat=len(jobs)))


jobs = (2,2,2,3,3,3,6)
schedule = list_schedule(jobs,3)
assert schedule[-2:]==[(5,5,5),(11,5,5)]
assert loads(jobs,(1,1,2,1,2,2,0),3)==(6,7,8)
least = optimum_makespan(jobs,3)
assert least==8 and sum(jobs)==21 and sum(jobs[:-1])==15 and 2*7==14
assert F(max(schedule[-1]),least)==F(11,8)
print('OA-E04',schedule[-2:],least,F(11,8))

jobs = (1,1,1,1,1,1,3)
schedule = list_schedule(jobs,3)
least = optimum_makespan(jobs,3)
ratio = F(max(schedule[-1]),least)
assert schedule[-2:]==[(2,2,2),(5,2,2)]
assert least==3 and ratio==2-F(1,3)==F(5,3)
print('OA-E05',schedule[-2:],least,ratio)


def cache_trace(sequence,k,optimal):
    cache=OrderedDict()
    faults=[]
    for t,page in enumerate(sequence):
        if page in cache:
            if not optimal:
                cache.move_to_end(page)
            continue
        faults.append(t+1)
        if len(cache)==k:
            if optimal:
                future=sequence[t+1:]
                evict=max(cache,key=lambda old: future.index(old) if old in future else len(future))
                del cache[evict]
            else:
                cache.popitem(last=False)
        cache[page]=None
    return tuple(faults)


trace = 'ABCABAC'
lru = cache_trace(trace,2,False)
min_faults = cache_trace(trace,2,True)
assert lru==(1,2,3,4,5,7) and min_faults==(1,2,3,5,7)
print('OA-E06',lru,min_faults)


def phases(sequence,k):
    current=[]
    seen=set()
    out=[]
    for p in sequence:
        if p not in seen and len(seen)==k:
            out.append(''.join(current))
            current,seen=[],set()
        current.append(p)
        seen.add(p)
    if current:
        out.append(''.join(current))
    return out


trace = 'ABACBCA'
partition = tuple(phases(trace,2))
assert partition==('ABA','CBC','A')
assert all(len(set(a+b))>2 for a,b in zip(partition,partition[1:]))
print('OA-E07',partition)

for n in range(3,61):
    trace=('ABC'*20)[:n]
    lru=len(cache_trace(trace,2,False))
    min_faults=len(cache_trace(trace,2,True))
    assert lru==n and min_faults==2+(n-1)//2
    if n in (9,18):
        assert min_faults=={9:6,18:10}[n]
        print('OA-E08',n,lru,min_faults,F(lru,min_faults))


def match(arrivals,priority):
    used=set()
    result=[]
    for neighbors in arrivals:
        for right in priority:
            if right in neighbors and right not in used:
                used.add(right)
                result.append(right)
                break
    return result


edges = ({'A','B'},{'A'})
greedy = match(edges,'AB')
offline = ('B','A')
assert len(greedy)==1 and len(set(offline))==2
assert all(v in adjacent for v,adjacent in zip(offline,edges))
print('OA-E09', greedy,offline,F(len(greedy),len(offline)))

ranked = [len(match(edges,order)) for order in permutations('AB')]
expected = F(sum(ranked),len(ranked))
assert ranked==[1,2] and expected==F(3,2) and expected/2==F(3,4)
print('OA-E10',ranked,expected,expected/2)

loss = ((1,0),(1,0),(0,1),(0,1))
fixed = tuple(sum(col) for col in zip(*loss))
total = [sum(x[a] for a,x in zip(acts,loss)) for acts in ((0,0,1,1),(1,1,0,0))]
regrets = [a-min(fixed) for a in total]
per_round = sum(min(x) for x in loss)
assert fixed==(2,2) and total==[4,0] and regrets==[2,-2] and per_round==0
print('OA-E11',fixed,total,regrets,per_round)


def optimum_faults(sequence,k):
    @lru_cache(None)
    def solve(t,cache):
        if t==len(sequence):
            return 0
        page=sequence[t]
        if page in cache:
            return solve(t+1,cache)
        if len(cache)<k:
            return 1+solve(t+1,cache|{page})
        return 1+min(solve(t+1,(cache-{victim})|{page}) for victim in cache)
    return solve(0,frozenset())


scores = {}
for letters in product('ABC',repeat=6):
    trace=''.join(letters)
    offline=len(cache_trace(trace,2,True))
    assert offline==optimum_faults(trace,2)
    scores[trace] = F(len(cache_trace(trace,2,False)),offline)
worst_score=max(scores.values())
witnesses=[t for t,s in scores.items() if s==worst_score]
assert len(scores)==729 and worst_score==F(3,2) and len(witnesses)==6 and 'ABCABC' in witnesses
assert len(cache_trace('ABCABC',2,False))==6 and optimum_faults('ABCABC',2)==4
print('OA-E12',len(scores),worst_score,witnesses)
