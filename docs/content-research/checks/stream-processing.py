"""Recompute the stream-processing lesson and exercises with Python 3.10+."""

from collections import defaultdict
from copy import deepcopy
from dataclasses import dataclass, field
from itertools import accumulate


Window = tuple[str, int, int]
Revision = tuple[Window, int, int]


@dataclass(frozen=True)
class Event:
    event_id: str
    key: str
    event_time: int
    amount: int


@dataclass(frozen=True)
class Watermark:
    time: int


@dataclass
class WindowState:
    total: int = 0
    version: int = 0
    seen: set[str] = field(default_factory=set)


@dataclass
class Operator:
    allowed_lateness: int = 4
    width: int = 10
    watermark: int = -1
    next_offset: int = 0
    windows: dict[Window, WindowState] = field(default_factory=dict)

    def run(self, log, stop=None):
        emissions = []
        late = []
        for action in log[self.next_offset:stop]:
            if isinstance(action, Watermark):
                assert action.time >= self.watermark
                self.watermark = action.time
                for window in sorted(self.windows):
                    state = self.windows[window]
                    if self.watermark >= window[2] and state.version == 0:
                        self.emit(window, state, emissions)
                    if self.watermark >= window[2] + self.allowed_lateness:
                        del self.windows[window]
            else:
                start = bucket_start(action.event_time, self.width)
                end = start + self.width
                window = (action.key, start, end)
                if self.watermark >= end + self.allowed_lateness:
                    late.append(action)
                else:
                    state = self.windows.setdefault(window, WindowState())
                    if action.event_id not in state.seen:
                        state.seen.add(action.event_id)
                        state.total += action.amount
                        if self.watermark >= end:
                            self.emit(window, state, emissions)
            self.next_offset += 1
        return emissions, late

    @staticmethod
    def emit(window, state, emissions):
        state.version += 1
        emissions.append((window, state.version, state.total))


def book(event_id, event_time, amount):
    return Event(event_id, "north", event_time, amount)


