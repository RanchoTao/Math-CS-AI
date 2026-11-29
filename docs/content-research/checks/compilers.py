"""Cross-check an expression compiler and the numerical answers in its lesson."""

from itertools import product
from operator import add, mul, sub
import re


token_pattern = re.compile(r'(?P<name>[a-zA-Z_][a-zA-Z_0-9]*)|(?P<int>[0-9]+)|(?P<symbol>[-+*=()])|(?P<space>\s+)')
precedence = {'+': 1, '-': 1, '*': 2}
opcodes = {'+': 'ADD', '-': 'SUB', '*': 'MUL'}
operations = {'+': add, '-': sub, '*': mul}
target_operations = {'ADD': add, 'SUB': sub, 'MUL': mul}


def scan(text):
    tokens = []
    position = 0
    while position < len(text):
        match = token_pattern.match(text, position)
        if match is None:
            raise ValueError(f'unknown character at {position}')
        if match.lastgroup != 'space':
            tokens.append((match.lastgroup, match.group()))
        position = match.end()
    return tokens


def parse(text):
    tokens = scan(text) + [('eof', '')]
    position = 0

    def expression(min_precedence=0):
        nonlocal position
        kind, value = tokens[position]
        position += 1
        if kind == 'int':
            left = int(value)
        elif kind == 'name':
            left = value
        elif value == '(':
            left = expression()
            if tokens[position][1] != ')':
                raise ValueError('unclosed parenthesis')
            position += 1
        else:
            raise ValueError('expected an atom')
        while True:
            symbol = tokens[position][1]
            priority = precedence.get(symbol, -1)
            if priority < min_precedence:
                return left
            position += 1
            right = expression(priority + 1)
            left = (symbol, left, right)

    ast = expression()
    if tokens[position][0] != 'eof':
        raise ValueError('unexpected trailing token')
    return ast


def evaluate(ast, environment):
    if type(ast) is int:
        return ast
    if isinstance(ast, str):
        return environment[ast]
    symbol, left, right = ast
    return operations[symbol](evaluate(left, environment), evaluate(right, environment))


def infer(ast, type_environment):
    if type(ast) is int:
        return int
    if isinstance(ast, str):
        return type_environment[ast]
    _, left, right = ast
    for slot, operand in (('left', left), ('right', right)):
        if infer(operand, type_environment) is not int:
            raise TypeError(f'{slot} operand must be integer')
    return int


def compile_code(ast):
    if type(ast) is int:
        return [('PUSH', ast)]
    if isinstance(ast, str):
        return [('LOAD', ast)]
    op, left, right = ast
    return [*compile_code(left), *compile_code(right), (opcodes[op], None)]


def run(code, environment=None, initial=(), reverse_at=None):
    stack, trace = list(initial), []
    environment = {} if environment is None else environment
    for index, (op, argument) in enumerate(code, 1):
        if op == 'PUSH':
            stack.append(argument)
        elif op == 'LOAD':
            stack.append(environment[argument])
        else:
            if len(stack) < 2:
                raise ValueError(f'underflow at {index}')
            right, left = stack.pop(), stack.pop()
            operands = (right, left) if index == reverse_at else (left, right)
            stack.append(target_operations[op](*operands))
        trace.append(tuple(stack))
    return tuple(stack), trace


def fold(ast):
    if not isinstance(ast, tuple):
        return ast
    op, left, right = ast
    folded = op, fold(left), fold(right)
    if all(type(operand) is int for operand in folded[1:]):
        return evaluate(folded, {})
    return folded


def op_count(ast):
    return 1 + sum(op_count(child) for child in ast[1:]) if isinstance(ast, tuple) else 0


def successors_from(start, graph):
    reachable, pending = set(), [start]
    while pending:
        item = pending.pop()
        if item not in reachable:
            reachable.add(item)
            pending.extend(graph.get(item, ()))
    return reachable


