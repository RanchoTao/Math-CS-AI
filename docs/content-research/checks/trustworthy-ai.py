from fractions import Fraction as F
from math import isclose, sqrt


def rates(tp, fn, fp, tn):
    return (F(tp,tp+fn) if tp+fn else None,
            F(fp,fp+tn) if fp+tn else None,
            F(tp,tp+fp) if tp+fp else None,
            F(tp+tn,tp+fn+fp+tn))


def ppv(p, tpr, fpr):
    return tpr*p/(tpr*p+fpr*(1-p))


def check(label, actual, expected):
    assert actual == expected, (label,actual,expected)
    print(label,actual)


def main():
    outcomes = [ppv(p,F(3,4),F(1,4)) for p in (F(1,2),F(1,4))]
    check('TA example', (*outcomes,outcomes[0]-outcomes[1]), (F(3,4),F(1,2),F(1,4)))
    check('TA-E01', rates(18,6,4,12), (F(3,4),F(1,4),F(9,11),F(3,4)))
    assert rates(0,0,2,11)[0] is None
    measures = []
    for group_counts in ([81,6],[86,4]):
        grouped = [F(k,n) for k,n in zip(group_counts,[90,10])]
        measures.append((F(sum(group_counts),100),sum(grouped)/len(grouped),min(grouped)))
    check('TA-E02', measures, [(F(87,100),F(3,4),F(3,5)),(F(9,10),F(61,90),F(2,5))])
    g1,g2 = rates(8,2,2,8),rates(4,1,3,12)
    check('TA-E03', (g1[:3],g2[:3]), ((F(4,5),F(1,5),F(4,5)),(F(4,5),F(1,5),F(4,7))))
    p = [F(k,10) for k in range(1,10)]
    nondegenerate = [ppv(x,F(3,4),F(1,4)) for x in p]
    assert all(a<b for a,b in zip(nondegenerate,nondegenerate[1:]))
    check('TA-E04 zero FPR PPV', {ppv(x,F(3,4),F(0)) for x in p}, {1})
    bins = [(F(1,4),1,4),(F(3,4),2,4)]
    ece = sum(n*abs(score-F(k,n)) for score,k,n in bins)/sum(n for _,_,n in bins)
    check('TA-E05', ece, F(1,8))
    ses = [sqrt(F(k,n)*(1-F(k,n))/n) for k,n in [(4,5),(80,100)]]
    assert isclose(ses[0],0.17888543819998317) and isclose(ses[1],0.04)
    print('TA-E06',ses)
    before,after = F(2,20),F(6,20)
    check('TA-E07', (before,after,after-before), (F(1,10),F(3,10),F(1,5)))
    states = ['pass']*5+['fail']+['unknown']*2
    tested = [state for state in states if state!='unknown']
    check('TA-E08', (F(len(tested),len(states)),F(states.count('pass'),len(tested)),F(states.count('pass'),len(states))), (F(3,4),F(5,6),F(5,8)))
    gates = [F(19,20)>=F(9,10),F(4,5)>=F(3,4),F(7,10)>=F(3,4),None]
    check('TA-E09', gates, [True,True,False,None])
    check('TA-E10 published rows', sum(n>=10 for n in [4,30]), 1)
    check('TA-E11', (F(21,30),F(18,21),F(18+8,30)), (F(7,10),F(6,7),F(13,15)))
    trigger = 0
    for i, count in enumerate([2,4,3],1):
        trigger = trigger+1 if F(count,25)>=F(3,25) else 0
        if trigger==2:
            break
    check('TA-E12 triggering window', i if trigger==2 else None, 3)


if __name__ == '__main__':
    main()
