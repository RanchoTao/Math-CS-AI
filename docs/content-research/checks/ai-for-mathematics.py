"""Check finite proof certificates, counterexamples and benchmark metrics."""
from collections import deque
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt


def shortest(initial, rules, goal):
    known = frozenset(initial)
    queue = deque([(known, ())])
    visited = {known}
    while queue:
        state, path = queue.popleft()
        if goal in state:
            return path
        for premises, conclusion in rules:
            if premises <= state and conclusion not in state:
                successor = state | {conclusion}
                if successor not in visited:
                    visited.add(successor)
                    queue.append((successor, path + (conclusion,)))
    return None


def check_path(path, initial, edges):
    return bool(path) and path[0] in initial and all(edge in edges for edge in zip(path,path[1:]))


def is_prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))


def legal_subset(items, finite_domain):
    ordered = sorted(items)
    return set(ordered) <= finite_domain and all(b-a>1 for a,b in zip(ordered,ordered[1:]))


def label(n,*items):
    print(f'AM-E{n:02d}',*items)


def main():
    edges = {('A','B'),('B','D'),('A','C'),('C','E'),('E','D')}
    rules = [(frozenset({a}),b) for a,b in sorted(edges)]
    short_path = ('A',)+shortest({'A'},rules,'D')
    long_path = ('A','C','E','D')
    assert short_path == ('A','B','D') and check_path(short_path,{'A'},edges)
    assert check_path(long_path,{'A'},edges) and not check_path(('A','D'),{'A'},edges)
    print('Example',short_path,len(short_path)-1,long_path,len(long_path)-1,'A->D edge missing')

    witnesses = [(n,n-1) for n in (-2,-1,0,1,2)]
    assert all(y<x for x,y in witnesses) and not any(n<0 for n in range(7))
    label(1,witnesses,'no natural predecessor of zero')
    def apply(function_type, arg_type):
        source,target = function_type
        return target if source==arg_type else None

    q = apply(('P','Q'),'P')
    good,bad = apply(('Q','R'),q),apply(('Q','R'),'P')
    assert (q,good,bad)==('Q','R',None)
    label(2,q,good,bad)
    multi = [(frozenset(x),y) for x,y in [('AC','B'),('B','G'),('A','D'),('D','E'),('E','G')]]
    with_c = shortest({'A','C'},multi,'G')
    without_c = shortest({'A'},multi,'G')
    assert with_c == ('B','G') and without_c == ('D','E','G')
    label(3,with_c,len(with_c),without_c,len(without_c))
    raw = ['later0','l1','l4','l3','l2']
    compatible = {'l1','l2','l3','l4'}
    gold = {'l2','l3'}
    top3 = [name for name in raw if name in compatible][:3]
    recall = F(len(set(top3)&gold),len(gold))
    rank = next(index for index,name in enumerate(top3,1) if name in gold)
    assert top3==['l1','l4','l3'] and (recall,F(1,rank))==(F(1,2),F(1,3))
    label(4,top3,recall,F(1,rank))
    paths = [short_path,long_path,('A','D'),('A','E','C','D')]
    accepted = [check_path(path,{'A'},edges) for path in paths]
    assert accepted == [True,True,False,False] and sum(accepted)==2
    label(5,accepted,sum(accepted),len(accepted))

    candidates = [True,True,False,False,False,False]
    selected = list(combinations(candidates,3))
    pass_at_three = F(sum(map(any,selected)),len(selected))
    pass_one = F(sum(candidates),len(candidates))
    assert len(selected)==20 and pass_at_three==F(4,5) and pass_one==F(1,3)
    label(6,len(selected),sum(not any(s) for s in selected),pass_at_three,pass_one)
    train1,test1 = ('a1','b1','c1'),('a2','b2','c2')
    train2,test2 = ('a1','a2','b1','b2'),('c1','c2')
    def shared_groups(train,test):
        train_groups = {name[0] for name in train}
        return F(sum(name[0] in train_groups for name in test),len(test))

    assert shared_groups(train1,test1)==1 and shared_groups(train2,test2)==0 and len(test2)==2
    label(7,shared_groups(train1,test1),shared_groups(train2,test2),len(test2))
    f = lambda n:n*n+n+11
    earliest = next(n for n in range(100) if not is_prime(f(n)))
    residues = [(n,f(n)) for n in range(10,100,11)]
    assert (earliest,f(earliest))==(10,121) and all(v>11 and v%11==0 for _,v in residues)
    label(8,[f(n) for n in range(earliest+1)],earliest,f(earliest),residues)
    totals = [sum(2*k+1 for k in range(n)) for n in range(7)]
    assert totals == list(map(lambda n:n*n,range(7))) == [0,1,4,9,16,25,36]
    label(9,totals)
    domain = set(range(1,7))
    one,two = {1,3,5},{1,3,5,6}
    pool = (set(i for i,take in zip(sorted(domain),include) if take)
            for include in product((False,True),repeat=len(domain)))
    best = max(len(items) for items in pool if legal_subset(items,domain))
    assert legal_subset(one,domain) and not legal_subset(two,domain) and best==len(one)==3
    label(10,legal_subset(one,domain),legal_subset(two,domain),best)
    scores = (F((8+3),(9+11)),F(8,9),F(3,11))
    assert scores == (F(11,20),F(8,9),F(3,11))
    assert [round(100*float(v),2) for v in scores] == [55.00,88.89,27.27]
    label(11,scores)
    reports = [(True,True,True),(False,False,True),(True,True,False),(True,False,True)]
    decisions = [all(row) for row in reports]
    assert decisions == [True,False,False,False]
    label(12,decisions,'verified / wrong statement / extra axiom / search timeout')


if __name__ == '__main__':
    main()
