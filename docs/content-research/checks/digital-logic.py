"""Recompute the digital logic lesson, exercises, and counter checks."""

from fractions import Fraction
from itertools import product


def nand(a, b):
    return 1 - (a & b)


def full_adder(a, b, carry):
    p = a ^ b
    return p ^ carry, (a & b) | (p & carry)


def ripple_add(a, b, carry, width):
    output = 0
    trace = []
    for i in range(width):
        a_bit, b_bit = (a >> i) & 1, (b >> i) & 1
        sum_bit, next_carry = full_adder(a_bit, b_bit, carry)
        trace.append((a_bit, b_bit, carry, sum_bit, next_carry))
        output |= sum_bit << i
        carry = next_carry
    return output, carry, trace


def check_complete_addition(a, b, carry, result):
    low, high, trace = result
    assert (high << len(trace)) + low == a + b + carry
    assert all(x + y + c_in == digit + 2 * c_out for x, y, c_in, digit, c_out in trace)


def column(values):
    return ''.join(map(str, values))


full_truth_table = []
for a, b, c in product((0, 1), repeat=3):
    s, outgoing = full_adder(a, b, c)
    quotient, remainder = divmod(a + b + c, 2)
    assert (outgoing, s) == (quotient, remainder)
    assert outgoing == ((a & b) | (a & c) | (b & c))
    assert not ((a & b) & ((a ^ b) & c))
    full_truth_table.append((s, outgoing))
print(f"Derivation: all eight rows satisfy the integer contract and both carry formulas: {full_truth_table}")

lesson = ripple_add(0b1011, 0b0110, 0, 4)
check_complete_addition(0b1011, 0b0110, 0, lesson)
assert lesson == (1, 1, [(1, 0, 0, 1, 0), (1, 1, 0, 0, 1), (0, 1, 1, 0, 1), (1, 0, 1, 0, 1)])
lesson_total = (lesson[1] << 4) | lesson[0]
print(f"Lesson: low={lesson[0]:04b}, carry={lesson[1]}, total={lesson_total:b} ({lesson_total}), carries {[row[4] for row in lesson[2]]}")


spec_rows = list(product((0, 1), repeat=3))
inspection_lamp = [e & (a ^ b) for e, a, b in spec_rows]
assert inspection_lamp == [int(bool(e) and a != b) for e, a, b in spec_rows]
assert column(inspection_lamp) == '00000110'
print(f"DL-E01: {column(inspection_lamp)}")


true_rows = {'001', '100', '101', '110'}
canonical, reduced = [], []
for a, b, c in spec_rows:
    not_a, not_b, not_c = 1 - a, 1 - b, 1 - c
    canonical.append((not_a & not_b & c) | (a & not_b & not_c) | (a & not_b & c) | (a & b & not_c))
    reduced.append((not_b & c) | (a & not_c))
assert canonical == reduced == [int(column(row) in true_rows) for row in spec_rows]
assert reduced[spec_rows.index((0, 1, 1))] == 0 and (0 | 1) == 1
print(f"DL-E02: canonical and simplified output {column(reduced)}; row 011 rejects a OR c")


def nand_mux(select, a, b):
    inverse_select = nand(select, select)
    left, right = nand(a, inverse_select), nand(b, select)
    return nand(left, right)


mux_outputs = [nand_mux(s, a, b) for s, a, b in spec_rows]
assert mux_outputs == [b if s else a for s, a, b in spec_rows]
assert column(mux_outputs) == '00110101'
print(f"DL-E03: NAND-only multiplexer output {column(mux_outputs)}")


def decoder(enable, x, y):
    not_x, not_y = 1 - x, 1 - y
    lines = tuple(enable & term for term in (not_x & not_y, not_x & y, x & not_y, x & y))
    return lines, lines[1] | lines[2]


decode_columns = []
for enable, x, y in spec_rows:
    lines, z = decoder(enable, x, y)
    number = 2 * x + y
    assert lines == tuple(int(enable and i == number) for i in range(4))
    assert sum(lines) == enable and z == (enable & (x ^ y))
    decode_columns.append((column(lines), z))
assert decode_columns == [('0000', 0)] * 4 + [('1000', 0), ('0100', 1), ('0010', 1), ('0001', 0)]
print(f"DL-E04: {decode_columns}")


case = ripple_add(0b1101, 0b1011, 1, 4)
check_complete_addition(0b1101, 0b1011, 1, case)
assert case[:2] == (0b1001, 1)
assert [row[3] for row in case[2]] == [1, 0, 0, 1]
assert [row[4] for row in case[2]] == [1, 1, 1, 1]
case_total = (case[1] << 4) | case[0]
print(f"DL-E05: low={case[0]:04b}, carry={case[1]}, total={case_total:b} ({case_total}), trace={case[2]}")


def add4(a, b, carry):
    return ripple_add(a, b, carry, 4)[:2]


number_checked = 0
for a, b, carry in product(range(16), range(16), (0, 1)):
    expected_high, expected_low = divmod(a + b + carry, 16)
    assert add4(a, b, carry) == (expected_low, expected_high)
    number_checked += 1
assert number_checked == 512 and add4(14, 3, 1) == (2, 1)
print(f"DL-E06: {number_checked} rows; add4(14, 3, 1)={add4(14, 3, 1)}")


