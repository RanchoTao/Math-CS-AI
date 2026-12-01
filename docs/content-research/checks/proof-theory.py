from collections import Counter
from itertools import product
from typing import NamedTuple


class Proof(NamedTuple):
    rule: str
    context: tuple
    conclusion: object
    premises: tuple
    formula: object = None


def atom(name):
    return Proof('id', (name,), name, ())


def arrow_right(branch, assumption):
    context = list(branch.context)
    context.remove(assumption)
    return Proof('right', tuple(context), ('→', assumption, branch.conclusion), (branch,))


def arrow_left(first, second):
    context = second.context[:-1]
    assumption = second.context[-1]
    formula = ('→', first.conclusion, assumption)
    return Proof('left', first.context + context + (formula,), second.conclusion, (first, second))


def cut(first, second):
    context = list(second.context)
    context.remove(first.conclusion)
    return Proof('cut', first.context + tuple(context), second.conclusion, (first, second), first.conclusion)


def complexity(formula):
    return 1 + sum(map(complexity, formula[1:])) if isinstance(formula, tuple) else 0


def cuts(proof):
    own = [complexity(proof.formula)] if proof.rule == 'cut' else []
    return own + [rank for branch in proof.premises for rank in cuts(branch)]


def size(tree):
    return 1 + sum(map(size, tree.premises))


def print_check(label, answer, expected):
    assert answer == expected, (label, answer, expected)
    print(label, answer)


def main():
    p, q = atom('P'), atom('Q')
    before = cut(arrow_right(p, 'P'), arrow_left(p, p))
    middle = cut(p, cut(p, p))
    assert all(Counter(tree.context) == Counter(p.context) and tree.conclusion == p.conclusion for tree in [before, middle])
    metrics = [(len(ranks), max(ranks, default=None)) for ranks in map(cuts, [before, middle, p])]
    print_check('PT example (cuts, max rank)', metrics, [(1, 1), (2, 0), (0, None)])
    conjunction = Proof('and', ('P','Q'), ('∧','P','Q'), (p,q))
    projection = Proof('projection', ('P','Q'), 'Q', (conjunction,))
    internal = lambda tree: int(bool(tree.premises)) + sum(map(internal, tree.premises))
    print_check('PT-E01 rule counts', (internal(projection), internal(q)), (2, 0))
    pair_body = ('x', 'x')
    replaced = tuple('y' if name == 'x' else name for name in pair_body)
    print_check('PT-E02 leaves and introduction', (replaced.count('y'), internal(conjunction)), (2, 1))
    shared = Proof('and', p.context, ('∧','P','P'), (p,p))
    print_check('PT-E03 nodes', size(arrow_right(shared, 'P')), 4)
    countermodels = [(a,b,c,d) for a,b,c,d in product([False, True], repeat=4) if a and b and not (c or d)]
    print_check('PT-E04 countermodel', countermodels, [(True,True,False,False)])
    assumptions = ['P','Q','P']
    assumptions[0], assumptions[1] = assumptions[1], assumptions[0]
    assert assumptions[1] == assumptions[2]
    del assumptions[2]
    print_check('PT-E05 context', assumptions, ['Q','P'])
    d = arrow_left(p, q)
    combined = cut(d, q)
    assert combined.context == d.context and combined.conclusion == d.conclusion
    print_check('PT-E06 deleted nodes', size(combined) - size(d), 2)
    a, b = ('∧','P','Q'), ('→','R',('∧','S','T'))
    print_check('PT-E07 ranks', tuple(map(complexity, [('→',a,b),b,a])), (4,2,1))
    original = cut(p, Proof('weakening', ('Q','P','A'), 'Q', (q,)))
    direct = Proof('weakening', ('P','Q','A'), 'Q', (q,))
    print_check('PT-E08 same end sequent', (original.context, original.conclusion), (direct.context, direct.conclusion))
    def subformulas(formula):
        return {formula} | (set().union(*(subformulas(part) for part in formula[1:])) if isinstance(formula, tuple) else set())
    end = arrow_right(shared, 'P')
    print_check('PT-E09 example leaf is a subformula', p.conclusion in subformulas(end.conclusion), True)
    print_check('PT-E10 identity has empty context and succedent', not p.context and not p.conclusion, False)
    terms = [(0,3,4,8), (0,3,5,0), (1,0,0,0)]
    successor = terms[0][:-1] + (terms[0][-1]+1,)
    print_check('PT-E11 ordered coefficients and successor', (sorted(reversed(terms)), successor), (terms,(0,3,4,9)))
    path = [(2,1), (2,0), (1,4), (1,3), (0,2), (0,1), (0,0)]
    print_check('PT-E12 example strict descent', all(b<a for a,b in zip(path,path[1:])), True)


if __name__ == '__main__':
    main()
