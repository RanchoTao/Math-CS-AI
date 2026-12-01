"""Check the finite examples in Recursion Theory using small synthetic state machines."""
from math import isqrt


def check(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(label, actual, flush=True)


def fair_schedule(timers, maximum_stage):
    state = [0 for _ in timers]
    finished = {}
    history = []
    for stage in range(1, maximum_stage + 1):
        new = []
        for i, (step, value) in enumerate(timers):
            if i in finished:
                continue
            state[i] += 1
            assert state[i] == stage
            if state[i] == step:
                new.append((i, value))
                finished[i] = value
        history.append(new)
    return history, finished


def arrivals(items_a, items_b, last):
    a, b = set(), set()
    union_new, intersection_new = {}, {}
    for s in range(1, last + 1):
        before_u, before_i = a | b, a & b
        a.update(items_a.get(s, ()))
        b.update(items_b.get(s, ()))
        added_u, added_i = (a | b) - before_u, (a & b) - before_i
        if added_u:
            union_new[s] = added_u
        if added_i:
            intersection_new[s] = added_i
    return union_new, intersection_new


def main():
    inputs = (0, 1, 2, 9, 10)
    k = 3
    bounded = [next((y for y in range(k+1) if y*y >= x), None) for x in inputs]
    unbounded_demo = [next(y for y in range(x+1) if y*y >= x) for x in inputs]
    formula = [0 if x == 0 else isqrt(x-1)+1 for x in inputs]
    check("Example (bounded, unrestricted sample, formula)",
          (bounded, unbounded_demo, formula), ([0,1,2,3,None],[0,1,2,3,4],[0,1,2,3,4]))

    values = [0]
    for n in range(6):
        values.append(values[-1] + 2*n+1)
    check("RC-E01", (values[5], values[6], values[6]-values[5]), (25,36,11))
    finite = [next((y for y in range(x+1) if 2*y==x), None) for x in (0,8,9)]
    check("RC-E02 (finite witness test)", finite, [0,4,None])

    history, finished = fair_schedule(((2,5),(4,0),(None,None)), 4)
    check("RC-E03", (history, finished), ([[],[(0,5)],[],[(1,0)]],{0:5,1:0}))
    for claimed_halt in (False,True):
        assert (not claimed_halt) != claimed_halt
    print("RC-E04: the two hypothetical decision bits both disagree with the diagonal")
    check("RC-E05", arrivals({1:(1,),4:(5,)},{2:(2,),3:(5,)},4),
          ({1:{1},2:{2},3:{5}},{4:{5}}))

    source_step, source_value = 4, 17
    # Closed-over input label in a toy timer. Construction uses no timer steps.
    template = (7,source_step,source_value)
    _, step, value = template
    check("RC-E06 (compilation descriptor, copied timer, three steps, four steps)",
          (template,step,fair_schedule(((step,value),),3)[1],fair_schedule(((step,value),),4)[1]),
          ((7,4,17),4,{}, {0:17}))
    swap_sample = [int(not bit) for bit in (0,1)]
    check("RC-E07 (oracle answer complementation)", swap_sample, [1,0])
    test_oracle = {2,5}
    halts_by_query = [n for n in range(8) if n in test_oracle]
    check("RC-E08 (finite illustration of the forward oracle query)", halts_by_query, [2,5])

    empty = set()
    valid_b = [b for b in range(4) if all(x<b for x in empty)]
    check("RC-E09 (example bound for the empty enumeration)", valid_b[0],0)
    examples = [next((y for y in range(6) if 2*x<=y),None) for x in (2,3)]
    domains = [tuple(x for x in range(k+2) if any(2*x<=y<=k for y in range(k+1)))
               for k in (0,3,5)]
    check("RC-E10", (examples,domains), ([4,None],[(0,), (0,1), (0,1,2)]))
    print("RC-E11: one oracle decides a single input; the next jump decides existence of a counterexample")
    actual, cutoff = set(range(10)), 4
    observed = {i for i in actual if i<=cutoff}
    false_negatives = sorted(actual-observed)
    check("RC-E12 (confirmed count, false negatives if timeout means divergence)",
          (len(observed),false_negatives),(5,[5,6,7,8,9]))


if __name__ == "__main__":
    main()
