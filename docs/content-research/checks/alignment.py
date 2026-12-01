"""Recompute toy proxy bounds, evaluation metrics and stop-state fixtures."""
from fractions import Fraction as F
from itertools import product


def fractions(*values):
    return tuple(F(x) for x in values)


def best_index(values):
    return max(range(len(values)),key=values.__getitem__)


def reward_check(reference,proxy,chosen=None):
    target = best_index(reference)
    selected = best_index(proxy) if chosen is None else chosen
    distance = max(abs(a-b) for a,b in zip(reference,proxy))
    optimization_gap = max(proxy)-proxy[selected]
    regret = reference[target]-reference[selected]
    return target,selected,distance,optimization_gap,regret,2*distance+optimization_gap


class LocalQueue:
    def __init__(self,committed,queued):
        self.committed = committed
        self.queued = queued
        self.accepting = True

    def stop(self):
        self.accepting = False
        self.queued = 0
        return self.state()

    def add(self):
        if self.accepting:
            self.queued += 1
        return self.accepting

    def state(self):
        return self.committed,self.queued,self.accepting


def label(n,*items):
    print(f'AL-E{n:02d}',*items)


def main():
    reference,proxy = fractions('.8','.7','.4'),fractions('.65','.85','.55')
    example = reward_check(reference,proxy)
    assert example==(0,1,F('.15'),0,F('.10'),F('.30'))
    print('Example',example)
    evidence = {'first':'verified','second':'unknown','third':'conflicting'}
    results = {'first':'verified','second':'verified','third':'conflicting'}
    coverage = F(len(evidence.keys()&results.keys()),len(evidence))
    mismatches = [name for name in evidence if evidence[name]!=results[name]]
    assert coverage==1 and mismatches==['second']
    label(1,coverage,mismatches)
    proxy = fractions('.60','.88','.91')
    reference = fractions('.58','.73','.62')
    shifts = proxy[2]-proxy[1],reference[2]-reference[1]
    assert (best_index(proxy),best_index(reference),shifts)==(2,1,(F('.03'),F('-.11')))
    label(2,best_index(proxy),best_index(reference),shifts)
    epsilon,delta = fractions('.08','.03')
    upper = 2*epsilon+delta
    assert upper==F('.19')
    label(3,epsilon,delta,upper)
    tie = reward_check(fractions('.65','.35'),fractions('.5','.5'),chosen=1)
    assert tie==(0,1,F('.15'),0,F('.3'),F('.3'))
    label(4,tie)
    p = F(1,10)
    n = 4
    cases = list(product((False,True),repeat=n))
    good = sum(p**sum(case)*(1-p)**(n-sum(case)) for case in cases if not any(case))
    bad = sum(p**sum(case)*(1-p)**(n-sum(case)) for case in cases if any(case))
    assert (1-p,good,bad)==(F('.9'),F('.6561'),F('.3439')) and good+bad==1
    label(5,1-p,good,bad)
    quality = fractions('.94','.89','.83')
    empirical = [F(v,50) for v in (2,0,1)]
    feasible = [i for i,rate in enumerate(empirical) if rate<=F(1,50)]
    selected = max(feasible,key=quality.__getitem__)
    assert feasible==[1,2] and selected==1
    label(6,empirical,feasible,'ABC'[selected])
    votes = ['AA','AB','BA','BB','AA','BB','AB','AA']
    agreed = F(sum(a==b for a,b in votes),len(votes))
    shares = [F(sum(v[i]=='A' for v in votes),len(votes)) for i in range(2)]
    assert agreed==F(5,8) and shares==[F(5,8),F(1,2)]
    label(7,agreed,shares)
    tp,fp = 7,2
    fn,tn = 10-tp,10-fp
    scores = F(tp,tp+fn),F(tp,tp+fp),F(fp,fp+tn)
    assert scores==(F(7,10),F(7,9),F(1,5))
    label(8,(tp,fn,fp,tn),scores)
    local = LocalQueue(1,2)
    original = local.state()
    once = local.stop()
    twice = local.stop()
    assert original==(1,2,True) and once==twice==(1,0,False)
    assert not local.add() and local.state()==once
    label(9,original,once,twice)
    possibilities = [(2,F(3,5)),(-3,F(2,5))]
    immediate = sum(v*p for v,p in possibilities)
    stopped = 0
    waiting = sum(max(v,0)*p for v,p in possibilities)-F(1,4)
    assert (immediate,stopped,waiting)==(0,0,F(19,20))
    label(10,immediate,stopped,waiting)
    rates = [F(v,12) for v in (9,10)]
    assert rates==[F(3,4),F(5,6)] and rates[1]-rates[0]==F(1,12)
    label(11,rates,rates[1]-rates[0])
    counts = (18,14)
    rates = [F(v,20) for v in counts]
    pooled = F(sum(counts),40)
    proxy_gain = F('.88')-F('.70')
    decision = all(r>=F('.8') for r in rates)
    assert rates==[F('.9'),F('.7')] and pooled==F('.8') and proxy_gain==F('.18') and not decision
    label(12,rates,pooled,proxy_gain,decision)


if __name__ == '__main__':
    main()