arrivals = {'c0': 0}
for i in range(4):
    arrivals[f'a{i}'] = arrivals[f'b{i}'] = 0
    gates = [
        (f'p{i}', 2, (f'a{i}', f'b{i}')),
        (f'g{i}', 1, (f'a{i}', f'b{i}')),
        (f'u{i}', 1, (f'p{i}', f'c{i}')),
        (f'c{i + 1}', 1, (f'g{i}', f'u{i}')),
        (f's{i}', 2, (f'p{i}', f'c{i}')),
    ]
    for output, delay, inputs in gates:
        arrivals[output] = max(arrivals[pin] for pin in inputs) + delay
carry_times = [arrivals[f'c{i}'] for i in range(1, 5)]
sum_times = [arrivals[f's{i}'] for i in range(4)]
assert carry_times == sum_times == [4, 6, 8, 10]
print(f"DL-E07: carry and sum stable bounds {carry_times}, {sum_times} ns")


clock = [0, 1, 1, 0, 0, 1, 1, 0, 1]
data = [1, 1, 0, 0, 1, 0, 1, 1, 1]
positive_edges = [i for i in range(1, len(clock)) if (clock[i - 1], clock[i]) == (0, 1)]
q_values = [0]
for i in range(1, len(clock)):
    q_values.append(data[i] if i in positive_edges else q_values[-1])
assert positive_edges == [1, 5, 8]
assert q_values == [0, 1, 1, 1, 1, 0, 0, 0, 1]
print(f"DL-E08: edges {positive_edges}, output {q_values}")


def load_step(q, reset, load, data):
    if reset:
        return 0
    return data if load else q


def load_gate(q, reset, load, data):
    chosen = sum(nand_mux(load, (q >> i) & 1, (data >> i) & 1) << i for i in range(2))
    return chosen & (0b11 if not reset else 0)


for q, reset, load, data in product(range(4), (0, 1), (0, 1), range(4)):
    assert load_step(q, reset, load, data) == load_gate(q, reset, load, data)
q = 3
loaded = []
for event in [(0, 1, 2), (0, 0, 1), (1, 1, 3), (0, 1, 1), (0, 0, 0)]:
    q = load_step(q, *event)
    loaded.append(q)
assert loaded == [2, 2, 0, 1, 1]
print(f"DL-E09: register trace {loaded}; all 64 gate and transition combinations agree")


transitions = {('A', 0): 'A', ('B', 0): 'A', ('C', 0): 'A', ('A', 1): 'B', ('B', 1): 'C', ('C', 1): 'C'}
state = 'A'
state_trace = []
run = 0
lamp_trace = []
for bit in (1, 0, 1, 1, 1, 0, 1, 1, 0):
    state = transitions[state, bit]
    run = run + 1 if bit else 0
    state_trace.append(state)
    lamp_trace.append(int(state == 'C'))
    assert (state == 'C') == (run >= 2)
assert state_trace == list('BABCCABCA')
assert lamp_trace == [0, 0, 0, 1, 1, 0, 0, 1, 0]
print(f"DL-E10: states {state_trace}, lamp {lamp_trace}")


register_delays, logic_delays = (1, 2), (Fraction(1, 2), 7)
earliest = register_delays[0] + logic_delays[0]
latest = register_delays[1] + logic_delays[1]
setup_window = 2
hold_window = 2
period = 12
setup_slack = (period - setup_window) - latest
hold_slack = earliest - hold_window
assert (latest + setup_window, earliest, setup_slack, hold_slack) == (11, Fraction(3, 2), 1, Fraction(-1, 2))
print(f"DL-E11: setup bound {latest + setup_window} ns, setup slack {setup_slack} ns; hold slack {hold_slack} ns")


shift_input = [1, 0, 1, 1]
correct_shift, incorrect_shift = [], []
q1, q0 = 0, 0
for bit in shift_input:
    q1, q0 = q0, bit
    correct_shift.append((q1, q0))
    wrong_q0 = bit
    wrong_q1 = wrong_q0
    incorrect_shift.append((wrong_q1, wrong_q0))
assert correct_shift == [(0, 1), (1, 0), (0, 1), (1, 1)]
assert incorrect_shift == [(1, 1), (0, 0), (1, 1), (1, 1)]
assert correct_shift[0] != incorrect_shift[0] and correct_shift[-1] == incorrect_shift[-1]
print(f"DL-E12: same-edge update {correct_shift}, incorrect in-place update {incorrect_shift}")


def counter_gate(q, reset, enable):
    q1, q0 = q >> 1, q & 1
    hi = (1 - reset) & (q1 ^ (q0 & enable))
    lo = (1 - reset) & (q0 ^ enable)
    return 2 * hi + lo


states = list(product(range(4), (0, 1), (0, 1)))
for q, reset, enable in states:
    assert counter_gate(q, reset, enable) == (0 if reset else (q + enable) % 4)
q = 2
counter_trace = []
for reset, enable in [(1, 1), (0, 1), (0, 1), (0, 0), (0, 1), (0, 1), (0, 1), (1, 0)]:
    q = counter_gate(q, reset, enable)
    counter_trace.append(q)
assert counter_trace == [0, 1, 2, 2, 3, 0, 1, 0]
print(f"Project: all {len(states)} transitions pass, trace {counter_trace}")
