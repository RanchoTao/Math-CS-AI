"""Run exact and seeded checks for the Computational Economics page."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import sqrt
from random import Random


def check(label, value, expected):
    assert value == expected, (label, value, expected)
    print(label, value, flush=True)


def bisection(f, lo, hi, steps):
    a, b = f(lo), f(hi)
    if a*b > 0:
        raise ValueError("endpoints must bracket a root")
    if a == 0:
        return (lo, lo), [(lo, a)]
    if b == 0:
        return (hi, hi), [(hi, b)]
    history = []
    for _ in range(steps):
        center = (lo+hi)/2
        fc = f(center)
        history.append((center, fc))
        if fc == 0:
            return (center, center), history
        if fc*a > 0:
            a, lo = fc, center
        else:
            hi = center
    return (lo, hi), history


def best_response_checks(game, p, q):
    a, b = (p, 1-p), (q, 1-q)
    row_options = tuple(sum(game[i][j][0]*b[j] for j in range(2)) for i in range(2))
    col_options = tuple(sum(game[i][j][1]*a[i] for i in range(2)) for j in range(2))
    means = (sum(x*y for x,y in zip(a,row_options)), sum(x*y for x,y in zip(b,col_options)))
    regret = (max(row_options)-means[0], max(col_options)-means[1])
    return row_options, col_options, means, regret


def pure_equilibria(game):
    return [(i,j) for i,j in product(range(2),repeat=2)
            if best_response_checks(game, 1-i, 1-j)[3] == (0,0)]


def second_price(reports, reserve):
    ranked = sorted(reports, reverse=True)
    if ranked[0] < reserve:
        return 0, 0, 0
    return 1, max(reserve,ranked[1]), ranked[0]


def main():
    f = lambda p: 16-p*p-p
    bracket, steps = bisection(f, F(3), F(4), 2)
    p = (sqrt(65)-1)/2
    assert abs(f(p)) < 1e-12 and bracket[0] <= p <= bracket[1]
    check("Example (endpoints, midpoints, width, midpoint error bound)",
          ((f(3),f(4)),steps,bracket[1]-bracket[0],(bracket[1]-bracket[0])/2),
          ((4,-4),[(F(7,2),F(1,4)),(F(15,4),F(-29,16))],F(1,4),F(1,8)))
    check("Example (rounded price and quantity)", (round(p,8),round(4+p,8)), (3.53112887,7.53112887))

    p = F(18-3, 2+3)
    check("CE-E01", (p,18-2*p,3+3*p),(3,12,12))
    check("CE-E02", bisection(lambda p:15-5*p,F(0),F(8),8),
          ((3,3),[(4,-5),(2,5),(3,0)]))
    try:
        bisection(lambda p:15-5*p,F(0),F(1),8)
    except ValueError:
        print("CE-E02 rejected invalid price bracket")

    seller = F(24-3-4,3+2)
    buyer = seller+1
    tax_quantity = 4+2*seller
    assert tax_quantity == 24-3*buyer
    without = F(24-4,3+2)
    original = 4+2*without
    check("CE-E03 (prices, traded units, total fee, old quantity, reduction)",
          (seller,buyer,tax_quantity,(buyer-seller)*tax_quantity,original,original-tax_quantity),
          (F(17,5),F(22,5),F(54,5),F(54,5),12,F(6,5)))

    coordination = (((4,2),(0,0)),((0,0),(2,4)))
    p, q = F(4,2+4), F(2,4+2)
    equilibrium = best_response_checks(coordination,p,q)
    check("CE-E04", (pure_equilibria(coordination),p,q,equilibrium[2],equilibrium[3]),
          ([(0,0),(1,1)],F(2,3),F(1,3),(F(4,3),F(4,3)),(0,0)))
    dominance = (((4,2),(1,4)),((2,1),(0,3)))
    strict = (all(dominance[0][j][0]>dominance[1][j][0] for j in range(2)),
              all(dominance[i][1][1]>dominance[i][0][1] for i in range(2)))
    check("CE-E05", (strict,pure_equilibria(dominance),dominance[0][1]), ((True,True),[(0,1)],(1,4)))
    row, col, means, regret = best_response_checks(coordination,F(1,2),F(1,2))
    check("CE-E06", (row,col,means,(max(row),max(col)),max(regret)),
          ((2,1),(1,2),(F(3,2),F(3,2)),(2,2),F(1,2)))

    payoffs = [7-m if b>m else 0 for b,m in ((7,6),(5,6),(9,6),(7,9),(10,9))]
    check("CE-E07", payoffs,[1,0,1,0,-2])
    utilities = [9-b if b>6 else 0 for b in range(10)]
    chosen = max(range(len(utilities)),key=utilities.__getitem__)
    check("CE-E08", (chosen,utilities[chosen],utilities[9]),(7,2,0))
    profiles = ((4,2),(8,6),(9,1))
    totals = [tuple(map(sum,zip(*(second_price(bids,r) for bids in profiles)))) for r in (0,5)]
    check("CE-E09 (sales, revenue, allocation values)",totals,[(3,9,21),(2,11,17)])

    trajectories = []
    for gain in (F(1,5),F(1,2)):
        p, values = F(2), []
        for _ in range(3):
            p += gain*(15-5*p)
            values.append(p)
        trajectories.append((1-5*gain,values))
    check("CE-E10",trajectories,[(0,[3,3,3]),(F(-3,2),[F(9,2),F(3,4),F(51,8)])])

    p01,p10 = F(1,4),F(1,2)
    pi = (p10/(p01+p10),p01/(p01+p10))
    matrix = ((1-p01,p01),(p10,1-p10))
    next_pi = tuple(sum(pi[i]*matrix[i][j] for i in range(2)) for j in range(2))
    check("CE-E11", (pi,next_pi,sum(x*y for x,y in zip(pi,(3,9)))),
          ((F(2,3),F(1,3)),(F(2,3),F(1,3)),5))

    outcomes = [second_price(bids,0) for bids in product(range(5),repeat=2)]
    hist = Counter(row[1] for row in outcomes)
    exact = [F(sum(row[j] for row in outcomes),len(outcomes)) for j in (1,2)]
    check("CE-E12 (exact count, price histogram, means)",
          (len(outcomes),sorted(hist.items()),exact),
          (25,[(0,9),(1,7),(2,5),(3,3),(4,1)],[F(6,5),F(14,5)]))
    rng, count = Random(164), 20000
    sample = [second_price((rng.randrange(5),rng.randrange(5)),0) for _ in range(count)]
    estimates = [F(sum(row[j] for row in sample),count) for j in (1,2)]
    assert all(abs(estimate-target)<F(3,50) for estimate,target in zip(estimates,exact))
    print("CE-E12 seeded means, seed 164, n=20000", tuple(map(float,estimates)), flush=True)


if __name__ == "__main__":
    main()
