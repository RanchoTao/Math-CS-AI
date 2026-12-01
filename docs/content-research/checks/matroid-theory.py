"""Verify the matroid example and exercises using exact small-instance enumeration."""
from fractions import Fraction
from itertools import combinations


def show(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def subsets(elements):
    seq = sorted(elements)
    return [frozenset(s) for k in range(len(seq)+1) for s in combinations(seq,k)]


def family(ground, independent):
    return [s for s in subsets(ground) if independent(s)]


def bases(ground, independent):
    accepted = family(ground,independent)
    rank = max(map(len,accepted))
    return [s for s in accepted if len(s)==rank]


def circuits(ground, independent):
    return [s for s in subsets(ground)
            if not independent(s) and all(independent(s-{e}) for e in s)]


def rank(ground, independent):
    return max(map(len,family(ground,independent)))


def closure(ground, subset, independent):
    current_rank = rank(subset,independent)
    return {e for e in ground if rank(subset|{e},independent)==current_rank}


def graph_independent(edges):
    def independent(chosen):
        cluster = {u:u for ends in edges.values() for u in ends}
        for e in chosen:
            a,b = edges[e]
            root_a,root_b = cluster[a],cluster[b]
            if root_a==root_b:
                return False
            cluster = {v: root_a if root==root_b else root for v,root in cluster.items()}
        return True
    return independent


def vector_rank(columns):
    if not columns:
        return 0
    rows = [list(map(Fraction,r)) for r in zip(*columns)]
    pivot = 0
    for col in range(len(columns)):
        nonzero = next((i for i in range(pivot,len(rows)) if rows[i][col]),None)
        if nonzero is None:
            continue
        rows[pivot],rows[nonzero] = rows[nonzero],rows[pivot]
        for i in range(pivot+1,len(rows)):
            coefficient = rows[i][col]/rows[pivot][col]
            rows[i] = [x-coefficient*y for x,y in zip(rows[i],rows[pivot])]
        pivot += 1
    return pivot


def greed(weights, independent):
    order = sorted(weights, key=lambda e:(-weights[e],e))
    picked = set()
    for e in order:
        if independent(picked|{e}):
            picked.add(e)
    return frozenset(picked),order


def weight(chosen, weights):
    return sum(weights[e] for e in chosen)


def main():
    weights = dict(zip(("ab","ac","bc","bd","cd","ad"),(6,5,4,3,2,1)))
    complete = {e:tuple(e) for e in weights}
    forest = graph_independent(complete)
    best,order = greed(weights,forest)
    scores = [(weight(b,weights),b) for b in bases(complete,forest)]
    prefix_rank = [rank(order[:i],forest) for i in range(1,len(order)+1)]
    show("example optimal basis, weight and prefix ranks",(best,weight(best,weights),prefix_rank),
         ({"ab","ac","bd"},14,[1,2,2,3,3,3]))
    show("example independently enumerated maximum",max(s for s,_ in scores),14)
    weighted_prefix_sum = weights[order[-1]]*len(best) + sum(
        (weights[a]-weights[b])*r for a,b,r in zip(order,order[1:],prefix_rank))
    show("example telescoping weight",weighted_prefix_sum,14)

    uniform = lambda chosen:len(chosen)<=2
    E = set("abcd")
    show("MD-E01 independent sets, bases, circuits, subset rank",
         (len(family(E,uniform)),len(bases(E,uniform)),len(circuits(E,uniform)),rank("abc",uniform)),
         (11,6,4,2))

    matrix = {1:(1,0,0),2:(0,1,0),3:(1,1,0),4:(0,0,1)}
    linear = lambda chosen:vector_rank([matrix[i] for i in chosen])==len(chosen)
    line_bases = bases(matrix,linear)
    show("MD-E02 rank, bases and circuits",(rank(matrix,linear),line_bases,circuits(matrix,linear)),
         (3,[{1,2,4},{1,3,4},{2,3,4}],[{1,2,3}]))

    diamond = {e:tuple(e) for e in ("ab","bc","cd","da","ac")}
    diamond_forest = graph_independent(diamond)
    show("MD-E03 rank, basis count and circuit sets",
         (rank(diamond,diamond_forest),len(bases(diamond,diamond_forest)),
          set(circuits(diamond,diamond_forest))),
         (3,8,{frozenset(("ab","bc","ac")),frozenset(("ac","cd","da")),frozenset(("ab","bc","cd","da"))}))

    def submod_pair(X,Y):
        r = lambda s:rank(s,uniform)
        return r(X)+r(Y),r(X&Y)+r(X|Y)

    for X in subsets(E):
        for Y in subsets(E):
            left,right = submod_pair(X,Y)
            assert left>=right
    show("MD-E04 strict submodular pair left and right",submod_pair(set("ab"),set("cd")),(4,2))

    part_weights = dict(zip("abcdefg",(7,5,4,6,3,4,2)))
    groups = ((set("abc"),1),(set("de"),1),(set("fg"),2))
    partition = lambda chosen:all(len(chosen & group)<=limit for group,limit in groups)
    selection,_ = greed(part_weights,partition)
    best_score = max(weight(b,part_weights) for b in bases(part_weights,partition))
    show("MD-E05 partition basis, greedy and brute weights, subset rank",
         (selection,weight(selection,part_weights),best_score,rank("bcdf",partition)),
         ({"a","d","f","g"},19,19,3))

    toy_weights = dict(zip("abc",(3,2,4)))
    independent = lambda s:s<=set("ab") or s<=set("c")
    choices = family(toy_weights,independent)
    assert all(independent(s) for choice in choices for s in subsets(choice))
    stop,_ = greed(toy_weights,independent)
    optimum = max(choices,key=lambda s:weight(s,toy_weights))
    witnesses = [e for e in "ab" if independent({"c",e})]
    show("MD-E06 augmentations, greedy and exact objectives",
         (witnesses,stop,weight(stop,toy_weights),optimum,weight(optimum,toy_weights)),
         ([],{"c"},4,{"a","b"},5))

    A,B = {"ab","bc","cd"},{"ab","ac","bd"}
    assert forest(A) and forest(B)
    replacements = {e:forest((A-{"cd"})|{e}) for e in sorted(B-A)}
    show("MD-E07 valid exchange candidates",replacements,{"ac":False,"bd":True})

    base = [(1,0,0),(0,1,0),(0,0,1)]
    extra = (1,0,2)
    rows = dict(enumerate(base+[extra],1))
    independent = lambda s:vector_rank([rows[i] for i in s])==len(s)
    repl_ranks = [vector_rank([v for j,v in enumerate(base) if j!=i]+[extra]) for i in range(3)]
    show("MD-E08 fundamental circuit and replacement ranks",
         (circuits(rows,independent),repl_ranks),([{1,3,4}],[3,2,3]))

    S = {"ab","bc"}
    show("MD-E09 rank/closure of path, closures in uniform",
         (rank(S,forest),closure(complete,S,forest),closure(E,{"a"},uniform),closure(E,{"a","b"},uniform)),
         (2,{"ab","ac","bc"},{"a"},E))

    dual_ground = set(matrix)
    dual_bases = [dual_ground-b for b in line_bases]
    dual = lambda s:any(s<=b for b in dual_bases)
    show("MD-E10 dual bases/rank/circuits",
         (bases(dual_ground,dual),rank(dual_ground,dual),circuits(dual_ground,dual)),
         ([{1},{2},{3}],1,[{4},{1,2},{1,3},{2,3}]))

    signed = dict(zip("abc",(4,-1,-3)))
    g,_ = greed(signed,uniform)
    exact_basis = max(bases(signed,uniform),key=lambda s:weight(s,signed))
    exact_any = max(family(signed,uniform),key=lambda s:weight(s,signed))
    show("MD-E11 basis objective, all basis weights and best independent set",
         (g,exact_basis,[weight(b,signed) for b in bases(signed,uniform)],exact_any,weight(exact_any,signed)),
         ({"a","b"},{"a","b"},[3,1,-4],{"a"},4))

    truncated = [e for e in diamond if e!="ac"]
    deleted = lambda s:diamond_forest(s)
    collapsed_edges = {e:tuple("x" if v in "ac" else v for v in diamond[e]) for e in truncated}
    collapsed = graph_independent(collapsed_edges)
    contracted = lambda s:diamond_forest(s|{"ac"})
    assert all(collapsed(s)==contracted(s) for s in subsets(truncated))
    show("MD-E12 deleted rank, bases, circuits",
         (rank(truncated,deleted),len(bases(truncated,deleted)),circuits(truncated,deleted)),
         (3,4,[{"ab","bc","cd","da"}]))
    show("MD-E12 contracted rank, bases, circuits",
         (rank(truncated,contracted),len(bases(truncated,contracted)),circuits(truncated,contracted)),
         (2,4,[{"ab","bc"},{"cd","da"}]))


if __name__ == "__main__":
    main()
