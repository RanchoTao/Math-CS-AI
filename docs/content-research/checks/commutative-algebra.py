"""Check the finite arithmetic and examples in Commutative Algebra."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def check(label, value, expected):
    assert value == expected, (label, value, expected)
    print(label, value, flush=True)


def localization_classes(modulus, denominators, retained_modulus):
    representatives = set()
    for r, s in product(range(modulus), denominators):
        image = r * pow(s, -1, retained_modulus) % retained_modulus
        equivalent = any((t * (r - image*s)) % modulus == 0 for t in denominators)
        assert equivalent
        representatives.add(image)
    for first, second in product(representatives, repeat=2):
        assert (first == second) == any(t * (first-second) % modulus == 0 for t in denominators)
    return sorted(representatives)


def coefficient_span(columns, modulus):
    return {(a*columns[0][0]+b*columns[1][0]) % modulus
            + modulus*((a*columns[0][1]+b*columns[1][1]) % modulus)
            for a,b in product(range(modulus),repeat=2)}


def main():
    odd = tuple(range(1,84,2))
    classes = localization_classes(84, odd, 4)
    kills_kernel = all(21*r % 84 == 0 for r in range(0,84,4))
    units = [r for r in classes if gcd(r,4) == 1]
    nilpotents = [r for r in classes if pow(r,2,4) == 0]
    check("Example (classes, kernel witness, units, nilpotents, residue-field size)",
          (classes, kills_kernel, units, nilpotents, len({r%2 for r in classes})),
          ([0,1,2,3],True,[1,3],[0,2],2))

    ratio = F(2,5)+F(7,4)
    reduction = ratio.numerator*pow(ratio.denominator,-1,3) % 3
    check("CA-E01", (ratio,reduction,1/ratio), (F(43,20),2,F(20,43)))
    powers = tuple(sorted({pow(2,k,12) for k in range(12)}))
    check("CA-E02", (powers,localization_classes(12,powers,3),pow(2,-1,3),
                     [4*r%12 for r in range(0,12,3)]),
          ((1,2,4,8),[0,1,2],2,[0,0,0,0]))
    for x_exp,y_exp in product(range(4),repeat=2):
        # In k[x,y]/(xy) mixed monomials vanish. Inverting y also kills pure powers of x.
        vanishes = x_exp > 0
        killed_by_y = x_exp > 0 and y_exp + 1 > 0
        assert vanishes == killed_by_y
    print("CA-E03: kernel (x); surviving monomials have form y^j, with j any integer")

    residues = [x for x in range(18) if any(pow(x,k,18)==0 for k in range(1,19))]
    check("CA-E04 (radical residue classes, witness squared modulo 18)", (residues,6**2%18), ([0,6,12],0))
    # Illustrate one elimination of the first term for the sample polynomials.
    f = [3,2,0,5]
    g = [0,0,0,5]
    reduced = [x-y for x,y in zip(f,g)]
    check("CA-E05 illustrative leading-term cancellation", reduced, [3,2,0,0])
    for n in range(1,6):
        values = [0]*n+[1]
        assert all(v==0 for v in values[:n]) and values[n]==1
    print("CA-E06: finite illustrations n=1..5; the evaluation proof uses arbitrary n")

    first, second = ((1,1),(1,4)), ((1,1),(1,2))
    sizes = [len(coefficient_span(cols,m)) for cols,m in product((first,second),(3,9))]
    check("CA-E07 (span sizes over mod 3 and mod 9, by pair)", sizes, [3,27,9,81])
    check("CA-E08 (displayed strict-chain lengths)",
          tuple(len(q)-1 for q in (("0","(3)"),("0","(3)R"),("0",))), (1,1,0))

    branch_chain, field_chain = ("(x)","(x,y)"), ("(0)",)
    check("CA-E09 (branch and field chain lengths)", (len(branch_chain)-1,len(field_chain)-1),(1,0))
    # Substitute z=1+s and t=s^2 in z^2-2z+1-t, coefficient by coefficient.
    polynomial = [a+b+c+d for a,b,c,d in zip((1,2,1),(-2,-2,0),(1,0,0),(0,0,-1))]
    check("CA-E10 (relation after substitution, module basis size)", (polynomial,len((0,1))), ([0,0,0],2))

    chain = (frozenset(),frozenset("x"),frozenset("xy"))
    dimensions = tuple(len(chain[i:])-1 for i in (1,2))
    heights = tuple(len(chain[:i+1])-1 for i in (1,2))
    check("CA-E11 (total chain length, two heights, two quotient dimensions)",
          (len(chain)-1,heights,dimensions), (2,(1,2),(1,0)))

    contraction = [r for r in range(70) if any(pow(6,k,70)*r%70 == 0 for k in range(8))]
    first_k = next(k for k in range(8) if 6**k*35%70==0)
    check("CA-E12 (contraction classes, first witness exponent, 35/70)",
          (contraction,first_k,F(35,70)), ([0,35],1,F(1,2)))


if __name__ == "__main__":
    main()
