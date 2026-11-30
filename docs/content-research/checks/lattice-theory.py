"""Check the lattice main example and exercises with exact Python arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def dot(x, y):
    return sum(a*b for a,b in zip(x,y))


def norm2(x):
    return dot(x,x)


def subtract(x, y, multiple=1):
    return tuple(a-multiple*b for a,b in zip(x,y))


def det2(u, v):
    return u[0]*v[1]-u[1]*v[0]


def coords(basis, target):
    u,v = basis
    d = det2(u,v)
    return F(det2(target,v),d), F(det2(u,target),d)


def matvec(basis, coefficient):
    return tuple(dot(row,coefficient) for row in zip(*basis))


def gram_schmidt(basis):
    orthogonal, coefficients = [], []
    for b in basis:
        v = tuple(map(F,b))
        projections = []
        for earlier in orthogonal:
            mu = dot(b,earlier) / norm2(earlier)
            projections.append(mu)
            v = subtract(v,earlier,mu)
        orthogonal.append(v)
        coefficients.append(tuple(projections))
    return orthogonal,coefficients


def reduce2(basis):
    u,v = basis
    trace = []
    if norm2(u) > norm2(v):
        u,v = v,u
    while True:
        mu = F(dot(u,v),norm2(u))
        q = round(mu)
        v = subtract(v,u,q)
        do_swap = norm2(v)<norm2(u)
        trace.append((mu,q,v,do_swap))
        if not do_swap:
            assert abs(F(dot(u,v),norm2(u)))<=F(1,2)
            return (u,v),trace
        u,v = v,u


def radius_bounds(basis, radius_squared):
    u,v = basis
    determinant_squared = det2(u,v)**2
    inverse_row_norms = [F(norm2(v),determinant_squared), F(norm2(u),determinant_squared)]
    return tuple(isqrt(int(s*radius_squared)) for s in inverse_row_norms)


def enumerate_ball(basis, radius_squared):
    bounds = radius_bounds(basis,radius_squared)
    vectors = []
    for z in product(*(range(-b,b+1) for b in bounds)):
        if any(z):
            v = matvec(basis,z)
            if norm2(v)<=radius_squared:
                vectors.append((z,v,norm2(v)))
    return bounds,vectors


def cvp_nearest_plane(basis, target):
    remaining = tuple(target)
    coefficients = []
    orthogonal, _ = gram_schmidt(basis)
    for v, star in zip(reversed(basis),reversed(orthogonal)):
        q = round(dot(remaining,star)/norm2(star))
        remaining = subtract(remaining,v,q)
        coefficients.append(q)
    return matvec(basis, tuple(reversed(coefficients)))


def lll_test(basis, delta=F(3,4)):
    orthogonal, mu = gram_schmidt(basis)
    lengths = [norm2(v) for v in orthogonal]
    rhs = [(delta-mu[i][i-1]**2)*lengths[i-1] for i in range(1,len(basis))]
    size_ok = all(abs(x)<=F(1,2) for row in mu for x in row)
    return mu, lengths, rhs, size_ok and all(a>=b for a,b in zip(lengths[1:],rhs))


def main():
    basis = ((7,1),(13,5))
    red,trace = reduce2(basis)
    show("example reduction trace",trace,[(F(48,25),2,(-1,3),True),(F(-2,5),0,(7,1),False)])
    show("example reduced basis, area, shortest squared",
         (red,abs(det2(*red)),norm2(red[0])),(((-1,3),(7,1)),22,10))
    assert abs(det2(*red))==abs(det2(*basis))
    _, candidates = enumerate_ball(basis,10)
    show("example independent shortest points", {v for _,v,_ in candidates}, {(-1,3),(1,-3)})

    basis = ((2,0),(1,3))
    show("LT-E01 area and coefficients", (abs(det2(*basis)),coords(basis,(7,3)),coords(basis,(1,2))),
         (6,(3,1),(F(1,6),F(2,3))))
    U,V = ((1,0),(2,1)),((2,0),(0,1))
    BU,BV = [tuple(matvec(basis,col) for col in transform) for transform in (U,V)]
    inverse_u = tuple(coords(U,i) for i in ((1,0),(0,1)))
    show("LT-E02 transformed bases, inverse U, determinants and index",
         (BU,BV,inverse_u,det2(*BU),det2(*BV),F(det2(*BV),det2(*basis))),
         (((2,0),(5,3)),((4,0),(1,3)),((1,0),(-2,1)),6,12,2))
    assert coords(BV,basis[0])==(F(1,2),0)

    original = ((2,1),(2,3))
    orthogonal,mu = gram_schmidt(original)
    show("LT-E03 projection, orthogonal vector, squared norm and area",
         (mu[1][0],orthogonal[1],norm2(orthogonal[1]),isqrt(int(norm2(orthogonal[0])*norm2(orthogonal[1])))),
         (F(7,5),(F(-4,5),F(8,5)),F(16,5),4))
    assert dot(*orthogonal)==0

    oblique = ((4,1),(7,4))
    red,trace = reduce2(oblique)
    show("LT-E04 Gauss-Lagrange trace, basis, squared norm and area",
         (trace,red,norm2(red[0]),abs(det2(*red))),
         ([(F(32,17),2,(-1,2),True),(F(-2,5),0,(4,1),False)],
          ((-1,2),(4,1)),5,9))

    base = ((3,0),(0,5))
    _,near_zero = enumerate_ball(base,9)
    show("LT-E05 shortest points and squared norm", [(v,n) for _,v,n in near_zero],
         [((-3,0),9),((3,0),9)])
    target = (4,8)
    best = tuple(d*round(F(x,d)) for x,d in zip(target,(3,5)))
    show("LT-E05 orthogonal CVP", (best,norm2(subtract(target,best))),((3,10),5))

    base = ((2,0),(1,2))
    target = (F(1,10),F(11,10))
    babai = cvp_nearest_plane(base,target)
    near_origin_squared = norm2(target)
    candidates = []
    for b in range(-3,4):
        if (target[1]-2*b)**2 <= near_origin_squared:
            a = round((target[0]-b)/2)
            point = matvec(base,(a,b))
            candidates.append((norm2(subtract(target,point)),point))
    assert all((target[1]-2*b)**2>near_origin_squared for b in (-4,4))
    best_dist,best = min(candidates)
    show("LT-E06 Babai and exact CVP points and squared distances",
         (babai,norm2(subtract(target,babai)),best,best_dist),
         ((1,2),F(81,50),(0,0),F(61,50)))

    show("LT-E07 mu, squared lengths, Lovasz bounds and pass",
         lll_test(((2,0,0),(1,2,0),(0,1,2))),
         ([(),(F(1,2),),(0,F(1,2))],[4,4,4],[2,2],True))

    before = ((4,0),(1,1))
    u,v = before[::-1]
    q = round(F(dot(u,v),norm2(u)))
    after = (u,subtract(v,u,q))
    show("LT-E08 before check",lll_test(before),([(),(F(1,4),)],[16,1],[11],False))
    show("LT-E08 new q, basis and check",(q,after,lll_test(after)),
         (2,((1,1),(2,-2)),([(),(0,)],[2,8],[F(3,2)],True)))

    delta,n = F(3,4),5
    local_squared_factor = delta-F(1,4)
    bound_factor = isqrt(int(1/local_squared_factor**(n-1)))
    show("LT-E09 local squared factor, approx factor and lambda interval",
         (local_squared_factor,bound_factor,F(12,bound_factor),12),(F(1,2),4,3,12))

    sub = ((1,-2),(0,5))
    for x,y in product(range(-8,9),repeat=2):
        c = coords(sub,(x,y))
        assert all(t.denominator==1 for t in c)==((2*x+y)%5==0)
    show("LT-E10 sublattice index and test residues",
         (abs(det2(*sub)),len({(2*x+y)%5 for x,y in product(range(5),repeat=2)}),
          ((2*2+1)%5,(2*3+1)%5)),(5,5,(0,2)))

    radius = 4
    square_areas = tuple((2*r)**2 for r in (3,radius))
    bound_squared = max(norm2(v) for v in product((-radius,radius),repeat=2))
    show("LT-E11 areas, strict threshold and squared Euclidean bound",
         (square_areas,4*9,bound_squared),((36,64),36,32))

    bounds,points = enumerate_ball(oblique,9)
    show("LT-E12 complete bounds, candidate count and nonzero points",
         (bounds,(2*bounds[0]+1)*(2*bounds[1]+1),points),
         ((2,1),15,[((-2,1),(-1,2),5),((2,-1),(1,-2),5)]))


if __name__ == "__main__":
    main()
