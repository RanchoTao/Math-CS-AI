"""Execute the examples, test the language rules and print all exercise results."""

from dataclasses import dataclass
from fractions import Fraction


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError(f'{label} expected {expected!r}, got {actual!r}')
    print(f'{label}: {actual}')


def lookup(frame, name):
    while frame is not None:
        bindings, frame = frame
        if name in bindings:
            return bindings[name]
    raise NameError(name)


@dataclass
class Closure:
    parameter: str
    body: object
    defining_frame: tuple | None


@dataclass
class Thunk:
    expression: object
    frame: tuple | None
    cached: bool = False
    value: object = None


class Interpreter:
    def __init__(self, scope='lexical', mode='value'):
        self.scope = scope
        self.mode = mode
        self.ticks = 0

    def force(self, value):
        if not isinstance(value, Thunk):
            return value
        if value.cached:
            return value.value
        result = self.evaluate(value.expression, value.frame)
        if self.mode == 'need':
            value.cached = True
            value.value = result
        return result

    def evaluate(self, expr, frame=None):
        if isinstance(expr, int):
            return expr
        if isinstance(expr, str):
            return self.force(lookup(frame, expr))
        tag, *operands = expr
        if tag in ('+', '-', '/'):
            left, right = [self.evaluate(operand, frame) for operand in operands]
            if tag == '+':
                return left + right
            if tag == '-':
                return left - right
            return Fraction(left, right)
        if tag == 'text':
            return operands[0]
        if tag == 'if0':
            condition, yes, no = operands
            branch = yes if self.evaluate(condition, frame) == 0 else no
            return self.evaluate(branch, frame)
        if tag == 'tick':
            self.ticks += 1
            return self.evaluate(operands[0], frame)
        if tag == 'let':
            name, init, body = operands
            value = self.evaluate(init, frame)
            return self.evaluate(body, ({name: value}, frame))
        if tag == 'lambda':
            parameter, body = operands
            return Closure(parameter, body, frame)
        if tag == 'call':
            operator, operand = operands
            function = self.evaluate(operator, frame)
            if self.mode == 'value':
                argument = self.evaluate(operand, frame)
            else:
                argument = Thunk(operand, frame)
            parent = function.defining_frame if self.scope == 'lexical' else frame
            return self.evaluate(function.body, ({function.parameter: argument}, parent))
        raise ValueError(tag)


def read_outcome(expr, **options):
    interpreter = Interpreter(**options)
    try:
        return interpreter.evaluate(expr), interpreter.ticks
    except (NameError, TypeError, ZeroDivisionError) as error:
        return type(error).__name__, interpreter.ticks


def mark_and_sweep(heap, roots):
    marked = set()
    pending = list(roots)
    while pending:
        current = pending.pop()
        if current in marked:
            continue
        marked.add(current)
        pending.extend(heap[current])
    return marked, set(heap) - marked


def infer(expr):
    if isinstance(expr, int):
        return 'int'
    kind, *operands = expr
    if kind == 'text':
        return 'text'
    if kind == '+':
        if [infer(operand) for operand in operands] != ['int', 'int']:
            raise TypeError('non-integer addition')
        return 'int'
    if kind == 'if0':
        condition, yes, no = operands
        if infer(condition) != 'int':
            raise TypeError('non-integer condition')
        yes_type, no_type = infer(yes), infer(no)
        if yes_type != no_type:
            raise TypeError('different branch types')
        return yes_type
    raise ValueError(kind)


