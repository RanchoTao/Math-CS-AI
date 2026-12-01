"""Check dataflow, interval, and policy examples over synthetic programs."""
from collections import deque
from math import inf


def reach_from(graph, entry):
    reached, pending = {entry}, [entry]
    while pending:
        state = pending.pop()
        for nxt in graph[state]:
            if nxt not in reached:
                reached.add(nxt)
                pending.append(nxt)
    return reached


def gen_kill(defined, owner):
    last = {owner[label]: label for label in defined}
    gen = set(last.values())
    kill = {label for label, var in owner.items() if var in last and label not in gen}
    return gen, kill


def reachable_definitions(graph, entry, assignments, owner):
    reachable = reach_from(graph, entry)
    preds = {b: {p for p in reachable if b in graph[p]} for b in reachable}
    ins = {b: set() for b in reachable}
    outs = {b: set() for b in reachable}
    pending = deque(b for b in graph if b in reachable)
    while pending:
        block = pending.popleft()
        ins[block] = set().union(*(outs[p] for p in preds[block]))
        gen, kill = gen_kill(assignments.get(block, ()), owner)
        new = gen | (ins[block]-kill)
        assert outs[block] <= new
        if new != outs[block]:
            outs[block] = new
            pending.extend(graph[block])
    return ins, outs


def live_variables(graph, use, defined):
    ins = {b: set() for b in graph}
    outs = {b: set() for b in graph}
    while True:
        nxt_out = {b: set().union(*(ins[s] for s in succ)) for b, succ in graph.items()}
        nxt_in = {b: use[b] | (val-defined[b]) for b, val in nxt_out.items()}
        assert all(ins[b] <= nxt_in[b] for b in graph)
        if (ins, outs) == (nxt_in, nxt_out):
            return ins, outs
        ins, outs = nxt_in, nxt_out


def ordered(d):
    return {k: sorted(v) for k, v in sorted(d.items())}


def interval_hull(p, q):
    return min(p[0], q[0]), max(p[1], q[1])


def branch_interval(interval, threshold):
    lower, upper = interval
    return (lower, min(upper, threshold-1)), (max(lower, threshold), upper)


def label(n, *items):
    print(f'SA-E{n:02d}', *items)


