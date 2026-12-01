from fractions import Fraction as F
from math import prod


def mixture(weights, probabilities):
    by_sequence = sum(w * prod(row) for w, row in zip(weights, probabilities))
    by_token = prod(sum(w * p for w, p in zip(weights, column)) for column in zip(*probabilities))
    return by_sequence, by_token


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(label, actual)


def main():
    weights = [F(2,3), F(1,3)]
    seq, tok = mixture(weights, [[F(3,4),F(1,4)],[F(1,4),F(3,4)]])
    check('RG example', (seq,tok,tok-seq), (F(3,16),F(35,144),F(1,18)))
    windows = [(i, min(i+4, 9)) for i in range(0,9,3)]
    check('RG-E01', (windows, any(a <= 3 < 4 < b for a,b in windows)), ([(0,4),(3,7),(6,9)],True))
    q = (2,-1)
    passage = {'A':(1,2),'B':(2,1),'C':(0,-3),'D':(1,0)}
    score = {key:sum(a*b for a,b in zip(q,vec)) for key,vec in passage.items()}
    rank = sorted(passage, key=lambda key: (-score[key], key))
    check('RG-E02', (score,rank), ({'A':0,'B':3,'C':3,'D':2},['B','C','D','A']))
    metrics = [(F(sum(n>0 for n in hits),len(hits)), sum(F(n,2) for n in hits)/len(hits)) for hits in [(1,0),(2,1)]]
    check('RG-E03', metrics, [(F(1,2),F(1,4)),(F(1),F(3,4))])
    exact = {'a','b','c'}
    approx = [{'a','b','c'}, {'a','d','e'}, {'b','c','f'}]
    check('RG-E04', sum(F(len(exact & rows),len(exact)) for rows in approx)/len(approx), F(2,3))
    seen, chosen, left = set(), [], 9
    for key, cluster, cost in [('A',1,5),('B',1,4),('C',2,2),('D',3,3)]:
        if cluster not in seen and cost <= left:
            seen.add(cluster)
            chosen.append(key)
            left -= cost
    check('RG-E05', (chosen,left), (['A','C'],2))
    pairs = list(zip([set('ab'),set('c'),set('de'),set('f')], [set('a'),set('ch'),set('de'),set('x')]))
    check('RG-E06', (F(sum(gold<=seen for gold,seen in pairs),len(pairs)),F(sum(bool(gold&seen) for gold,seen in pairs),len(pairs))), (F(1,2),F(3,4)))
    equal = mixture(weights, [[F(2,3),F(1,2)],[F(2,3),F(1,2)]])
    one_varies = mixture(weights, [[F(2,3),F(1,2)],[F(2,3),F(1,4)]])
    check('RG-E07 example equality', (equal,one_varies), ((F(1,3),F(1,3)),(F(5,18),F(5,18))))
    joined, separate = (3*4)**2, 3*4**2
    check('RG-E08', (joined,separate,joined//separate), (144,48,3))
    supplied, support_sets = [set('ab'),set('c'),set('d')], [[set('ab')],[set('e')],[set('d')]]
    support = [next((group for group in groups if group <= docs),set()) for docs,groups in zip(supplied,support_sets)]
    check('RG-E09', (F(sum(map(bool,support)),len(support)),F(sum(map(len,support)),sum(map(len,supplied)))), (F(2,3),F(3,4)))
    index = {'v2:a','v2:b','v2:c'}
    citations = ['v2:a','v1:b','v2:c','v2:c']
    check('RG-E10', (sum(key not in index for key in citations),len(index&set(citations))), (1,2))
    baseline, actual, oracle = [F(value,30) for value in [9,17,24]]
    check('RG-E11', (actual-baseline,oracle-actual,30-24), (F(4,15),F(7,30),6))
    counts = [(20,25),(3,15)]
    check('RG-E12', ([F(w,n) for w,n in counts],F(sum(w for w,_ in counts),sum(n for _,n in counts)),25-20), ([F(4,5),F(1,5)],F(23,40),5))


if __name__ == '__main__':
    main()
