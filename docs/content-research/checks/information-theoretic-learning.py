"""Recompute the information-theoretic learning examples and exercises."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import ceil, e, inf, isclose, log, log2, sqrt


def close(label, actual, expected, tolerance=1e-10):
    assert isclose(float(actual), float(expected), abs_tol=tolerance, rel_tol=0), (label, actual, expected)
    print(f"{label}: {float(actual):.10f}")


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def entropy(p):
    return -sum(float(x) * log2(x) for x in p if x)


def relative_entropy(p, q):
    if any(x > 0 and y == 0 for x, y in zip(p, q)):
        return inf
    return sum(float(x) * log2(x/y) for x, y in zip(p, q) if x)


def joint(rows, left, right):
    table = defaultdict(F)
    for values, weight in rows:
        table[left(values), right(values)] += weight
    return table


def mutual_info(table, base=2):
    px, py = defaultdict(F), defaultdict(F)
    for (x, y), p in table.items():
        px[x] += p
        py[y] += p
    return sum(float(p) * log(p/(px[x]*py[y]), base) for (x,y), p in table.items() if p)


def log_loss(table, predictor):
    return -sum(float(p)*log2(predictor(x, y)) for (x, y), p in table.items() if p)


def empirical_info(counts):
    n = sum(map(sum, counts))
    return mutual_info({(i,j): F(c,n) for i,row in enumerate(counts) for j,c in enumerate(row)})


def entropy_chain_info(counts):
    n = sum(map(sum, counts))
    py = [F(sum(col),n) for col in zip(*counts)]
    hy_given_x = 0
    for row in counts:
        total = sum(row)
        if total:
            hy_given_x += F(total,n) * entropy([F(c,total) for c in row])
    return entropy(py) - hy_given_x


def main():
    quarter_entropy = entropy([F(1,4), F(3,4)])
    keep = 1-quarter_entropy
    rows = [((a,b,a^n), F(1,4)*([F(3,4), F(1,4)][n]))
            for a,b,n in product(range(2),repeat=3)]
    project = [lambda v: 0, lambda v: v[0], lambda v: v[1], lambda v: v[:2]]
    rates, relevant = [], []
    for encode in project:
        rates.append(mutual_info(joint(rows, lambda v: v[:2], encode)))
        relevant.append(mutual_info(joint(rows, encode, lambda v: v[2])))
    for i, (r, j, r_expected, j_expected) in enumerate(zip(rates,relevant,(0,1,1,2),(0,keep,0,keep))):
        close(f"example rate key {i}", r, r_expected)
        close(f"example relevance key {i}", j, j_expected)
    objectives = [x-6*y for x,y in zip(rates,relevant)]
    for idx, expected in enumerate((0,-.132331,1,.867669)):
        close(f"example objective key {idx}", objectives[idx], expected, 5e-7)
    show("example chosen representation a", min(range(4),key=objectives.__getitem__), 1)

    p, q = [F(1,4), F(3,4)], [F(1,2)]*2
    ce = -sum(float(x)*log2(y) for x,y in zip(p,q))
    close("IL-E01 entropy", entropy(p), .811278, 5e-7)
    close("IL-E01 CE", ce, 1)
    close("IL-E01 KL", relative_entropy(p,q), ce-entropy(p))

    noise = [F(3,4), F(1,4)]
    rows = [((x,x^n1,x^n2), F(1,2)*noise[n1]*noise[n2])
            for x,n1,n2 in product(range(2),repeat=3)]
    iyx = mutual_info(joint(rows, lambda v:v[0], lambda v:v[1]))
    iyt = mutual_info(joint(rows, lambda v:v[2], lambda v:v[1]))
    show("IL-E02 probability that Y != T", sum(p for (_,y,t),p in rows if y!=t), F(3,8))
    close("IL-E02 I(X;Y)", iyx, keep)
    close("IL-E02 I(T;Y)", iyt, 1-entropy([F(3,8),F(5,8)]))
    close("IL-E02 lost info", iyx-iyt, .143156, 5e-7)

    rows = [((a,b,a^b), F(1,4)) for a,b in product(range(2),repeat=2)]
    for label, index, expected in (("A",lambda v:v[0],0), ("B",lambda v:v[1],0), ("AB",lambda v:v[:2],1)):
        close("IL-E03 I(" + label + ";Y)", mutual_info(joint(rows,index,lambda v:v[2])), expected)
    conditional_infos = []
    for b in range(2):
        conditional = [(v,2*p) for v,p in rows if v[1]==b]
        conditional_infos.append(mutual_info(joint(conditional,lambda v:v[0],lambda v:v[2])))
    close("IL-E03 conditional MI", sum(conditional_infos)/2, 1)

    p = [F(1,2), F(1,2), 0]
    close("IL-E04 finite KL", relative_entropy(p,[F(1,4),F(1,2),F(1,4)]), .5)
    show("IL-E04 support gap", relative_entropy(p,[F(1,2),0,F(1,2)]), inf)

    label_probs = [F(1,4),F(1,4),F(3,4),F(3,4)]
    rows = [((i,y), F(1,4)*(p if y else 1-p))
            for i,p in enumerate(label_probs) for y in range(2)]
    full = joint(rows,lambda v:v[0],lambda v:v[1])
    original_loss = log_loss(full, lambda x,y:label_probs[x] if y else 1-label_probs[x])
    for label, encode, ce_expected, distortion in (
        ("T1",lambda v:v[0]//2,quarter_entropy,0), ("T2",lambda v:v[0]%2,1,keep),
    ):
        table = joint(rows,encode,lambda v:v[1])
        close("IL-E05 rate " + label, mutual_info(joint(rows,lambda v:v[0],encode)), 1)
        encoded_ce = log_loss(table,lambda t,y:table[t,y]/sum(table[t,yp] for yp in range(2)))
        close("IL-E05 predictive CE " + label, encoded_ce, ce_expected)
        close("IL-E05 distortion " + label, encoded_ce-original_loss, distortion)

    total_simple, total_complex = [sum(pair) for pair in ((4,18),(9,12))]
    threshold = total_simple-9
    max_int = max(length for length in range(22) if 9+length < total_simple)
    show("IL-E06 totals, strict boundary and maximum integer length",
         (total_simple,total_complex,threshold,max_int),(22,21,13,12))

    observed = [1,1,1,0]
    likelihoods = []
    for p in (F(1,2),F(3,4)):
        probability = F(1)
        for bit in observed:
            probability *= p if bit else 1-p
        likelihoods.append(probability)
    show("IL-E07 likelihoods", likelihoods,[F(1,16),F(27,256)])
    ideal = [1-log2(p) for p in likelihoods]
    close("IL-E07 1/2 ideal length",ideal[0],5)
    close("IL-E07 3/4 ideal length",ideal[1],4.245112,5e-7)
    show("IL-E07 integer totals",[1+ceil(-log2(p)) for p in likelihoods],[5,5])

    valid_words = ["0","10","110"]
    assert all(not w.startswith(v) for w in valid_words for v in valid_words if v!=w)
    show("IL-E08 Kraft sums",
         [sum(F(1,2**l) for l in lengths) for lengths in (tuple(map(len,valid_words)),(1,1,2))],
         [F(7,8),F(5,4)])

    for label, counts, value in (
        ("diagonal",[[4*int(x==y) for y in range(4)] for x in range(4)],2),
        ("uniform",[[1]*4 for _ in range(4)],0),
    ):
        show("IL-E09 " + label + " sample size",sum(map(sum,counts)),16)
        close("IL-E09 " + label + " plug-in MI",empirical_info(counts),value)
    close("IL-E09 true MI under covered uniform probabilities",
          mutual_info({(x,y):F(1,16) for x,y in product(range(4),repeat=2)}),0)

    data = list(product(range(2),repeat=4))
    train = sum(F(sum(z!=sample[0] for z in sample),4) for sample in data)/len(data)
    test = sum(F(sum(z!=sample[0] for z in range(2)),2) for sample in data)/len(data)
    i_sw = mutual_info({(s,s[0]):F(1,16) for s in data}, base=e)
    show("IL-E10 expected training, testing, gap",(train,test,test-train),(F(3,8),F(1,2),F(1,8)))
    close("IL-E10 mutual information in nats",i_sw,log(2))
    bound = sqrt(2*(.5**2)*i_sw/4)
    assert test-train <= bound
    close("IL-E10 bound",bound,.294353,5e-7)

    for label, table, mi, score in (
        ("train",{(0,0):F(1,2),(1,1):F(1,2)},1,.152003),
        ("test",{(x,y):F(1,4) for x,y in product(range(2),repeat=2)},0,1.736966),
    ):
        close("IL-E11 MI " + label,mutual_info(table),mi)
        close("IL-E11 learned log loss " + label,log_loss(table,lambda x,y:.9 if x==y else .1),score,5e-7)
        close("IL-E11 uniform log loss " + label,log_loss(table,lambda _x,_y:.5),1)

    table = [[2,1,1],[0,1,3]]
    merged = [[row[0],sum(row[1:])] for row in table]
    for label,counts,expected in (("original",table,.344361),("merged",merged,.311278)):
        score = empirical_info(counts)
        close("IL-E12 " + label + " entropy vs ratio",score,entropy_chain_info(counts))
        close("IL-E12 " + label + " MI",score,expected,5e-7)
    assert empirical_info(merged) <= empirical_info(table)


if __name__ == "__main__":
    main()
