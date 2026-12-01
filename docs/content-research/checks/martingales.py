"""Recompute the martingale example and exercises using exact finite models."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import accumulate, product


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def absorb_equations(width, start):
    # Rows are augmented by upper-absorption probability and duration RHS.
    size = width - 1
    rows = [[F(2 if i == j else -1 if abs(i-j)==1 else 0) for j in range(size)]
            + [F(i==size-1), F(2)] for i in range(size)]
    for j, row in enumerate(rows):
        divisor = row[j]
        rows[j] = row = [x/divisor for x in row]
        for i, other in enumerate(rows):
            if i != j:
                multiplier = other[j]
                if multiplier:
                    rows[i] = [x-multiplier*y for x,y in zip(other,row)]
    return tuple(rows[start-1][-2:])


def truncated_walk(width, start, horizon):
    positions = {start: F(1)}
    stop_mean = F(0)
    for _ in range(horizon):
        stop_mean += sum(p for s,p in positions.items() if 0<s<width)
        next_positions = defaultdict(F)
        for s,p in positions.items():
            if s in (0,width):
                next_positions[s] += p
            else:
                next_positions[s-1] += p/2
                next_positions[s+1] += p/2
        positions = next_positions
    return (sum(s*p for s,p in positions.items()),
            sum(s*s*p for s,p in positions.items()), stop_mean)


def paths(length):
    return tuple(product((1,-1), repeat=length))


def conditional_indicator(prefix):
    suffixes = paths(3-len(prefix))
    return F(sum((prefix+s).count(1)>=2 for s in suffixes),len(suffixes))


def main():
    p,e = absorb_equations(9,4)
    show("example upper/lower hitting probability, second moment and time",
         (p,1-p,9**2*p,e), (F(4,9),F(5,9),36,20))
    for n in (0,1,5,20,80):
        linear, quadratic, mean_time = truncated_walk(9,4,n)
        assert linear==4 and quadratic-mean_time==4**2
    print("example stopped linear and quadratic identities exact at n=0,1,5,20,80")

    weights,values = (F(1,8),F(3,8),F(1,4),F(1,4)), (0,4,-2,6)
    conditional = [0]*4
    for group in ((0,1),(2,3)):
        conditional_mean = sum(weights[i]*values[i] for i in group)/sum(weights[i] for i in group)
        for i in group:
            conditional[i] = conditional_mean
    show("MT-E01 block conditional values and means",
         (conditional,sum(v*p for v,p in zip(conditional,weights)),sum(v*p for v,p in zip(values,weights))),
         ([3,3,2,2],F(5,2),F(5,2)))

    tree = [[conditional_indicator(p) for p in paths(n)] for n in range(3)]
    show("MT-E02 conditional indicator levels",tree,[[F(1,2)],[F(3,4),F(1,4)],[1,F(1,2),F(1,2),0]])
    given = (1,-1,1)
    show("MT-E02 conditional indicator given path", [conditional_indicator(given[:n]) for n in range(4)],
         [F(1,2),F(3,4),F(1,2),1])
    for n in range(3):
        for prefix in paths(n):
            assert conditional_indicator(prefix) == sum(conditional_indicator(prefix+(d,)) for d in (1,-1))/2

    drift = F(2,3)-F(1,3)
    raw = list(accumulate((1,1,-1,1),initial=0))
    compensated = [s-n*drift for n,s in enumerate(raw)]
    show("MT-E03 drift, walk and compensated walk",
         (drift,raw,compensated), (F(1,3),[0,1,2,1,2],[0,F(2,3),F(4,3),0,F(2,3)]))
    assert F(2,3)*(1-drift) + F(1,3)*(-1-drift) == 0

    squared = [(2+sum(v))**2 for v in paths(3)]
    show("MT-E04 squared and compensated expectations",
         (F(sum(squared),8),F(sum(z-3 for z in squared),8)),(7,4))

    def transform(path):
        state,gain = 0,0
        weights = []
        for step in path:
            h = 1+state**2
            weights.append(h)
            gain += h*step
            state += step
        return weights,gain

    show("MT-E05 weights and gain",transform((1,1,-1)),([1,2,5],-2))
    show("MT-E05 predictable and anticipative expectations",
         (F(sum(transform(v)[1] for v in paths(3)),8),
          F(sum(sum(step*step for step in v) for v in paths(3)),8)),(0,3))

    stop_times,stop_positions = [],[]
    for steps in paths(3):
        for i,s in enumerate(accumulate(steps),start=1):
            if s==2 or i==3:
                stop_times.append(i)
                stop_positions.append(s)
                break
    show("MT-E06 stop-time counts, position counts and both means",
         (Counter(stop_times),Counter(stop_positions),F(sum(stop_times),8),F(sum(stop_positions),8)),
         ({2:2,3:6},{2:2,1:2,-1:3,-3:1},F(11,4),0))

    p,e = absorb_equations(7,2)
    show("MT-E07 absorption equations upper probability and time",(p,e),(F(2,7),10))

    for k in (1,5,10,20):
        show(f"MT-E08 interval [-{k},1] finite probability and mean",
             absorb_equations(k+1,k),(F(k,k+1),k))

    walked = [list(accumulate(v,initial=0)) for v in paths(4)]
    maxima = [max(abs(s) for s in walk) for walk in walked]
    p = F(sum(m>=3 for m in maxima),len(maxima))
    e = F(sum(walk[-1]**2 for walk in walked),len(maxima))
    show("MT-E09 exact maximum tail, terminal moment, Doob bound",(p,e,e/9),(F(1,4),4,F(4,9)))

    first,ends = 3,(1,5)
    e_max = F(sum(max(abs(first),abs(last))**2 for last in ends),2)
    e_term = F(sum(last**2 for last in ends),2)
    show("MT-E10 exact maximal moment, terminal moment and L2 bound",(e_max,e_term,4*e_term),(17,13,52))

    values = [sum(F(x,2**k) for k,x in enumerate(v,start=1)) for v in paths(3)]
    variance = F(sum(v*v for v in values),len(values))
    finite_tail = sum(F(1,2**k) for k in range(4,13))
    rest_tail_upper = F(1,2**12)
    show("MT-E11 first 3 mean and variance; tail upper",
         (F(sum(values),len(values)),variance,finite_tail+rest_tail_upper),(0,F(21,64),F(1,8)))

    values = Counter(27 if trial==(1,1,1) else 0 for trial in product(range(3),repeat=3))
    mass = sum(values.values())
    show("MT-E12 probabilities of 27 and 0, mean",
         (F(values[27],mass),F(values[0],mass),F(sum(v*k for v,k in values.items()),mass)),
         (F(1,27),F(26,27),1))
    for threshold in (1,10,1000,100000):
        n = 0
        while 3**n <= threshold:
            n += 1
        tail_expectation = 3**n * F(1,3**n)
        show(f"MT-E12 tail expectation at threshold {threshold}",tail_expectation,1)


if __name__ == "__main__":
    main()
