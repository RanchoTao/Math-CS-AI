"""Independent executable checks for distributed-databases arithmetic and traces."""
from collections import Counter
from itertools import combinations, product


def record(label, actual, expected):
    assert actual == expected, (label, actual, expected)
    print(f"{label}: {actual}")


class Ledger:
    def __init__(self, a, b):
        self.values = {"A": a, "B": b}
        self.writes = {}
        self.decisions = {}
        self.applied = set()

    def prepare(self, tx, amount, votes):
        self.writes[tx] = {
            name: change for name, change, vote in zip(("A", "B"), (-amount, amount), votes)
            if vote
        }

    def decide(self, tx):
        decision = "COMMIT" if set(self.writes[tx]) == set(self.values) else "ABORT"
        stored = self.decisions.setdefault(tx, decision)
        assert stored == decision
        return stored

    def deliver(self, tx, participant):
        if self.decisions[tx] != "COMMIT" or (tx, participant) in self.applied:
            return False
        self.values[participant] += self.writes[tx][participant]
        self.applied.add((tx, participant))
        return True

    def inventory(self):
        return self.values["A"], self.values["B"]


ledger = Ledger(13, 7)
record("example durable majority across three copies", 3 // 2 + 1, 2)
ledger.prepare("tx-42", 4, (True, True))
record("example pre-decision visible quantities", ledger.inventory(), (13, 7))
record("example decision", ledger.decide("tx-42"), "COMMIT")
ledger.deliver("tx-42", "A")
record("example partial physical application (before B recovers)", ledger.inventory(), (9, 7))
ledger.deliver("tx-42", "B")
assert not ledger.deliver("tx-42", "B")
record("example final inventory and total", (ledger.inventory(), sum(ledger.inventory())), ((9, 11), 20))

ranges = {"A": (0, 10), "B": (10, 25), "C": (25, 40)}
keys = [0, 10, 24, 25, 39]
placements = [next(name for name, (a, b) in ranges.items() if a <= key < b) for key in keys]
start, stop = 8, 26
intersections = {name: (max(a, start), min(b, stop)) for name, (a, b) in ranges.items()
                 if max(a, start) < min(b, stop)}
record("DB-E01 routes and scan intervals", (placements, intersections), (["A", "B", "B", "C", "C"], {"A": (8, 10), "B": (10, 25), "C": (25, 26)}))

keys = range(12)
old, new = [Counter(key % count for key in keys) for count in (3, 4)]
retained = [key for key in keys if key % 3 == key % 4]
record("DB-E02 old/new loads, retained keys and migration count", (list(old.values()), list(new.values()), retained, len(keys) - len(retained)), ([4, 4, 4], [3, 3, 3, 3], [0, 1, 2], 9))
group = "ABCDE"
witness = set("ABC")
for count, example, expected in [(2, set("DE"), 0), (3, set("CDE"), 1)]:
    observed = min(len(set(candidate) & witness) for candidate in combinations(group, count))
    record(f"DB-E03 minimum and witness for R={count}", (observed, len(example & witness)), (expected, expected))
read_sets = [set(s) for s in combinations(group, 3)]
write_sets = [set(s) for s in combinations(group, 4)]
histogram = Counter(len(read & write) for read, write in product(read_sets, write_sets))
record("DB-E04 pairs, min overlap and distribution", (sum(histogram.values()), min(histogram), dict(sorted(histogram.items()))), (50, 2, {2: 30, 3: 20}))

components = [set("ABC"), set("DE")]
availability = [(len(side) >= 3, len(side) >= 3) for side in components]
record("DB-E05 read and write availability by component", availability, [(True, True), (False, False)])
readers, writers = set("BC"), set("AD")
versions = {node: 4 for node in readers | writers}
for node in writers:
    versions[node] = 5
record("DB-E06 overlap, actual members and latest visible version", (len(readers & writers), len(readers | writers), max(versions[node] for node in readers)), (0, 4, 4))

left, right = (2, 1), (1, 2)
assert not all(a <= b for a, b in zip(left, right))
assert not all(b <= a for a, b in zip(left, right))
merged = tuple(max(a, b) for a, b in zip(left, right))
advanced = (merged[0], merged[1] + 1)
record("DB-E07 concurrent clocks, merge and B increment", ((left, right), merged, advanced), (((2, 1), (1, 2)), (2, 2), (2, 3)))

ledger = Ledger(7, 5)
ledger.prepare("no", 2, (True, False))
decision = ledger.decide("no")
assert not ledger.deliver("no", "A") and not ledger.deliver("no", "B")
record("DB-E08 abort decision, inventory and sum", (decision, ledger.inventory(), sum(ledger.inventory())), ("ABORT", (7, 5), 12))
traces = []
for b_vote in (True, False):
    experiment = Ledger(7, 5)
    experiment.prepare("test", 2, (True, b_vote))
    final_decision = experiment.decide("test")
    a_log_before_delivery = ("PREPARED", experiment.writes["test"]["A"])
    traces.append((a_log_before_delivery, final_decision))
record("DB-E09 same A evidence and different decisions", traces, [(("PREPARED", -2), "COMMIT"), (("PREPARED", -2), "ABORT")])

timeline = [(0, (8, 5)), (12, (6, 7)), (17, (9, 4))]
snapshots = [max(item for item in timeline if item[0] <= snapshot_time)[1] for snapshot_time in (11, 15, 18)]
mixed = snapshots[2][0], snapshots[1][1]
record("DB-E10 snapshots, mixed values, sums", (snapshots, mixed, sum(mixed), set(map(sum, snapshots))), ([(8, 5), (6, 7), (9, 4)], (9, 7), 16, {13}))

measurement = [7, 11, 30, 31, 60]
slower = [80 if value == 30 else value for value in measurement]
record("DB-E11 W=3,4 latencies by scenario", [tuple(sorted(series)[w - 1] for w in (3, 4)) for series in (measurement, slower)], [(30, 31), (31, 60)])

ledger = Ledger(10, 2)
ledger.prepare("T", 3, (True, True))
ledger.decide("T")
commits = [ledger.deliver("T", participant) for participant in ["A", "B", "B", "B"]]
ledger.prepare("U", 2, (True, False))
ledger.decide("U")
aborts = [ledger.deliver("U", participant) for participant in ["A", "B"]]
applied_counts = Counter(tx for tx, _ in ledger.applied)
record("DB-E12 attempts, final values, total, application counts", (commits, aborts, ledger.inventory(), sum(ledger.inventory()), applied_counts), ([True, True, False, False], [False, False], (7, 5), 12, {"T": 2}))
assert ledger.applied == {("T", "A"), ("T", "B")}
