"""Recompute traces, bounds, and assertion examples for the integer language."""
from itertools import product


SKIP = ('skip',)
ABORT = ('abort',)


class Stuck(Exception):
    pass


class Inconclusive(Exception):
    pass


def assign(x, expr):
    return 'set', x, expr


def seq(first, second):
    return 'seq', first, second


def choice(test, yes, no):
    return 'if', test, yes, no


def loop(test, body):
    return 'while', test, body


def small(command, store):
    tag, *args = command
    if tag == 'set':
        name, expr = args
        return SKIP, {**store, name: expr(store)}
    if tag == 'seq':
        first, second = args
        if first == SKIP:
            return second, store
        reduced, updated = small(first, store)
        return seq(reduced, second), updated
    if tag == 'if':
        test, yes, no = args
        return (yes if test(store) else no), store
    if tag == 'while':
        test, body = args
        return choice(test, seq(body, command), SKIP), store
    raise Stuck(command)


def run_small(command, store, fuel=100):
    trace = [(command, store)]
    while command != SKIP:
        if len(trace) > fuel:
            return 'unknown', trace
        try:
            command, store = small(command, store)
        except Stuck:
            return 'stuck', trace
        trace.append((command, store))
    return 'done', trace


def big(command, store, fuel=100):
    visited_loops = []

    def evaluate(cmd, state):
        nonlocal fuel
        if fuel == 0:
            raise Inconclusive
        fuel -= 1
        tag, *args = cmd
        if tag == 'skip':
            return state
        if tag == 'set':
            var, expr = args
            return {**state, var: expr(state)}
        if tag == 'seq':
            left, right = args
            return evaluate(right, evaluate(left, state))
        if tag == 'if':
            pred, yes, no = args
            return evaluate(yes if pred(state) else no, state)
        if tag == 'while':
            pred, body = args
            visited_loops.append((state, pred(state)))
            return evaluate(cmd, evaluate(body, state)) if pred(state) else state
        raise Stuck(cmd)

    try:
        return 'done', evaluate(command, store), visited_loops
    except Inconclusive:
        return 'unknown', None, visited_loops
    except Stuck:
        return 'stuck', None, visited_loops


def label(num, *items):
    print(f'PS-E{num:02d}', *items)