def main():
    def native_factory(offset):
        return lambda n: offset + n

    make = ('lambda', 'offset', ('lambda', 'n', ('+', 'offset', 'n')))
    example = ('let', 'make', make, ('let', 'f', ('call', 'make', 8),
               ('let', 'offset', 30, ('call', 'f', ('-', 'offset', 25)))))
    offset_at_call = 30
    native_result = native_factory(8)(offset_at_call - 25)
    check('Lesson | native Python, lexical interpreter, dynamic interpreter, argument',
          (native_result, read_outcome(example)[0], read_outcome(example, scope='dynamic')[0],
           offset_at_call - 25),
          (13, 13, 35, 5))

    shadow = ('let', 'a', 7, ('let', 'add', ('lambda', 'n', ('+', 'n', 'a')),
                            ('let', 'a', 20, ('call', 'add', 6))))
    scope_results = read_outcome(shadow)[0], read_outcome(shadow, scope='dynamic')[0]
    check('PL-E01 | lexical and dynamic', scope_results, (13, 26))

    step = ('lambda', 'seed', ('lambda', 'v', ('-', 'seed', 'v')))
    pair_env = ({'f': Interpreter().evaluate(('call', step, 10)),
                 'g': Interpreter().evaluate(('call', step, 4))}, None)
    evaluator = Interpreter()
    first = evaluator.evaluate(('call', 'f', 3), pair_env)
    second = evaluator.evaluate(('call', 'g', -2), pair_env)
    check('PL-E02 | f(3), g(-2), difference', (first, second, first - second), (7, 6, 1))

    outer = ({'a': 1, 'b': 8}, None)
    inner = ({'a': 4}, outer)
    try:
        lookup(inner, 'c')
    except NameError as error:
        missing = str(error)
    else:
        raise AssertionError('PL-E03 accepted an unbound name')
    check('PL-E03 | a, b, missing binding, inner zero',
          (lookup(inner, 'a'), lookup(inner, 'b'), missing, lookup(({'a': 0}, outer), 'a')),
          (4, 8, 'c', 0))

    argument = ('+', 'y', 3)
    trace = ('let', 'y', 4, ('let', 'f', ('lambda', 'z', ('+', 'y', 'z')),
                            ('let', 'y', 90, ('call', 'f', argument))))
    caller_argument = evaluator.evaluate(argument, ({'y': 90}, None))
    mistaken_argument = evaluator.evaluate(argument, ({'y': 4}, None))
    check('PL-E04 | expected result, caller argument, two wrong-rule outputs',
          (read_outcome(trace)[0], caller_argument, read_outcome(trace, scope='dynamic')[0],
           mistaken_argument + 4),
          (97, 93, 183, 11))

    modes = ('value', 'name', 'need')
    unused_error = ('call', ('lambda', 'unused', 7), ('/', 4, 0))
    errors = tuple(read_outcome(unused_error, mode=mode)[0] for mode in modes)
    check('PL-E05 | outcomes for value/name/need', errors, ('ZeroDivisionError', 7, 7))

    twice = ('call', ('lambda', 'x', ('+', 'x', 'x')), ('tick', 6))
    unused = ('call', ('lambda', 'x', 9), ('tick', 6))
    times_twice = tuple(read_outcome(twice, mode=mode) for mode in modes)
    times_unused = tuple(read_outcome(unused, mode=mode) for mode in modes)
    check('PL-E06 | used twice and unused (result, ticks) by each mode',
          (times_twice, times_unused),
          (((12, 1), (12, 2), (12, 1)), ((9, 1), (9, 0), (9, 0))))

    broken = ('/', 3, 0)
    conditional = ('if0', 0, 9, broken)
    projection = ('call', ('call', ('lambda', 'a', ('lambda', 'b', 'a')), 9), broken)
    check('PL-E07 | conditional vs strict function',
          (read_outcome(conditional)[0], read_outcome(projection)[0]), (9, 'ZeroDivisionError'))

    names = {'x': 0, 'y': 0}
    store = [3]
    names['z'] = len(store)
    store.append(store[names['y']] + 1)
    store[names['y']] = 9
    modified = tuple(store[names[name]] for name in 'xyz')
    names['y'] = len(store)
    store.append(2)
    rebound = tuple(store[names[name]] for name in 'xyz')
    check('PL-E08 | after write and after rebinding', (modified, rebound), ((9, 9, 4), (9, 2, 4)))

    heap = {'A': ['B', 'C'], 'B': ['D'], 'C': ['A'], 'D': [], 'E': ['F'], 'F': ['E'], 'G': ['D']}
    reachable, collect = mark_and_sweep(heap, ['A'])
    new_reachable, _ = mark_and_sweep(heap, ['E'])
    cycle_counts = tuple(sum(target in edges for edges in heap.values()) for target in ['E', 'F'])
    check('PL-E09 | marks, garbage, internal cycle counts and changed roots',
          (sorted(reachable), sorted(collect), cycle_counts, sorted(new_reachable)),
          (['A', 'B', 'C', 'D'], ['E', 'F', 'G'], (1, 1), ['E', 'F']))

    small_heap = {'P': ['Q'], 'Q': ['P'], 'R': ['Q'], 'S': []}
    for roots, marked, garbage in [(['R', 'R'], ['P', 'Q', 'R'], ['S']),
                                    ([], [], ['P', 'Q', 'R', 'S'])]:
        check(f'PL-E10 | roots {roots}', tuple(map(sorted, mark_and_sweep(small_heap, roots))),
              (marked, garbage))

    static_case = ('if0', 0, ('+', 2, 3), ('+', ('text', 'red'), 1))
    try:
        infer(static_case)
    except TypeError as error:
        static_diagnostic = str(error)
    else:
        raise AssertionError('PL-E11 incorrectly accepted the else branch')
    check('PL-E11 | type diagnostic and direct result',
          (static_diagnostic, read_outcome(static_case)[0]), ('non-integer addition', 5))

    check('PL-E12 | scope, unused error, repeated evaluations',
          (scope_results, errors[:2], times_twice[1:]),
          ((13, 26), ('ZeroDivisionError', 7), ((12, 2), (12, 1))))
    check('Project | unbound variable in all modes',
          [read_outcome('outside', mode=mode)[0] for mode in modes], ['NameError'] * 3)
    print('PASS: worked example, all 12 exercises and interpreter project checks')


if __name__ == '__main__':
    main()