def main():
    graph = {'E': ('H',), 'H': ('L', 'R'), 'L': ('H',), 'R': ()}
    ins, outs = reachable_definitions(graph, 'E', {'E': ('d0',), 'L': ('d1',)}, {'d0': 'x', 'd1': 'x'})
    assert ins['H'] == ins['R'] == {'d0', 'd1'} and outs['L'] == {'d1'}
    print('Example', ordered(ins), ordered(outs))

    graph = {'A': ('B',), 'B': ('C', 'D'), 'C': ('B',), 'D': ('E',), 'E': ()}
    edges = [(a, b) for a, succ in graph.items() for b in succ]
    preds = [x for x, y in edges if y == 'B']
    assert len(graph) == len(edges) == 5 and preds == ['A', 'C']
    assert not graph['E'] and len(reach_from(graph, 'A')) == 5
    label(1, edges, preds, graph['E'])

    owner = {d: d[0] for d in ('x0', 'x1', 'x2', 'y0', 'y1', 'z0')}
    gen, kill = gen_kill(('x1', 'y1', 'x2'), owner)
    incoming = {'x0', 'y0', 'z0'}
    assert gen == {'x2', 'y1'} and kill == {'x0', 'x1', 'y0'}
    result = gen | (incoming-kill)
    assert result == {'x2', 'y1', 'z0'}
    label(2, sorted(gen), sorted(kill), sorted(result))

    graph = {'E': ('L', 'R'), 'L': ('J',), 'R': ('J',), 'J': ()}
    assignments = {'E': ('d0',), 'L': ('d1',), 'R': ('d2',)}
    ins, outs = reachable_definitions(graph, 'E', assignments, {'d0': 'x', 'd1': 'x', 'd2': 'y'})
    assert outs['L'] == {'d1'} and outs['R'] == {'d0', 'd2'} and ins['J'] == {'d0', 'd1', 'd2'}
    label(3, ordered(outs), sorted(ins['J']))

    graph = {0: (1,), 1: (2, 3), 2: (1,), 3: ()}
    use = {0: set(), 1: {'z'}, 2: {'x', 'y'}, 3: {'x'}}
    defined = {0: {'x', 'y'}, 1: set(), 2: {'x', 'y'}, 3: set()}
    ins, outs = live_variables(graph, use, defined)
    assert ins == {0: {'z'}, 1: {'x', 'y', 'z'}, 2: {'x', 'y', 'z'}, 3: {'x'}}
    label(4, ordered(ins), ordered(outs))

    branches = [{ 'a', var } for var in ('b', 'c')]
    possible, definite = set.union(*branches), set.intersection(*branches)
    assert possible == {'a', 'b', 'c'} and definite == {'a'}
    label(5, sorted(possible), sorted(definite), 'b' in definite)

    graph = {'E': ('H',), 'H': ('L', 'X'), 'L': ('H',), 'X': (), 'U': ('H',)}
    definitions = {'E': ('d0', 'd1'), 'L': ('d2',), 'U': ('d3',)}
    owner = {'d0': 'x', 'd1': 'y', 'd2': 'x', 'd3': 'x'}
    ins, outs = reachable_definitions(graph, 'E', definitions, owner)
    expected = {'d0', 'd1', 'd2'}
    assert all(ins[b] == expected for b in ('H', 'L', 'X'))
    assert outs['H'] == outs['X'] == expected and outs['L'] == {'d1', 'd2'}
    assert 'U' not in outs and all('d3' not in val for val in outs.values())
    label(6, ordered(ins), ordered(outs))

    unknown = 'unknown'
    x = [1, 3]
    abstracts = {'x': unknown}
    abstracts['y'] = 4-abstracts['x'] if isinstance(abstracts['x'], int) else unknown
    abstracts['z'] = abstracts['x']+abstracts['y'] if all(isinstance(v, int) for v in abstracts.values()) else unknown
    feasible = [(val, 4-val, val+(4-val)) for val in x]
    assert abstracts == dict.fromkeys(('x', 'y', 'z'), unknown)
    assert feasible == [(1, 3, 4), (3, 1, 4)]
    label(7, abstracts, feasible)

    a, b = branch_interval((1, 8), 5)
    left, right = [tuple(2*x-3 for x in interval) for interval in (a, b)]
    hull = interval_hull(left, right)
    concrete = {2*x-3 for x in range(1, 9)}
    assert (a, b, left, right, hull) == ((1, 4), (5, 8), (-1, 5), (7, 13), (-1, 13))
    assert 6 not in concrete and hull[0] <= 6 <= hull[1] and all(hull[0] <= v <= hull[1] for v in concrete)
    label(8, a, b, left, right, hull, sorted(concrete))

    def update(interval):
        body_in, exit_interval = branch_interval(interval, 10)
        body_out = tuple(x+1 for x in body_in)
        return body_in, body_out, exit_interval

    old, new = (0, 0), (0, 1)
    widened = old[0], inf if new[1] > old[1] else old[1]
    body_in, body_out, exit_interval = update(widened)
    candidate = interval_hull(old, body_out)
    _, back, narrow_exit = update(candidate)
    assert widened == (0, inf) and (body_in, body_out, exit_interval) == ((0, 9), (1, 10), (10, inf))
    assert candidate == (0, 10) == interval_hull(old, back) and narrow_exit == (10, 10)
    label(9, widened, body_in, body_out, exit_interval, candidate, narrow_exit)

    tag = 'UNTRUSTED_DISPLAY'
    tags = {'raw': {tag}}
    tags['backup'] = tags['raw'].copy()
    tags['label'] = tags['raw']-{tag}
    reports = [var for var in ('label', 'backup') if tag in tags[var]]
    assert reports == ['backup'] and 'label' not in reports and tags['raw'] == {tag}
    label(10, ordered(tags), reports)

    facts = {flag: 10 if flag else 20 for flag in (False, True)}
    explicit_label = set()
    control_sensitive = facts[True] != facts[False]
    assert facts == {False: 20, True: 10} and not explicit_label and control_sensitive
    label(11, facts, explicit_label, control_sensitive)

    x = (-2, 0, 2)
    y = [v+1 for v in x]
    bounds = (min(y)-max(x), max(y)-min(x))
    concrete = [b-a for a, b in zip(x, y)]
    assert bounds == (-3, 5) and concrete == [1, 1, 1]
    label(12, bounds, concrete)


if __name__ == '__main__':
    main()
