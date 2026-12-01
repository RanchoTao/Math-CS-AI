"""Check the teaching ISA, timing traces, addresses and memory exercises."""

from fractions import Fraction
from itertools import count


def effective_address(base, offset):
    return base + offset


def aligned(address):
    return address % 4 == 0


def execute(program, registers, memory, pc=0):
    registers = registers.copy()
    memory = memory.copy()
    for op, target, src, extra in program:
        if op == "ADD":
            registers[target] = registers[src] + registers[extra]
        elif op in ("LW", "SW"):
            address = effective_address(registers[src], extra)
            if not aligned(address):
                raise ValueError("unaligned word access")
            if op == "LW":
                registers[target] = memory[address]
            else:
                memory[address] = registers[target]
        else:
            raise ValueError(f"unknown instruction: {op}")
        pc += 4
    return registers, memory, pc


def sources(instruction):
    op, target, src, extra = instruction
    if op == "ADD":
        return {src, extra}
    if op == "LW":
        return {src}
    return {target, src}


def pipeline(program, shared_port=False):
    """Return accepted IF, first ID, EX, MEM, WB for each straight-line instruction."""
    table = []
    data_port_cycles = set()
    for i, instruction in enumerate(program):
        fetch = 1
        if table:
            last_fetch, _, last_ex, last_mem, _ = table[-1]
            fetch = max(last_fetch + 1, last_ex - 1)
        while shared_port and fetch in data_port_cycles:
            fetch += 1
        decode = fetch + 1
        ex = decode + 1
        if i and program[i - 1][0] == "LW" and program[i - 1][1] in sources(instruction):
            ex = max(ex, last_mem + 1)
        mem = ex + 1
        wb = ex + 2
        if instruction[0] in ("LW", "SW"):
            data_port_cycles.add(mem)
        table.append((fetch, decode, ex, mem, wb))
    return table


def fetch_addresses(left, right, limit):
    pc = 0
    trace = []
    for _ in range(limit):
        trace.append(pc)
        pc += 12 if pc == 4 and left == right else 4
    return trace


def average_memory_time(hit_time, hit_rate, extra_miss_time):
    return hit_time + (1 - hit_rate) * extra_miss_time


def cache_trace(addresses, line_count, block_bytes):
    tags = [None] * line_count
    result = []
    for address in addresses:
        block = address // block_bytes
        tag, line = divmod(block, line_count)
        hit = tags[line] == tag
        result.append((line, tag, hit))
        tags[line] = tag
    return result


def poll_then_read(status_values, ready_value):
    addresses = []
    for status in status_values:
        addresses.append(240)
        if status == 1:
            addresses.append(244)
            return addresses, ready_value, 0
    raise ValueError("no readiness event")


