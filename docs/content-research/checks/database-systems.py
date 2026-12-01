"""Check page counts, query results and restricted recovery with Python 3."""

from bisect import bisect_right
from collections import Counter, defaultdict
from itertools import combinations, permutations, product


def block_read_trace(outer_pages, inner_pages, buffers):
    """Read each outer page once and rescan the inner pages once per batch."""
    trace = []
    batch_size = buffers - 2
    for start in range(0, outer_pages, batch_size):
        trace.extend(("outer", page) for page in range(start, min(start + batch_size, outer_pages)))
        trace.extend(("inner", page) for page in range(inner_pages))
    return trace


def block_reads(outer_pages, inner_pages, buffers):
    return len(block_read_trace(outer_pages, inner_pages, buffers))


def simulate_lru(accesses, capacity):
    resident = []
    hit_flags = []
    evictions = []
    for page in accesses:
        hit = page in resident
        hit_flags.append(hit)
        if hit:
            resident.remove(page)
        elif len(resident) == capacity:
            evictions.append(resident.pop(0))
        resident.append(page)
    return hit_flags, evictions, resident


def range_scan(separators, leaves, lower, upper):
    first_leaf = bisect_right(separators, lower)
    visited = []
    result = []
    for leaf_index in range(first_leaf, len(leaves)):
        visited.append(leaf_index)
        for key in leaves[leaf_index]:
            if key > upper:
                return result, visited
            if key >= lower:
                result.append(key)
    return result, visited


def nested_join(left, right):
    return [(key, a, b) for key, a in left for same_key, b in right if key == same_key]


def hash_join(left, right):
    buckets = defaultdict(list)
    for key, value in left:
        buckets[key].append(value)
    return [(key, a, b) for key, b in right for a in buckets.get(key, ())]


def conflict_edges(schedule):
    return {(t1, t2) for (t1, o1, k1), (t2, o2, k2) in combinations(schedule, 2)
            if t1 != t2 and k1 == k2 and "W" in (o1, o2)}


def recover(pages, log):
    """Before/after-image replay for logs with a single writer per object."""
    restored = pages.copy()
    committed = {record[1] for record in log if record[0] == "commit"}
    updates = [record[1:] for record in log if record[0] == "update"]
    redo = []
    undo = []
    for txn, key, _, after in updates:
        if txn in committed:
            restored[key] = after
            redo.append((txn, key, after))
    for txn, key, before, _ in reversed(updates):
        if txn not in committed:
            restored[key] = before
            undo.append((txn, key, before))
    return restored, redo, undo


