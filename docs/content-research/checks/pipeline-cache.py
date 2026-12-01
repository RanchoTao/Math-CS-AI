"""Recompute the original pipeline and cache examples using Python's standard library."""

from collections import OrderedDict
from fractions import Fraction


def check(label, got, expected):
    if got != expected:
        raise AssertionError(f"{label}: expected {expected!r}, got {got!r}")
    print(f"{label}: {got}")


def ideal_finish(stages, instructions):
    pipeline = [None] * stages
    finished = []
    cycle = 0
    while len(finished) < instructions:
        cycle += 1
        pipeline = [cycle if cycle <= instructions else None, *pipeline[:-1]]
        if pipeline[-1] is not None:
            finished.append(cycle)
    return finished


def schedule(instructions, forwarding):
    """Return rows (ID exit, EX, WB), in single-issue order."""
    previous_issue = 0
    producers = {}
    rows = []
    for kind, destination, operands in instructions:
        id_exit = previous_issue + 2 if not rows else previous_issue + 1
        for source in operands:
            if source not in producers:
                continue
            producer_kind, produce_ex, produce_wb = producers[source]
            if forwarding:
                first_usable_ex = produce_ex + (2 if producer_kind == "load" else 1)
                id_exit = max(id_exit, first_usable_ex - 1)
            else:
                id_exit = max(id_exit, produce_wb)
        execute = id_exit + 1
        writeback = execute + 2
        rows.append((id_exit, execute, writeback))
        previous_issue = id_exit
        producers[destination] = (kind, execute, writeback)
    return rows


class Cache:
    def __init__(self, sets, ways, block_bytes):
        self.lines = [OrderedDict() for _ in range(sets)]
        self.ways = ways
        self.block_bytes = block_bytes

    def trace(self, addresses):
        result = []
        for address in addresses:
            block = address // self.block_bytes
            tag, index = divmod(block, len(self.lines))
            group = self.lines[index]
            if tag in group:
                result.append("H")
                group.move_to_end(tag)
            else:
                result.append("M")
                if len(group) == self.ways:
                    group.popitem(last=False)
                group[tag] = None
        return "".join(result)


def branch_trace(outcomes):
    last = "N"
    counter = 1
    single = []
    double = []
    states = []
    for outcome in outcomes:
        single.append(last)
        double.append("T" if counter >= 2 else "N")
        last = outcome
        counter = max(0, min(3, counter + (1 if outcome == "T" else -1)))
        states.append(counter)
    wrong = lambda predictions: [i for i, (p, a) in enumerate(zip(predictions, outcomes), 1) if p != a]
    single_errors = wrong(single)
    double_errors = wrong(double)
    return ("".join(single), "".join(double), states, single_errors, double_errors,
            2 * len(single_errors), 2 * len(double_errors))


def lower_writes(write_back):
    dirty = False
    transactions = 0
    for _ in range(2):
        if write_back:
            dirty = True
        else:
            transactions += 1
    if dirty:
        transactions += 1
    return transactions


def main():
    verified = 0
    for stages in range(1, 17):
        for instructions in range(1, 33):
            actual = ideal_finish(stages, instructions)
            assert actual == list(range(stages, stages + instructions))
            verified += 1
    check("推导：装填公式检查的 (k,n) 组合", verified, 512)

    instructions = [
        ("load", "r1", ()),
        ("alu", "r2", ("r1",)),
        ("alu", "r3", ()),
        ("alu", "r4", ("r2",)),
    ]
    rows = schedule(instructions, forwarding=True)
    check("主例：EX 周期、完成周期、理想完成", ([r[1] for r in rows],
          [r[2] for r in rows], ideal_finish(5, 4)[-1]),
          ([3, 5, 6, 7], [5, 7, 8, 9], 8))

    finished = ideal_finish(5, 6)
    check("PC-E01：串行、重叠、第一条", (6 * 5, finished[-1], finished[0]), (30, 10, 5))
    clock = max(duration + 1 for duration in [2, 3, 2, 5, 1])
    times = ideal_finish(5, 4)
    check("PC-E02：周期、第一条、末条（ns）", (clock, times[0] * clock, times[-1] * clock),
          (6, 30, 48))

    conflicts = [
        ({"memory"} & {"memory"}, set(), False),
        (set(), {"r2"} & {"r2"}, False),
        (set(), set(), True),
    ]
    hazards = []
    for shared_ports, unavailable_operands, next_pc_unknown in conflicts:
        if shared_ports:
            hazards.append("结构")
        if unavailable_operands:
            hazards.append("数据")
        if next_pc_unknown:
            hazards.append("控制")
    check("PC-E03：受限模型中三类条件", hazards, ["结构", "数据", "控制"])
    check("PC-E04：预测、状态、失误位置、罚时", branch_trace("TTNTN"),
          ("NTTNT", "NTTTT", [2, 3, 2, 3, 2], [1, 3, 4, 5], [1, 3, 5], 8, 6))

    desired = ideal_finish(5, 2)[-1]
    slow = schedule(instructions[:2], forwarding=False)[-1][2]
    fast = schedule(instructions[:2], forwarding=True)[-1][2]
    check("PC-E05：不转发与转发的停顿及完成", ((slow - desired, slow), (fast - desired, fast)),
          ((2, 8), (1, 7)))
    block, offset = divmod(0x3C, 8)
    tag, index = divmod(block, 4)
    check("PC-E06：块、索引、标记、偏移及反算", (block, index, tag, offset, (tag * 4 + index) * 8 + offset),
          (7, 3, 1, 4, 60))
    addresses = [0, 4, 16, 0]
    direct = Cache(2, 1, 8).trace(addresses)
    two_way = Cache(1, 2, 8).trace(addresses)
    check("PC-E07：直接映射轨迹和比例", (direct, Fraction(direct.count("H"), len(direct))), ("MHMM", Fraction(1, 4)))
    check("PC-E08：两路轨迹和比例", (two_way, Fraction(two_way.count("H"), len(two_way))), ("MHMH", Fraction(1, 2)))

    time = Fraction(2) + Fraction(30, 20)
    check("PC-E09：平均和 40 次期望（ns）", (time, time * 40), (Fraction(7, 2), 140))
    global_miss = Fraction(1, 10) * Fraction(1, 5)
    time = (90 * 1 + 8 * (1 + 6) + 2 * (1 + 6 + 50)) / Fraction(100)
    check("PC-E10：平均周期和主存比例", (time, global_miss), (Fraction(13, 5), Fraction(1, 50)))
    check("PC-E11：写直达及写回事务", (lower_writes(False), lower_writes(True)), (2, 1))
    experiment = Cache(1, 2, 8)
    trace = [0, 8, 0, 8]
    check("PC-E12：冷暖轨迹", (experiment.trace(trace), experiment.trace(trace)), ("MMHH", "HHHH"))
    check("项目：三块竞争两路时的 LRU 轨迹", Cache(1, 2, 8).trace([0, 8, 0, 16, 0, 8]), "MMHMHM")


if __name__ == "__main__":
    main()
