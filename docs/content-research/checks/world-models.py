from fractions import Fraction as F
from itertools import product
from math import isclose, log


def check(label, actual, expected):
    if isinstance(actual, float):
        assert isclose(actual,expected,abs_tol=1e-9), (label,actual,expected)
    else:
        assert actual == expected, (label,actual,expected)
    print(label,actual)


def rollout(initial, actions, transition):
    states = [initial]
    for action in actions:
        states.append(transition(states[-1],action))
    return states[1:]


def discounted(rewards, gamma):
    return sum(r*gamma**k for k,r in enumerate(rewards))


def main():
    actions = [1,0,1,0]
    actual = rollout(F(1),actions,lambda x,a:x/2+a)
    predicted = rollout(F(1),actions,lambda x,a:x/2+a+F(1,5))
    bound = F(1,5)*sum(F(1,2)**k for k in range(4))
    check('WM example actual, predicted and error bound', (actual[-1],predicted[-1],predicted[-1]-actual[-1],bound), (F(11,16),F(17,16),F(3,8),F(3,8)))
    prior = F(1,3)
    check('WM-E01', prior*F(3,4)/(prior*F(3,4)+(1-prior)*F(1,4)), F(3,5))
    space = set(product('LR',[0,1]))
    seen = set([('L',0),('R',0),('L',0),('R',1)])
    check('WM-E02', (F(len(seen),len(space)),space-seen), (F(3,4),{('L',1)}))
    check('WM-E03', [discounted(r,F(1,2)) for r in [[2,4,0],[3,0,2]]], [4,F(7,2)])
    states = [-2,2]
    risks = {x:F(sum((s-x)**2 for s in states),len(states)) for x in range(-3,4)}
    minimizer = min(risks,key=risks.get)
    check('WM-E04', (minimizer,risks[minimizer]), (0,4))
    check('WM-E05', rollout(F(1,10),[0,0,0],lambda error,_:2*error+F(1,5)), [F(2,5),1,F(11,5)])
    terms = [F(1,5),F(3,10),F(7,20)]
    check('WM-E06', discounted(terms,F(1,2)), F(7,16))
    posterior,prior = [F(3,4),F(1,4)],[F(1,2),F(1,2)]
    check('WM-E07', sum(q*log(q/p) for q,p in zip(posterior,prior)), 0.13081203594113697)
    predicted, observed = {'A':4,'B':3},{'A':2,'B':3}
    decision = max(predicted,key=predicted.get)
    check('WM-E08', (decision,max(observed.values())-observed[decision]), ('A',1))
    sequences = list(product([-1,1],repeat=2))
    outcomes = [sum(rollout(1,seq,lambda x,a:max(0,min(2,x+a)))) for seq in sequences]
    check('WM-E09', (outcomes,sequences[outcomes.index(max(outcomes))][0]), ([0,1,3,4],1))
    x_model, a_model = lambda x,a:x,lambda x,a:a
    for x,a in [(0,0),(1,1)]:
        assert x_model(x,a)==a_model(x,a)==x
    check('WM-E10 held-out disagreement', (x_model(0,1),a_model(0,1)), (0,1))
    values = [1,3,5]
    average = F(sum(values),len(values))
    variance = sum((v-average)**2 for v in values)/len(values)
    check('WM-E11', (average,variance), (3,F(8,3)))
    short,long = [F(sum(row),len(row)) for row in [[0,1,0,1],[1,2,1,4]]]
    check('WM-E12', (short,long,long-short), (F(1,2),2,F(3,2)))


if __name__ == '__main__':
    main()