def main():
    dec = assign('x', lambda s: s['x']-1)
    positive = lambda s: s['x'] > 0
    cmd = loop(positive, seq(assign('y', lambda s: s['y']+2*s['x']), dec))
    status, final, heads = big(cmd, {'x': 4, 'y': 1})
    assert status == 'done' and final == {'x': 0, 'y': 21}
    assert [tuple(s.values()) for s, _ in heads] == [(4, 1), (3, 9), (2, 15), (1, 19), (0, 21)]
    assert all(s['y']+s['x']*(s['x']+1) == 21 for s, _ in heads)
    print('Example', heads, final)

    left = assign('x', lambda s: s['y'])
    right = assign('y', lambda s: s['x']+1)
    start = {'x': 2, 'y': 5}
    middle, sequential = big(left, start)[1], big(seq(left, right), start)[1]
    simultaneous = big(left, start)[1] | {'y': big(right, start)[1]['y']}
    assert (middle, sequential, simultaneous) == (
        {'x': 5, 'y': 5}, {'x': 5, 'y': 6}, {'x': 5, 'y': 3})
    label(1, middle, sequential, simultaneous)

    change_y = assign('y', lambda s: 3*s['x'])
    cmd = seq(assign('x', lambda s: s['x']+2), change_y)
    status, trace = run_small(cmd, {'x': -1, 'y': 4})
    assert status == 'done' and [c for c, _ in trace] == [cmd, seq(SKIP, change_y), change_y, SKIP]
    assert [tuple(s.values()) for _, s in trace] == [(-1, 4), (1, 4), (1, 4), (1, 3)]
    label(2, [tuple(s.values()) for _, s in trace], len(trace)-1)

    cmd = loop(lambda s: s['n'] > 0, seq(
        assign('a', lambda s: s['a']+3), assign('n', lambda s: s['n']-1)))
    status, final, heads = big(cmd, {'n': 3, 'a': 2})
    assert status == 'done' and final == {'n': 0, 'a': 11}
    assert [tuple(s.values()) for s, _ in heads] == [(3, 2), (2, 5), (1, 8), (0, 11)]
    assert [test for _, test in heads] == [True, True, True, False]
    label(3, heads)

    cmd = loop(positive, assign('x', lambda s: s['x']+2))
    start = {'x': 1}
    stuck, abort_trace = run_small(ABORT, start)
    unknown, trace = run_small(cmd, start, 8)
    assert stuck == 'stuck' and len(abort_trace) == 1 and unknown == 'unknown'
    assert trace[4] == (cmd, {'x': 3}) and trace[8] == (cmd, {'x': 5})
    label(4, stuck, unknown, trace[4][1], trace[8][1])

    cond = choice(lambda s: s['x'] < 0, seq(
        assign('x', lambda s: -s['x']), assign('y', lambda s: s['x']+2)),
        assign('y', lambda s: s['x']-2))
    results = [big(cond, {'x': x, 'y': 9})[1] for x in (-3, 3, 0)]
    assert results == [{'x': 3, 'y': 5}, {'x': 3, 'y': 1}, {'x': 0, 'y': -2}]
    label(5, results)

    def approx(k, x, a):
        if k == 0:
            return None
        if x <= 0:
            return x, a
        return approx(k-1, x-2, a+x)

    values = [approx(k, 3, 0) for k in range(4)]
    assert values == [None, None, None, (-1, 4)]
    assert approx(1, 0, 7) == (0, 7)
    label(6, values, approx(1, 0, 7))

    cmd = seq(assign('x', lambda s: s['x']+3), assign('y', lambda s: s['x']-s['y']))
    outputs = [big(cmd, {'x': x, 'y': 1})[1] for x in (2, 1)]
    for x, y in product(range(-4, 5), repeat=2):
        assert (big(cmd, {'x': x, 'y': y})[1]['y'] >= 4) == (x-y >= 1)
    assert outputs == [{'x': 5, 'y': 4}, {'x': 4, 'y': 3}]
    label(7, outputs, 'substitution checked on the integer test grid')

    cmd = loop(lambda s: s['t'] < s['n'], seq(
        assign('a', lambda s: s['a']+2*s['t']+1), assign('t', lambda s: s['t']+1)))
    outcomes = []
    for n in range(6):
        status, state, heads = big(cmd, {'t': 0, 'a': 0, 'n': n})
        assert status == 'done' and [n-s['t'] for s, _ in heads] == list(range(n, -1, -1))
        assert state['a'] == n**2 and all(s['a'] == s['t']**2 for s, _ in heads)
        outcomes.append((state['t'], state['a']))
    assert outcomes[4] == (4, 16)
    label(8, outcomes[4])

    cmd = loop(lambda s: s['k'] != 0, assign('k', lambda s: s['k']+1))
    done, state, heads = big(cmd, {'k': -2})
    assert done == 'done' and state == {'k': 0} and [s['k'] for s, _ in heads] == [-2, -1, 0]
    unknown, _, prefix = big(cmd, {'k': 2}, 20)
    assert unknown == 'unknown' and all(s['k'] > 0 and test for s, test in prefix)
    label(9, heads, [s['k'] for s, _ in prefix])

    cmd = loop(positive, seq(assign('y', lambda s: 2*s['y']), dec))
    start = {'x': 2, 'y': 3}
    small_done, trace = run_small(cmd, start)
    big_done, result, heads = big(cmd, start)
    assert small_done == big_done == 'done'
    assert result == trace[-1][1] == {'x': 0, 'y': 12} and len(trace)-1 == 14
    assert [tuple(s.values()) for s, _ in heads] == [(2, 3), (1, 6), (0, 12)]
    label(10, len(trace)-1, result)

    c1 = seq(assign('x', lambda s: s['x']+2), assign('x', lambda s: s['x']+3))
    c2 = assign('x', lambda s: s['x']+5)
    start = {'x': 4, 'y': 7}
    traces = [run_small(c, start)[1] for c in (c1, c2)]
    heads = [t[1][1]['x'] for t in traces]
    assert heads == [6, 9] and [len(t)-1 for t in traces] == [3, 1]
    assert all(t[-1][1] == {'x': 9, 'y': 7} for t in traces)
    label(11, heads, [len(t)-1 for t in traces], traces[0][-1][1])

    start = {'x': -3, 'y': 9}
    commands = (cond, seq(SKIP, cond), seq(cond, SKIP))
    results = [big(c, start)[1] for c in commands]
    assert results == [{'x': 3, 'y': 5}]*3
    assert all(big(c, start)[0] == 'stuck' for c in (ABORT, seq(SKIP, ABORT), seq(ABORT, SKIP)))
    label(12, results)


if __name__ == '__main__':
    main()