def bucket_start(timestamp, width):
    return (timestamp // width) * width


def fixed_sums(events, width):
    sums = defaultdict(int)
    for timestamp, amount in events:
        sums[bucket_start(timestamp, width)] += amount
    return dict(sums)


def sessions(timestamps, gap):
    groups = []
    for timestamp in sorted(timestamps):
        if not groups or timestamp - groups[-1][-1] >= gap:
            groups.append([])
        groups[-1].append(timestamp)
    return [(group[0], group[-1] + gap, tuple(group)) for group in groups]


def unique_revisions(emissions):
    delivered = {}
    for window, version, total in emissions:
        assert delivered.setdefault((window, version), total) == total
    return delivered


def current_revisions(emissions):
    revisions = {}
    observed = []
    for window, version, total in emissions:
        previous_version, previous_total = revisions.get(window, (0, 0))
        if version == previous_version:
            assert total == previous_total
        if version > previous_version:
            revisions[window] = (version, total)
        observed.append(revisions[window][1])
    return revisions, observed


def report(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


def check_lesson():
    log = [
        book("e1", 2, 4),
        book("e2", 8, 7),
        Watermark(10),
        book("e3", 3, 5),
        book("e3", 3, 5),
        book("e4", 10, 6),
        Watermark(14),
        book("e5", 9, 2),
        Watermark(20),
    ]
    first = ("north", 0, 10)
    second = ("north", 10, 20)

    initial = Operator()
    before, before_late = initial.run(log, stop=3)
    checkpoint = deepcopy(initial)
    saved = checkpoint.windows[first]
    report("checkpoint W, offset, sum, version, ids",
           (checkpoint.watermark, checkpoint.next_offset, saved.total, saved.version, sorted(saved.seen)),
           (10, 3, 11, 1, ["e1", "e2"]))

    failed = deepcopy(checkpoint)
    failed_output, failed_late = failed.run(log, stop=4)
    restarted = deepcopy(checkpoint)
    recovered_output, recovered_late = restarted.run(log)
    ordinary = Operator()
    reference_output, reference_late = ordinary.run(log)
    assert restarted == ordinary
    assert not before_late and not failed_late and recovered_late == reference_late

    report("lesson ordinary revisions", reference_output,
           [(first, 1, 11), (first, 2, 16), (second, 1, 6)])
    report("lesson replay revisions", before + recovered_output, reference_output)
    report("lesson final W, offset, active revisions",
           (restarted.watermark, restarted.next_offset,
            {key: (state.version, state.total) for key, state in restarted.windows.items()}),
           (20, 9, {second: (1, 6)}))
    report("lesson late IDs", [event.event_id for event in recovered_late], ["e5"])
    physical = before + failed_output + recovered_output
    report("lesson append-only writes", [record[2] for record in physical], [11, 16, 16, 6])
    report("lesson independent revision identities", unique_revisions(physical),
           {(first, 1): 11, (first, 2): 16, (second, 1): 6})
    table, _ = current_revisions(physical)
    report("lesson current outputs", table, {first: (2, 16), second: (1, 6)})


def check_exercises():
    rows = [(1, 11, 2), (8, 13, 3), (10, 19, 5), (19, 21, 7)]
    event_sums = fixed_sums(((et, amount) for et, _, amount in rows), 10)
    processing_sums = fixed_sums(((pt, amount) for _, pt, amount in rows), 10)
    totals = (sum(event_sums.values()), sum(processing_sums.values()))
    report("SP-E01 event/processing maps and totals", (event_sums, processing_sums, totals),
           ({0: 5, 10: 12}, {10: 10, 20: 7}, (17, 17)))

    series = [(3, 2), (6, 5), (8, 7), (12, 11)]
    sliding = {start: sum(amount for t, amount in series if start <= t < start + 8)
               for start in range(0, 13, 4)}
    report("SP-E02 windows, source total, sum of windows",
           (sliding, sum(amount for _, amount in series), sum(sliding.values())),
           ({0: 7, 4: 12, 8: 18, 12: 11}, 25, 48))

    times = [2, 5, 10, 16, 20]
    report("SP-E03 before/after bridge", (sessions(times, 5), sessions(times + [13], 5)),
           ([(2, 10, (2, 5)), (10, 15, (10,)), (16, 25, (16, 20))],
            [(2, 10, (2, 5)), (10, 25, (10, 13, 16, 20))]))

    watermarks = [min(pair) for pair in [(18, 9), (18, 12), (18, 14)]]
    state = Operator()
    log = [book("member", 2, 1)] + [Watermark(t) for t in watermarks]
    state.run(log, stop=1)
    status = []
    for stop in range(2, 5):
        output, _ = state.run(log, stop=stop)
        status.append((bool(output), bool(state.windows)))
    report("SP-E04 watermark/emit/retain", (watermarks, status),
           ([9, 12, 14], [(False, True), (True, True), (False, False)]))

    log = []
    for i, (watermark, amount) in enumerate(zip([9, 10, 13, 14], [2, 3, 5, 7])):
        log.extend([Watermark(watermark), book(f"e{i}", 6, amount)])
    out, late = Operator().run(log)
    report("SP-E05 revisions and dropped amounts",
           ([(version, amount) for _, version, amount in out], [e.amount for e in late]),
           ([(1, 2), (2, 5), (3, 10)], [7]))

    deltas = [sum(pane) for pane in [(4, 6), (3, 5), (2,)]]
    accumulated = list(accumulate(deltas))
    naive, correct = sum(accumulated), sum(deltas)
    report("SP-E06 snapshots/deltas/naive/correct/bias", (accumulated, deltas, naive, correct, naive - correct),
           ([10, 18, 20], [10, 8, 2], 48, 20, 28))

    contributions = {"x": 8, "y": 3}
    before = sum(contributions.values())
    seen = set()
    deltas = []
    for mutation, value in [(("x", 2), 5), (("x", 2), 5)]:
        if mutation in seen:
            continue
        seen.add(mutation)
        item, _ = mutation
        deltas.extend([-contributions[item], value])
        contributions[item] = value
    report("SP-E07 before/deltas/net/after", (before, deltas, sum(deltas), sum(contributions.values())),
           (11, [-8, 5], -3, 8))

    source = list(enumerate([4, 5, 6]))
    checkpoint, remainder = source[:1], source[1:]
    state = sum(value for _, value in checkpoint + remainder)
    appends = checkpoint + remainder[:1] + remainder
    report("SP-E08 restored state/physical append/sink totals",
           (state, [value for _, value in appends], sum(value for _, value in appends), sum(dict(appends).values())),
           (15, [4, 5, 5, 6], 20, 15))

    duplicates = [("a", 7), ("b", 2), ("a", 7)]
    report("SP-E09 offset total/business total",
           (sum(value for _, value in duplicates), sum(dict(duplicates).values())), (16, 9))

    occupancy = []
    for lateness in [6, 9]:
        state = Operator(allowed_lateness=lateness)
        state.run([book(f"e{t}", t, 1) for t in [1, 11, 21, 31, 41]] + [Watermark(26)])
        retained = sorted((start, end) for _, start, end in state.windows)
        occupancy.append((len(retained), retained))
    report("SP-E10 count/intervals", occupancy,
           [(3, [(20, 30), (30, 40), (40, 50)]), (4, [(10, 20), (20, 30), (30, 40), (40, 50)])])

    log = [book("a", 1, 4), Watermark(10), Watermark(11), book("b", 3, 5),
           Watermark(15), book("c", 4, 7)]
    outcomes = []
    for lateness in (0, 4, 6):
        out, late = Operator(allowed_lateness=lateness).run(log)
        deadline = 10 + lateness
        outcomes.append((deadline, [value for _, _, value in out], len(late), sum(event.amount for event in late)))
    report("SP-E11 deadlines, snapshots, dropped count and amount", outcomes,
           [(10, [4], 2, 12), (14, [4, 9], 1, 7), (16, [4, 9, 16], 0, 0)])

    key = ("north", 0, 10)
    delivered = [(key, v, total) for v, total in [(1, 8), (3, 11), (2, 14), (3, 11)]]
    table, observed = current_revisions(delivered)
    report("SP-E12 visible snapshots/latest/naive sum", (observed, table[key], sum(row[2] for row in delivered)),
           ([8, 11, 11, 11], (3, 11), 44))


if __name__ == "__main__":
    check_lesson()
    check_exercises()