def main():
    lesson = parse('(a+3)*(8-b)')
    code = compile_code(lesson)
    final, trace = run(code, {'a': 1, 'b': 2})
    deepest = max(map(len, trace))
    assert len(code) == 7 and deepest == 3 and final == (24,)
    assert trace == [(1,), (1, 3), (4,), (4, 8), (4, 8, 2), (4, 6), (24,)]
    print('Lesson example:', code, trace, 'max depth', deepest)

    tokens = scan('base12=9+(x_2*4)')
    assert [value for _, value in tokens] == ['base12', '=', '9', '+', '(', 'x_2', '*', '4', ')']
    assert len(tokens) == 9 and tokens == scan('base12 = 9 + (x_2 * 4)')
    try:
        scan('a@2')
    except ValueError as error:
        assert str(error) == 'unknown character at 1'
        print('CP-E01:', tokens, str(error))
    else:
        raise AssertionError('unknown character accepted')

    left = parse('6-2-1*3')
    right = ('-', 6, ('-', 2, ('*', 1, 3)))
    assert left == ('-', ('-', 6, 2), ('*', 1, 3))
    assert evaluate(left, {}) == 1 and evaluate(right, {}) == 7
    print('CP-E02:', left, 1, 7)

    type_env = {'count': int, 'enabled': bool}
    try:
        infer(parse('count+enabled'), type_env)
    except TypeError as error:
        assert str(error) == 'right operand must be integer'
        assert infer(parse('count+0'), type_env) is int
        print('CP-E03:', str(error), '; valid expression has integer type')
    else:
        raise AssertionError('invalid right operand accepted')

    x, y = 3, 4
    t0 = y + 2
    t1 = x * t0
    t2 = t1 - 3
    assert (t0, t1, t2) == (6, 18, 15)
    assert t2 == evaluate(parse('x*(y+2)-3'), {'x': x, 'y': y})
    print('CP-E04:', t0, t1, t2)

    graph = {'E': ('T', 'F'), 'T': ('J',), 'F': ('J',)}
    paths = [(('E', 'T', 'J'), n + 2) if n < 3 else (('E', 'F', 'J'), n - 1) for n in (1, 5)]
    assert sum(map(len, graph.values())) == 4
    assert paths == [(('E', 'T', 'J'), 3), (('E', 'F', 'J'), 4)]
    assert all(end in graph[start] for path, _ in paths for start, end in zip(path, path[1:]))
    print('CP-E05:', graph, paths)

    before = parse('(2+3)*(x-(4-1))')
    after = fold(before)
    assert after == parse('5*(x-3)')
    assert (op_count(before), op_count(after)) == (4, 2)
    assert evaluate(before, {'x': 7}) == evaluate(after, {'x': 7}) == 20
    print('CP-E06:', after, '4 -> 2 operation nodes; result 20')

    count = 0

    def pulse():
        nonlocal count
        count += 1
        return 6

    unchanged = (0 * pulse(), count)
    count = 0
    rewritten = (0, count)
    assert unchanged == (0, 1) and rewritten == (0, 0)
    print('CP-E07:', unchanged, rewritten)

    code8 = compile_code(parse('9-(4-1)'))
    assert code8 == [('PUSH', 9), ('PUSH', 4), ('PUSH', 1), ('SUB', None), ('SUB', None)]
    proper, _ = run(code8)
    mutant, _ = run(code8, reverse_at=5)
    assert proper == (6,) and mutant == (-6,)
    print('CP-E08:', proper, mutant)

    try:
        run([('PUSH', 2), ('ADD', None)])
    except ValueError as error:
        assert str(error) == 'underflow at 2'
        unbalanced, _ = run([('PUSH', 2), ('PUSH', 3)])
        assert unbalanced == (2, 3)
        print('CP-E09:', str(error), 'other program final depth', len(unbalanced))
    else:
        raise AssertionError('missing underflow')

    code10 = compile_code(parse('2*(a-1)'))
    observed = [run(code10, {'a': a}, initial=(99,))[0] for a in (4, -3)]
    assert observed == [(99, 6), (99, -8)]
    print('CP-E10:', code10, observed)

    blocks = {'start': ('ready',), 'spare': ('ready',), 'ready': ()}
    reachable = successors_from('start', blocks)
    assert reachable == {'start', 'ready'} and set(blocks) - reachable == {'spare'}
    answer_by_block = {'ready': 4}
    assert answer_by_block[blocks['start'][0]] == 4
    print('CP-E11:', sorted(reachable), 'return 4')

    reference = parse('a-b')
    generated = compile_code(reference)
    environments = [dict(a=a, b=b) for a, b in product(range(-2, 3), repeat=2)]
    mismatches = []
    for env in environments:
        correct = evaluate(reference, env)
        assert run(generated, env)[0] == (correct,)
        if run(generated, env, reverse_at=3)[0] != (correct,):
            mismatches.append((env['a'], env['b']))
    assert len(environments) == 25 and len(mismatches) == 20 and (0, 1) in mismatches
    print('CP-E12:', len(environments), 'cases;', len(mismatches), 'mismatches')

    expressions = ['a-b', 'a-b-1', 'a-(b-1)', 'a*(b+3)', '(2+3)*(a-(4-1))']
    cases = 0
    for source, env in product(expressions, environments):
        tree = parse(source)
        value = evaluate(tree, env)
        assert run(compile_code(tree), env, (99, 101))[0] == (99, 101, value)
        assert run(compile_code(fold(tree)), env)[0] == (value,)
        cases += 1
    try:
        run(compile_code(parse('missing+1')), {})
    except KeyError as error:
        assert error.args == ('missing',)
    else:
        raise AssertionError('unknown variable accepted')
    print('Project:', cases, 'differential checks; unknown binding rejected')


if __name__ == '__main__':
    main()