def main():
    cases = 0
    for outer, inner, buffers in product(range(1, 13), range(1, 10), range(3, 10)):
        per_batch = buffers - 2
        batches = (outer + per_batch - 1) // per_batch
        assert block_reads(outer, inner, buffers) == outer + batches * inner
        cases += 1
    assert cases == 756
    print("lesson BNLJ formula agrees with scan trace in", cases, "cases")

    costs = [(buffers, block_reads(11, 7, buffers), block_reads(7, 11, buffers))
             for buffers in (5, 6)]
    assert costs == [(5, 39, 40), (6, 32, 29)]
    print("lesson example (buffers, R outer, S outer):", costs)

    payload = 4096 - 80
    capacity, unused = divmod(payload, 124 + 4)
    assert (payload, capacity, unused) == (4016, 31, 48)
    offsets = {6: 760}
    rid = (42, 6)
    offsets[rid[1]] = 612
    assert (rid, offsets[rid[1]]) == ((42, 6), 612)
    print("DB-E01:", payload, capacity, unused, "unchanged RID", rid)

    lru = simulate_lru([4, 7, 4, 9, 8, 4, 7], 3)
    assert lru == ([False, False, True, False, False, True, False], [7, 9], [8, 4, 7])
    reads = lru[0].count(False)
    assert reads == 5
    print("DB-E02:", lru, "reads", reads)

    keys, leaf_reads = range_scan([18, 37], [[3, 9, 14], [18, 24, 31], [37, 45, 52]], 14, 37)
    assert keys == [14, 18, 24, 31, 37] and len(leaf_reads) + 1 == 4
    print("DB-E03:", keys, "index pages", len(leaf_reads) + 1)

    combined = sorted([5, 11, 16, 13])
    leaves = combined[:2], combined[2:]
    separator = leaves[1][0]
    index = bisect_right([separator], 13)
    assert combined == [5, 11, 13, 16] and leaves == ([5, 11], [13, 16])
    assert separator == 13 and index == 1 and 13 in leaves[index]
    print("DB-E04:", leaves, "separator", separator, "index pages", 1 + 1)

    costs = [(buffers, block_reads(13, 8, buffers), block_reads(8, 13, buffers))
             for buffers in (6, 3)]
    assert costs == [(6, 45, 34), (3, 117, 112)]
    print("DB-E05 (buffers, R outer, S outer):", costs)

    left = [(4, "a"), (4, "b"), (8, "c"), (2, "d")]
    right = [(4, "x"), (4, "y"), (2, "z"), (9, "w")]
    joined = hash_join(left, right)
    assert joined == [(4, "a", "x"), (4, "b", "x"), (4, "a", "y"), (4, "b", "y"), (2, "d", "z")]
    assert Counter(joined) == Counter(nested_join(left, right))
    assert Counter(row[0] for row in joined) == Counter({4: 4, 2: 1})
    assert not hash_join([], right) and not hash_join(left, [])
    assert hash_join([(0, "a"), (0, "a")], [(0, "x"), (0, "x")]) == [(0, "a", "x")] * 4
    print("DB-E06:", joined, "rows", len(joined))

    sales = [("a", 2, 11), ("b", 2, 3), ("c", 4, 17), ("d", 7, 9)]
    labels = [(2, "x"), (2, "y"), (4, "z"), (8, "w")]
    early = hash_join([(key, name) for name, key, amount in sales if amount >= 10], labels)
    unfiltered = hash_join([(key, (name, amount)) for name, key, amount in sales], labels)
    late = [(key, name, label) for key, (name, amount), label in unfiltered if amount >= 10]
    assert early == late == [(2, "a", "x"), (2, "a", "y"), (4, "c", "z")]
    assert (len(unfiltered), len(early)) == (5, 3)
    print("DB-E07:", early, "intermediate row counts", len(unfiltered), len(early))

    def index_cost(k):
        return 3 + k

    cheaper = [k for k in range(91) if index_cost(k) < 90]
    assert (index_cost(7), index_cost(88), max(cheaper), index_cost(87)) == (10, 91, 86, 90)
    print("DB-E08:", index_cost(7), index_cost(88), max(cheaper), index_cost(87))

    start = 30
    write1, write2 = start + 8, start + 5
    serial = ((start + 8, start + 8 + 5), (start + 5, start + 5 + 8))
    assert (write1, write2, serial) == (38, 35, ((38, 43), (35, 43)))
    print("DB-E09 (in-order writes, two serial traces):", (write1, write2), serial)

    schedule = [("T1", "R", "A"), ("T2", "R", "B"), ("T3", "R", "C"),
                ("T2", "W", "A"), ("T3", "W", "B"), ("T1", "W", "C")]
    edges = conflict_edges(schedule)
    assert edges == {("T1", "T2"), ("T2", "T3"), ("T3", "T1")}
    allowed = [order for order in permutations(("T1", "T2", "T3"))
               if all(order.index(a) < order.index(b) for a, b in edges)]
    assert not allowed
    print("DB-E10 (conflict edges, consistent serial orders):", sorted(edges), allowed)

    log = [("update", "T1", "x", 10, 13), ("update", "T2", "y", 7, 4), ("commit", "T1")]
    restored = recover({"x": 10, "y": 4}, log)
    assert restored == ({"x": 13, "y": 7}, [("T1", "x", 13)], [("T2", "y", 7)])
    assert not any(record[0] == "update" and record[2] == "y" for record in log[:1])
    assert any(record[0] == "update" and record[2] == "y" for record in log[:2])
    print("DB-E11:", restored, "flush y possible after durable log record 2 if allowed to steal")

    log = [("update", "T1", "x", 3, 8), ("update", "T1", "x", 8, 12),
           ("commit", "T1"), ("update", "T2", "z", 9, 11)]
    restored = recover({"x": 8, "z": 11}, log)
    assert restored == ({"x": 12, "z": 9}, [("T1", "x", 8), ("T1", "x", 12)], [("T2", "z", 9)])
    assert recover(restored[0], log) == restored
    reversed_redo = {}
    for _, key, after in reversed(restored[1]):
        reversed_redo[key] = after
    assert reversed_redo == {"x": 8}
    print("DB-E12 (state, redo, undo):", restored, "stable on second call")
    print("PASS: lesson and all 12 exercise checks")


if __name__ == "__main__":
    main()