def main():
    indep_add = ("ADD", 3, 1, 2)
    for size in range(1, 65):
        independent = [("ADD", i + 3, 1, 2) for i in range(size)]
        timings = pipeline(independent)
        assert timings[-1][-1] == size + 4
        assert all(end - start == 4 for start, _, _, _, end in timings)
    print("lesson ideal pipeline: checked N+4 cycles for N=1..64")

    worked = [("LW", 2, 1, 8), ("ADD", 3, 2, 4)]
    final_state = execute(worked, {1: 40, 4: 7}, {48: 12}, pc=100)
    timing = pipeline(worked)
    assert final_state == ({1: 40, 4: 7, 2: 12, 3: 19}, {48: 12}, 108)
    assert timing == [(1, 2, 3, 4, 5), (2, 3, 5, 6, 7)]
    assert effective_address(40, 8) == 48
    assert timing[1][2] - timing[1][1] == 2
    print("lesson load-use:", final_state, timing, "ID held through 4")

    single_state = execute([indep_add], {1: 6, 2: 11}, {})
    assert single_state == ({1: 6, 2: 11, 3: 17}, {}, 4)
    assert pipeline([indep_add])[-1][-1] == 5
    print("CO-E01:", single_state, "single-cycle 1, pipelined 5")

    addresses = [effective_address(100, offset) for offset in (-8, 4, 6)]
    remainders = [address % 4 for address in addresses]
    passed = [aligned(address) for address in addresses]
    first_word = list(range(addresses[0], addresses[0] + 4))
    assert (addresses, remainders, passed, first_word) == (
        [92, 104, 106], [0, 0, 2], [True, True, False], [92, 93, 94, 95],
    )
    print("CO-E02:", addresses, remainders, passed, first_word)

    branches = fetch_addresses(8, 8, 4), fetch_addresses(8, 9, 4)
    assert branches == ([0, 4, 16, 20], [0, 4, 8, 12])
    print("CO-E03 (taken, not taken):", branches)

    registers = {1: 80, 2: 9, 4: 6}
    memory = {84: 23}
    add_result = execute([("ADD", 3, 2, 4)], registers, memory)
    lw_result = execute([("LW", 3, 1, 4)], registers, memory)
    sw_result = execute([("SW", 2, 1, 4)], registers, memory)
    result_addr = effective_address(registers[1], 4)
    assert result_addr == 84
    assert add_result == ({1: 80, 2: 9, 4: 6, 3: 15}, {84: 23}, 4)
    assert lw_result == ({1: 80, 2: 9, 4: 6, 3: 23}, {84: 23}, 4)
    assert sw_result == ({1: 80, 2: 9, 4: 6}, {84: 9}, 4)
    print("CO-E04 (independent ADD, LW, SW; address):", add_result, lw_result, sw_result, result_addr)

    program = [("LW", 2, 1, 4), ("ADD", 3, 2, 4), ("SW", 3, 1, 8)]
    registers = {1: 64, 4: 9}
    memory = {68: 20}
    result = execute(program, registers, memory)
    assert result == ({1: 64, 4: 9, 2: 20, 3: 29}, {68: 20, 72: 29}, 12)
    for op in ("LW", "SW"):
        try:
            execute([(op, 2, 1, 2)], registers, memory)
        except ValueError:
            pass
        else:
            raise AssertionError(f"{op} must reject unaligned addresses")
    print("CO-E05:", result, "both unaligned requests correctly rejected")

    amat = (average_memory_time(2, Fraction(9, 10), 30),
            average_memory_time(3, Fraction(19, 20), 30))
    assert amat == (Fraction(5), Fraction(9, 2))
    assert amat[0] - amat[1] == Fraction(1, 2) and 2 + 30 == 32
    print("CO-E06 (average access times in ns):", amat)

    independent = [("ADD", i, 1, 2) for i in (3, 4, 5)]
    trace = pipeline(independent)
    diagram = [(fetch, ex, wb) for fetch, _, ex, _, wb in trace]
    cpi = Fraction(trace[-1][-1], len(trace))
    assert diagram == [(1, 3, 5), (2, 4, 6), (3, 5, 7)]
    assert cpi == Fraction(7, 3)
    assert [("IF", "ID", "EX", "MEM", "WB")[row.index(5)] for row in trace] == ["WB", "MEM", "EX"]
    print("CO-E07:", diagram, "CPI", cpi)

    stage_delays = [210, 150, 185, 230, 120]
    overhead = 20
    single_cycle = sum(stage_delays) + overhead
    pipelined_cycle = max(stage_delays) + overhead

    def times(n):
        return single_cycle * n, pipelined_cycle * (n + 4)

    assert (single_cycle, pipelined_cycle) == (915, 250)
    assert times(1) == (915, 1250) and times(6) == (5490, 2500)
    threshold = next(n for n in count(1) if times(n)[0] > times(n)[1])
    assert threshold == 2 and times(2) == (1830, 1500)
    print("CO-E08 (cycles, one, six, threshold):", single_cycle, pipelined_cycle,
          times(1), times(6), threshold, times(2))

    load = ("LW", 2, 1, 0)
    add = ("ADD", 3, 2, 4)
    independent = ("ADD", 5, 6, 7)
    dependent = ("ADD", 5, 3, 7)
    originals = [load, add, independent]
    reordered = [load, independent, add]
    old_timings, new_timings = pipeline(originals), pipeline(reordered)
    assert (old_timings[-1][-1], new_timings[-1][-1]) == (8, 7)
    registers, memory = {1: 24, 3: 1, 4: 2, 6: 3, 7: 4}, {24: 11}
    assert execute(originals, registers, memory) == execute(reordered, registers, memory)
    incorrect = execute([load, dependent, add], registers, memory)[0][5]
    correct = execute([load, add, dependent], registers, memory)[0][5]
    assert (correct, incorrect) == (17, 5)
    print("CO-E09:", old_timings, new_timings, "dependent order results", correct, incorrect)

    accesses = [0, 4, 8, 32, 4, 12, 36]
    cache = cache_trace(accesses, line_count=4, block_bytes=8)
    assert cache == [(0, 0, False), (0, 0, True), (1, 0, False), (0, 1, False),
                     (0, 0, False), (1, 0, True), (0, 1, False)]
    hits = sum(hit for _, _, hit in cache)
    assert hits == 2
    print("CO-E10 (line, tag, hit):", cache, "total hits", hits)

    polled = poll_then_read([0, 0, 1], 65)
    assert polled == ([240, 240, 240, 244], 65, 0)
    assert len(polled[0]) == 4
    print("CO-E11 (accesses, value, resulting status):", polled)

    instructions = [("LW", 2, 1, 0)] + [("ADD", i, 4, 5) for i in (3, 6, 7)]
    separate = pipeline(instructions)
    shared = pipeline(instructions, shared_port=True)
    choices = ([row[0] for row in separate], separate[-1][-1],
               [row[0] for row in shared], shared[-1][-1])
    assert choices == ([1, 2, 3, 4], 8, [1, 2, 3, 5], 9)
    assert separate[:3] == shared[:3]
    print("CO-E12 (separate and shared port IF/WB):", choices)
    print("PASS: lesson and all 12 exercise checks")


if __name__ == "__main__":
    main()
