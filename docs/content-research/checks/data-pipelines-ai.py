"""Replay the synthetic input, verify the examples, and print exact results."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations
from sqlite3 import connect


def show(identifier, value):
    print(f"{identifier}: {value}")


def summary(values):
    values = list(values)
    return sum(values), len(values)


def merge(partials):
    partials = list(partials)
    return sum(s for s, _ in partials), sum(n for _, n in partials)


def mean(pair):
    total, count = pair
    return Fraction(total, count) if count else None


def validate_batch(rows):
    groups = defaultdict(list)
    counts = Counter()
    for event_id, value in rows:
        if type(value) is int and 0 <= value <= 10:
            groups[event_id].append(value)
        else:
            counts["invalid"] += 1

    accepted = {}
    for event_id, values in groups.items():
        if len(set(values)) != 1:
            counts["conflicts"] += len(values)
        else:
            accepted[event_id] = values[0]
            counts["accepted"] += 1
            counts["replay"] += len(values) - 1
    return accepted, counts


def shard_counts(counts_by_key, num_shards):
    output = [0] * num_shards
    for key, count in counts_by_key.items():
        output[key % num_shards] += count
    return output


def aggregate_by_time(rows, width):
    sums = defaultdict(int)
    for timestamp, value in rows:
        start = timestamp // width * width
        sums[start] += value
    return dict(sums)


def replay_windows(rows, width, lag):
    watermarks, late, closed = [], [], {}
    open_windows = defaultdict(int)
    watermark, greatest = float("-inf"), float("-inf")
    for offset, (timestamp, value) in enumerate(rows, 1):
        start = timestamp // width * width
        if start + width <= watermark:
            late.append((timestamp, value))
        else:
            open_windows[start] += value
        greatest = max(greatest, timestamp)
        watermark = greatest - lag
        watermarks.append(watermark)
        for window in sorted(open_windows):
            if window + width <= watermark:
                closed[window] = offset, open_windows.pop(window)
    # Flush finite input without treating that flush as another arrival.
    final_sums = {start: total for start, (_, total) in closed.items()} | dict(open_windows)
    return watermarks, late, closed, final_sums


def new_sink():
    db = connect(":memory:")
    db.execute("CREATE TABLE aggregate(s INT, n INT)")
    db.execute("CREATE TABLE applied(batch_id TEXT PRIMARY KEY)")
    db.execute("INSERT INTO aggregate VALUES (10, 2)")
    db.commit()
    return db


def write_once(db, batch_id, part, crash_before_commit=False):
    with db:
        claim = db.execute("INSERT OR IGNORE INTO applied VALUES (?)", (batch_id,))
        if claim.rowcount == 0:
            return
        db.execute("UPDATE aggregate SET s=s+?, n=n+?", part)
        if crash_before_commit:
            raise RuntimeError("simulated crash before commit")


def read_sink(db):
    return db.execute("SELECT s, n FROM aggregate").fetchone()


def unique_events(rows):
    events = {}
    for event_id, *payload in rows:
        if event_id in events and events[event_id] != payload:
            raise ValueError(f"conflicting payload for {event_id}")
        events[event_id] = payload
    return events


def by_shard(rows):
    parts = defaultdict(list)
    for shard, key, value in unique_events(rows).values():
        parts[shard, key].append(value)
    grouped = defaultdict(list)
    for (_, key), values in parts.items():
        grouped[key].append(summary(values))
    return {key: merge(pairs) for key, pairs in grouped.items()}


raw_parts = [[2, 4, 6], [10], []]
local_parts = [summary(values) for values in raw_parts]
assert local_parts == [(12, 3), (10, 1), (0, 0)]
committed = dict(enumerate(local_parts))
correct = merge(committed.values())
assert correct == (22, 4) == summary(x for values in raw_parts for x in values)
assert mean(correct) == Fraction(11, 2)
means = [mean(pair) for pair in local_parts if pair[1]]
assert means == [4, 10] and sum(means) / len(means) == 7
unsafe_retry = merge(local_parts + [local_parts[1]])
assert unsafe_retry == (32, 5) and mean(unsafe_retry) == Fraction(32, 5)
committed[1] = local_parts[1]
assert merge(committed.values()) == correct
assert {merge(order) for order in permutations(local_parts)} == {correct}
show("worked partials, correct, mean-of-means, unsafe retry", (local_parts, mean(correct), sum(means) / len(means), mean(unsafe_retry)))

rows = [("u1", 3), ("u2", None), ("u1", 3), ("u3", 9), ("u4", -1), ("u3", 10)]
expected = {"u1": 3}, {"invalid": 2, "conflicts": 2, "accepted": 1, "replay": 1}
for order in permutations(rows):
    assert validate_batch(order) == expected
assert sum(expected[1].values()) == len(rows) == 6
show("DP-E01 accepted IDs and counts", validate_batch(rows))

loads = shard_counts({0: 8, 1: 3, 2: 2, 4: 5, 6: 1}, 3)
assert loads == [9, 8, 2] and sum(loads) == 19
average = Fraction(sum(loads), len(loads))
ratio = Fraction(max(loads), 1) / average
assert average == Fraction(19, 3) and ratio == Fraction(27, 19)
show("DP-E02 loads and maximum-to-mean", (loads, ratio))

partials = [summary(values) for values in [[2, 3], [8], [1, 2, 1, 3]]]
assert partials == [(5, 2), (8, 1), (7, 4)]
combined = merge(partials)
naive = sum(mean(part) for part in partials) / len(partials)
assert combined == (20, 7) and mean(combined) == Fraction(20, 7) and naive == Fraction(49, 12)
assert merge(partials + [summary([])]) == combined and mean(summary([])) is None
show("DP-E03 partials, weighted and unweighted means", (partials, mean(combined), naive))

hot_before = [0] * 9
hot_after = [event_id % 3 for event_id in range(9)]
cold = [1, 1, 2]
before = shard_counts(Counter(hot_before + cold), 3)
after = shard_counts(Counter(hot_after + cold), 3)
hot_sums = [sum(event_id + 1 for event_id, shard in enumerate(hot_after) if shard == i) for i in range(3)]
assert before == [9, 2, 1] and after == [3, 5, 4]
assert hot_sums == [12, 15, 18] and sum(hot_sums) == 45
show("DP-E04 original loads, salted loads, hot sums", (before, after, hot_sums, sum(hot_sums)))

source_sums = {"v1": [8, 12], "v2": [10, 12]}
old_cache = dict(enumerate(source_sums["v1"]))
stale = sum(old_cache.values())
cache = {("v1", "normalize-v3", shard): subtotal for shard, subtotal in old_cache.items()}
v2_keys = [("v2", "normalize-v3", shard) for shard in (0, 1)]
assert all(key not in cache for key in v2_keys)
for key in v2_keys:
    cache[key] = source_sums[key[0]][key[2]]
fresh = sum(cache[key] for key in v2_keys)
assert (stale, fresh) == (20, 22)
show("DP-E05 stale and correct sums", (stale, fresh))

rows = [(1, 5, 2), (9, 14, 3), (10, 16, 5), (19, 22, 7)]
event = aggregate_by_time(((t, v) for t, _, v in rows), 10)
processing = aggregate_by_time(((t, v) for _, t, v in rows), 10)
assert event == {0: 5, 10: 12} and processing == {0: 2, 10: 8, 20: 7}
assert sum(event.values()) == sum(processing.values()) == 17
show("DP-E06 sums by event time and processing time", (event, processing))

trace = [(4, 2), (12, 5), (7, 3), (15, 4), (8, 6), (18, 1)]
wm, late, closed, final = replay_windows(trace, 10, 3)
assert wm == [1, 9, 9, 12, 12, 15] and late == [(8, 6)]
assert closed == {0: (4, 5)} and final == {0: 5, 10: 10}
show("DP-E07 watermarks, late, already closed, after flush", (wm, late, closed, final))

pending = {5: 3, 6: 5}
contribution = summary(pending.values())
unchecked = merge([(10, 2), contribution, contribution])
assert unchecked == (26, 6)
db = new_sink()
batch = "build-v7/source-p0/5-6"
try:
    write_once(db, batch, contribution, crash_before_commit=True)
except RuntimeError as error:
    assert str(error) == "simulated crash before commit"
else:
    raise AssertionError("expected crash")
assert read_sink(db) == (10, 2) and db.execute("SELECT COUNT(*) FROM applied").fetchone() == (0,)
write_once(db, batch, contribution)
assert read_sink(db) == (18, 4)
old_checkpoint = 4
replayed = summary(value for offset, value in pending.items() if offset > old_checkpoint)
assert replayed == contribution
write_once(db, batch, replayed)
checkpoint = max(pending)
assert checkpoint == 6 and read_sink(db) == (18, 4)
show("DP-E08 without dedup, committed once, recovered checkpoint", (unchecked, read_sink(db), checkpoint))
db.close()

outputs = {"r1": summary([3, 5])}
current = "r1"
outputs["r2"] = summary([3, 5, 6])
assert current == "r1" and outputs[current] == (8, 2)
current = "r2"
double = merge(outputs.values())
assert outputs[current] == (14, 3) and double == (22, 5)
assert (mean(outputs["r1"]), mean(outputs[current]), mean(double)) == (4, Fraction(14, 3), Fraction(22, 5))
show("DP-E09 old, corrected, appended mean", (mean(outputs["r1"]), mean(outputs[current]), mean(double)))

raw = 40
accepted, replay, invalid, late = 32, 3, 3, 2
assert accepted + replay + invalid + late == raw
reject_rate = Fraction(invalid + late, raw)
freshness = 200 - 190
alarms = (reject_rate >= Fraction(1, 10), freshness > 8)
assert (reject_rate, freshness, alarms) == (Fraction(1, 8), 10, (True, True))
show("DP-E10 reject rate, freshness lag, alarms", (reject_rate, freshness, alarms))

reference = aggregate_by_time(trace, 10)
assert reference[0] == 11
comparison = {}
for lag in (3, 6):
    _, late, closed, _ = replay_windows(trace, 10, lag)
    offset, total = closed[0]
    comparison[lag] = offset, total, abs(reference[0] - total), len(late)
assert comparison == {3: (4, 5, 6, 1), 6: (6, 11, 0, 0)}
show("DP-E11 batch reference, then (close at, total, error, late count)", (reference[0], comparison))

events = [("a", 0, "K", 2), ("b", 1, "K", 7), ("c", 0, "M", 4), ("d", 1, "M", 9)]
baseline = {key: summary(value for _, _, group, value in events if group == key) for key in {"K", "M"}}
assert baseline == {"K": (9, 2), "M": (13, 2)}
orders_checked = 0
for order in permutations(events):
    assert by_shard(order) == baseline
    for retry in (0, 1):
        retried = tuple(event for event in order if event[1] == retry)
        assert by_shard(order + retried) == baseline
        orders_checked += 1
assert orders_checked == 48
try:
    by_shard(events + [("a", 0, "K", 3)])
except ValueError as error:
    assert str(error) == "conflicting payload for a"
else:
    raise AssertionError("conflicting values were silently accepted")
show("DP-E12 expected output and shard retries checked", (dict(sorted(baseline.items())), orders_checked))
