"""Run the synthetic timer, FIFO, scheduling, and resource calculations."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
import json
from pathlib import Path


class Ring:
    def __init__(self, capacity):
        self.slots = [None] * capacity
        self.read = self.write = self.size = 0

    def push(self, value):
        if self.size == len(self.slots):
            return False
        self.slots[self.write] = value
        self.write = (self.write + 1) % len(self.slots)
        self.size += 1
        return True

    def pop(self):
        if not self.size:
            return None
        value = self.slots[self.read]
        self.read = (self.read + 1) % len(self.slots)
        self.size -= 1
        return value

    def contents(self):
        return [self.slots[(self.read + offset) % len(self.slots)] for offset in range(self.size)]


def arrivals(period, phase, start, stop):
    return [tick for tick in range(phase, stop, period) if tick >= start]


def acquisition(capacity, period, drain_period, drain_limit, horizon):
    queue = Ring(capacity)
    counters = Counter()
    lost_ticks = []
    for tick in range(horizon):
        if tick and tick % drain_period == 0:
            for _ in range(min(drain_limit, queue.size)):
                queue.pop()
                counters["processed"] += 1
        if tick % period == 0:
            counters["produced"] += 1
            if not queue.push(tick):
                counters["lost"] += 1
                lost_ticks.append(tick)
    assert counters["produced"] == counters["processed"] + counters["lost"] + queue.size
    return counters, queue.contents(), lost_ticks


@dataclass(frozen=True)
class Job:
    name: str
    release: int
    duration: int
    deadline: int
    priority: int


def schedule(jobs, end, preemptive):
    remaining = {job: job.duration for job in jobs}
    finish = {}
    current = None
    timeline = []
    for tick in range(end):
        if current is None or preemptive:
            ready = [job for job in jobs if job.release <= tick and remaining[job]]
            current = min(ready, key=lambda job: (job.priority, job.release), default=None)
        timeline.append(current.name if current else "-")
        if current is not None:
            remaining[current] -= 1
            if remaining[current] == 0:
                finish[current.name] = tick + 1
                current = None
    return timeline, finish


def check_page_numbering():
    root = Path(__file__).resolve().parents[3]
    page = json.loads((root / "content/pages/embedded-systems.json").read_text(encoding="utf-8"))
    assert len(page["exercises"]) == 12
    for i, exercise in enumerate(page["exercises"], 1):
        question, answer, check = exercise["description"].splitlines()
        assert question.startswith(f"ES-E{i:02d}｜题目：")
        assert answer.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_page_numbering()
    clock = F(12_000_000, 12)
    ticks = clock * F(4, 1000)
    assert (clock, ticks, ticks - 1) == (1_000_000, 4000, 3999)
    in_pause = arrivals(4, 1, 3, 14)
    assert in_pause == [5, 9, 13]
    before = 1
    assert before + len(in_pause) == 4
    for capacity in (3, 4):
        ring = Ring(capacity)
        assert ring.push(100)
        accepted = [ring.push(100 + 2 * ((time - 1) // 4)) for time in in_pause]
        assert accepted == ([True, True, False] if capacity == 3 else [True] * 3)
        assert ring.contents() == ([100, 102, 104] if capacity == 3 else [100, 102, 104, 106])
    print("lesson: 4000 ticks, limit 3999; arrivals 5,9,13; four slots or one drop")

    rate = F(16_000_000, 64)
    assert rate == 250_000
    n = F(6, 1000) * rate
    assert (n, n - 1) == (1500, 1499)
    assert (n + 1) * 1_000_000 / rate == 6004
    print("ES-E01: 1500 ticks and terminal count 1499; off-by-one gives 6004 us")

    delta = (7 - 250) % 256
    assert delta == 13 and delta * 2 == 26 and 256 * 2 == 512
    assert (250 + 13) % 256 == (250 + 13 + 256) % 256 == 7
    print("ES-E02: elapsed 13 ticks = 26 us if less than one wrap period; period is 512 us")

    step = F(256, 100) / 1024
    analog = F(1003, 1000)
    code = analog // step
    assert (step, code) == (F(1, 400), 401)
    assert (code * step, (code + 1) * step) == (F(401, 400), F(201, 200))
    midpoint = (code + F(1, 2)) * step
    assert midpoint == F(803, 800) and abs(midpoint - analog) == F(3, 4000)
    print("ES-E03: 2.5 mV/bin, code 401, range [1.0025,1.005) V, midpoint error 0.75 mV")

    wire_bits = 3 * (1 + 8 + 1)
    elapsed_ms = F(wire_bits * 1000, 19200)
    assert wire_bits == 30 and elapsed_ms == F(25, 16) and elapsed_ms / 4 == F(25, 64)
    print("ES-E04: 30 wire bits; 25/16 ms and 25/64 of a 4 ms period")

    observed = [F(102, 100), F(170, 100), F(201, 100)]
    polls = [int(time) + 1 for time in observed]
    assert polls == [2, 2, 3]
    assert [poll - instant for poll, instant in zip(polls, observed)] == [F(98, 100), F(30, 100), F(99, 100)]
    assert Counter(polls) == {2: 2, 3: 1}
    print("ES-E05: observation delays 0.98,0.30,0.99 ms; three events leave two flag readings")

    ring = Ring(3)
    assert [ring.push(x) for x in (11, 22, 33, 44)] == [True, True, True, False]
    assert ring.pop() == 11 and ring.push(55)
    assert ring.contents() == [22, 33, 55]
    assert [ring.pop() for _ in range(4)] == [22, 33, 55, None]
    print("ES-E06: reject 44 unchanged; read 11,22,33,55, then empty")

    count_known = len(arrivals(3, 2, 4, 14))
    worst_count = max(len(arrivals(3, phase, 4, 14)) for phase in range(3))
    assert arrivals(3, 2, 4, 14) == [5, 8, 11]
    assert arrivals(3, 1, 4, 14) == [4, 7, 10, 13]
    assert (count_known + 2, worst_count + 2) == (5, 6)
    assert (14 - 2) % 3 == 0
    print("ES-E07: known phase needs five slots, arbitrary phase six; tick 14 is excluded")

    jobs = (
        Job("I0", 0, 1, 4, 0), Job("I1", 4, 1, 8, 0), Job("I2", 8, 1, 12, 0),
        Job("W0", 0, 3, 6, 1), Job("W1", 6, 3, 12, 1),
    )
    timeline, finish = schedule(jobs, 12, preemptive=True)
    assert timeline == ["I0", "W0", "W0", "W0", "I1", "-", "W1", "W1", "I2", "W1", "-", "-"]
    assert finish == {"I0": 1, "W0": 4, "I1": 5, "I2": 9, "W1": 10}
    assert all(finish[job.name] <= job.deadline for job in jobs)
    assert [finish[job.name] - job.release for job in jobs] == [1, 1, 1, 4, 4]
    assert F(1, 4) + F(3, 6) == F(3, 4)
    print("ES-E08: completion I=1,5,9 and W=4,10; all deadlines met in the specified trace")

    jobs = (Job("L", 0, 3, 10, 1), Job("H", 1, 1, 3, 0))
    _, nonpreemptive = schedule(jobs, 5, preemptive=False)
    _, preemptive = schedule(jobs, 5, preemptive=True)
    assert F(3, 10) + F(1, 5) == F(1, 2)
    assert nonpreemptive["H"] == 4 > 3 and preemptive["H"] == 2 <= 3
    print("ES-E09: utilization 1/2; nonpreemptive urgent job finishes at 4 and misses deadline 3")

    three, tail_three, lost_three = acquisition(4, 4, 12, 3, 48)
    two, tail_two, lost_two = acquisition(4, 4, 12, 2, 48)
    assert (three["produced"], three["processed"], len(tail_three), three["lost"]) == (12, 9, 3, 0)
    assert (two["produced"], two["processed"], len(tail_two), two["lost"]) == (12, 6, 4, 2)
    assert tail_three == [36, 40, 44] and tail_two == [24, 28, 36, 40]
    assert not lost_three and lost_two == [32, 44]
    print("ES-E10: quota 3 -> 9/3/0; quota 2 -> 6/4/2 with drops at 32 and 44 ms")

    usable = 512 - 128 - 64 - 8
    exact = usable // 6
    power_two = 1 << (exact.bit_length() - 1)
    assert (usable, exact, power_two) == (312, 52, 32)
    assert 128 + 64 + 8 + 6 * power_two == 392 and 512 - 392 == 120
    print("ES-E11: 312 payload bytes; maximum 52 packed slots or 32 power-of-two slots")

    ideal, actual = [0, 4, 8, 12], [0, 5, 8, 14]
    delays = [found - expected for expected, found in zip(ideal, actual)]
    intervals = [following - prior for prior, following in zip(actual, actual[1:])]
    assert delays == [0, 1, 0, 2] and max(delays) == 2
    assert intervals == [5, 3, 6] and [i - 4 for i in intervals] == [1, -1, 2]
    assert F(sum(intervals), len(intervals)) == F(14, 3)
    print("ES-E12: delays 0,1,0,2 ms; observed intervals 5,3,6 ms; mean 14/3")

    synthetic_checks = 0
    for period in range(1, 9):
        for length in range(17):
            for start in range(8):
                worst = max(len(arrivals(period, phase, start, start + length))
                            for phase in range(period))
                assert worst == (length + period - 1) // period
                synthetic_checks += 1
    print(f"project: {synthetic_checks} period/window combinations agree with the sharp arrival bound")


if __name__ == "__main__":
    main()
