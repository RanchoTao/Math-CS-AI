"""Recompute query-processing examples with Python and in-memory SQLite."""

import sqlite3
from collections import Counter, defaultdict
from contextlib import closing
from fractions import Fraction
from itertools import groupby, islice, permutations, product


R = [("r1", "a"), ("r2", "a"), ("r3", "b"), ("r4", "d")]
S = [
    ("s1", "a", "x"), ("s2", "a", "x"), ("s3", "b", "y"),
    ("s4", "c", "y"), ("s5", "d", "z"),
]
T = [("t1", "y"), ("t2", "z")]


def nested_join(left, right, left_key, right_key):
    return [(a, b) for a in left for b in right if left_key(a) == right_key(b)]


def hash_join(left, right, left_key, right_key):
    lookup = defaultdict(list)
    for row in left:
        lookup[left_key(row)].append(row)
    return [(a, b) for b in right for a in lookup.get(right_key(b), ())]


def merge_position_pairs(left, right):
    left_groups = groupby(enumerate(left, 1), key=lambda record: record[1])
    right_groups = groupby(enumerate(right, 1), key=lambda record: record[1])
    a = next(left_groups, None)
    b = next(right_groups, None)
    while a is not None and b is not None:
        if a[0] < b[0]:
            a = next(left_groups, None)
        elif a[0] > b[0]:
            b = next(right_groups, None)
        else:
            yield from ((ra[0], rb[0]) for ra, rb in product(a[1], b[1]))
            a = next(left_groups, None)
            b = next(right_groups, None)


def eq_cardinality(left_counts, right_counts):
    return sum(count * right_counts.get(key, 0) for key, count in left_counts.items())


def estimate_cardinality(left_counts, right_counts):
    if not left_counts or not right_counts:
        return Fraction(0)
    return Fraction(
        sum(left_counts.values()) * sum(right_counts.values()),
        max(len(left_counts), len(right_counts)),
    )


def run_plans(connection, t_rows):
    rs = hash_join(R, S, lambda row: row[1], lambda row: row[1])
    st = hash_join(S, t_rows, lambda row: row[2], lambda row: row[1])
    rs_t = hash_join(rs, t_rows, lambda pair: pair[1][2], lambda row: row[1])
    st_r = hash_join(st, R, lambda pair: pair[0][1], lambda row: row[1])
    rows_1 = [(r[0], s[0], t[0]) for (r, s), t in rs_t]
    rows_2 = [(r[0], s[0], t[0]) for (s, t), r in st_r]
    brute = [
        (r[0], s[0], t[0])
        for r, s, t in product(R, S, t_rows)
        if r[1] == s[1] and s[2] == t[1]
    ]
    connection.execute("DELETE FROM T")
    connection.executemany("INSERT INTO T VALUES (?,?)", t_rows)
    sql_rows = connection.execute(
        "SELECT R.r,S.s,T.t FROM R JOIN S ON R.k=S.k JOIN T ON S.h=T.h"
    ).fetchall()
    assert Counter(rows_1) == Counter(rows_2) == Counter(brute) == Counter(sql_rows)
    c1 = (len(R) + len(S) + len(rs), len(rs) + len(t_rows) + len(rs_t))
    c2 = (len(S) + len(t_rows) + len(st), len(st) + len(R) + len(st_r))
    return (len(rs), len(st)), sorted(rows_1), (c1, c2), (sum(c1), sum(c2))


def create_example_tables(connection):
    connection.executescript(
        "CREATE TABLE R(r TEXT,k TEXT);"
        "CREATE TABLE S(s TEXT,k TEXT,h TEXT);"
        "CREATE TABLE T(t TEXT,h TEXT);"
    )
    connection.executemany("INSERT INTO R VALUES (?,?)", R)
    connection.executemany("INSERT INTO S VALUES (?,?,?)", S)


def limited_query(rows, requires_sort):
    inspected = []

    def scan():
        for row in rows:
            inspected.append(row[0])
            yield row

    eligible = (row for row in scan() if row[1] >= 4)
    if requires_sort:
        eligible = sorted(eligible, key=lambda row: -row[1])
    return [row[0] for row in islice(eligible, 2)], inspected


def e08_plan_costs():
    edges = {"AB": 8, "BC": 4, "CD": 7}
    extra = {
        ("AB", "C"): 9, ("BC", "A"): 3, ("BC", "D"): 10,
        ("CD", "B"): 2, ("ABC", "D"): 8, ("BCD", "A"): 2,
    }
    base = "ABCD"
    best = {table: (0, table) for table in base}
    for pair, cost in edges.items():
        best[pair] = cost, pair
    for size in (2, 3):
        for (subset, addition), cost in extra.items():
            if len(subset) != size:
                continue
            prefix_cost, order = best[subset]
            new_subset = "".join(sorted(subset + addition))
            candidate = (prefix_cost + cost, order + addition)
            if new_subset not in best or candidate < best[new_subset]:
                best[new_subset] = candidate

    def full_cost(order):
        pair = "".join(sorted(order[:2]))
        if pair not in edges:
            return None
        cost = edges[pair]
        for index in (2, 3):
            extension = ("".join(sorted(order[:index])), order[index])
            if extension not in extra:
                return None
            cost += extra[extension]
        return cost

    exhaustive = [
        (cost, order)
        for order in map("".join, permutations(base))
        if (cost := full_cost(order)) is not None
    ]
    assert len(exhaustive) == 8
    assert min(exhaustive) == best[base] == (11, "CDBA")
    greedy = sorted({cost for cost, order in exhaustive if set(order[:2]) == {"B", "C"}})
    assert best["ABC"] == (7, "BCA") and best["BCD"] == (9, "CDB")
    assert greedy == [15, 16]
    return best["ABC"], best["BCD"], best[base], greedy


def e10_outer_join(connection):
    connection.executescript(
        "CREATE TABLE er(k INTEGER);"
        "INSERT INTO er VALUES (1),(2);"
        "CREATE TABLE es(k INTEGER,flag TEXT);"
        "INSERT INTO es VALUES (1,'old'),(1,'new');"
    )
    base = "SELECT er.k,es.flag FROM er LEFT JOIN es ON er.k=es.k "
    where_rows = connection.execute(base + "WHERE es.flag='new' ORDER BY er.k").fetchall()
    on_rows = connection.execute(base + "AND es.flag='new' ORDER BY er.k").fetchall()
    assert where_rows == [(1, "new")] and on_rows == [(1, "new"), (2, None)]
    return where_rows, on_rows


def e11_sqlite_plan(connection):
    connection.execute(
        "CREATE TABLE item(id INTEGER PRIMARY KEY,shelf INTEGER NOT NULL,label TEXT NOT NULL)"
    )
    connection.executemany(
        "INSERT INTO item VALUES (?,?,?)",
        ((i, i % 15, f"item{i}") for i in range(1, 301)),
    )
    query = "SELECT id FROM item WHERE shelf=7 ORDER BY id"
    before = [row[3] for row in connection.execute("EXPLAIN QUERY PLAN " + query)]
    before_result = connection.execute(query).fetchall()
    connection.execute("CREATE INDEX item_shelf ON item(shelf)")
    after = [row[3] for row in connection.execute("EXPLAIN QUERY PLAN " + query)]
    after_result = connection.execute(query).fetchall()
    assert before_result == after_result == [(i,) for i in range(7, 301, 15)]
    assert len(after_result) == 20 and after_result[-1] == (292,)
    assert any(detail.startswith("SCAN item") for detail in before)
    assert any(detail.startswith("SEARCH item") and "item_shelf" in detail for detail in after)
    return before, after, len(after_result)


def main(connection):
    create_example_tables(connection)
    middle, output, steps, totals = run_plans(connection, T)
    assert middle == (6, 3)
    assert output == [("r3", "s3", "t1"), ("r4", "s5", "t2")]
    assert steps == ((15, 10), (10, 9)) and totals == (25, 19)
    assert totals[0] - totals[1] == 2 * (middle[0] - middle[1]) == 6
    assert eq_cardinality({"a": 4, "b": 4}, {"a": 3, "b": 3, "c": 3}) == 24
    assert estimate_cardinality({"a": 4, "b": 4}, {"a": 3, "b": 3, "c": 3}) == 24
    print("正文", middle, output, steps, totals, "均匀且包含例 24")

    a = [("a", 1), ("a", 2), ("b", 2)]
    b = [("a", "x"), ("a", "y"), ("b", "z")]
    joined = nested_join(a, b, lambda row: row[0], lambda row: row[0])
    late = [(r[0], r[1], s[1]) for r, s in joined if r[1] >= 2]
    early = [
        (r[0], r[1], s[1])
        for r, s in nested_join([r for r in a if r[1] >= 2], b, lambda row: row[0], lambda row: row[0])
    ]
    assert (len(joined), len(early)) == (5, 3)
    assert late == early == [("a", 2, "x"), ("a", 2, "y"), ("b", 2, "z")]
    print("QP-E01", len(joined), len(early), early)

    input_rows = [(1, 2), (2, 5), (3, 4), (4, 7)]
    lazy = limited_query(input_rows, False)
    sorted_plan = limited_query(input_rows, True)
    assert lazy == ([2, 3], [1, 2, 3]) and sorted_plan == ([4, 2], [1, 2, 3, 4])
    assert sum(value >= 4 for _, value in input_rows) == 3
    print("QP-E02", lazy, sorted_plan)

    left = list(enumerate([2, 2, 4, 7], 1))
    right = list(enumerate([2, 3, 2, 7, 7], 1))
    comparisons = 0
    pairs = []
    for i, a in left:
        for j, b in right:
            comparisons += 1
            if a == b:
                pairs.append((i, j))
    hashed = [(a[0], b[0]) for a, b in hash_join(left, right, lambda row: row[1], lambda row: row[1])]
    assert Counter(pairs) == Counter(hashed)
    assert pairs == [(1, 1), (1, 3), (2, 1), (2, 3), (4, 4), (4, 5)]
    assert (comparisons, len(left), len(right), len(hashed)) == (20, 4, 5, 6)
    print("QP-E03", (comparisons, len(left), len(right), len(hashed)), pairs)

    lkeys, rkeys = [1, 2, 2, 5], [2, 2, 4, 5, 5]
    merged = list(merge_position_pairs(lkeys, rkeys))
    brute = [
        (a[0], b[0])
        for a, b in nested_join(list(enumerate(lkeys, 1)), list(enumerate(rkeys, 1)),
                                lambda row: row[1], lambda row: row[1])
    ]
    assert merged == brute == [(2, 1), (2, 2), (3, 1), (3, 2), (4, 4), (4, 5)]
    print("QP-E04", len(merged), merged)

    scan = 80
    page_reads = {d: 3 + 1 + d for d in range(81)}
    assert [d for d, cost in page_reads.items() if cost == scan] == [76]
    assert all((cost < scan) == (d < 76) for d, cost in page_reads.items())
    assert page_reads[5] == 9 and page_reads[78] == 82
    print("QP-E05", "tie=76", page_reads[5], page_reads[78])

    rcount = {"a": 6, "b": 2}
    scounts = [{"a": 7, "b": 1, "c": 1}, {"c": 7, "d": 1, "e": 1}]
    estimates = [estimate_cardinality(rcount, count) for count in scounts]
    observed = [eq_cardinality(rcount, count) for count in scounts]
    brute_counts = [
        sum(a == b for a, b in product(Counter(rcount).elements(), Counter(count).elements()))
        for count in scounts
    ]
    assert estimates == [24, 24] and observed == brute_counts == [44, 0]
    errors = [int(abs(a - b)) for a, b in zip(estimates, observed)]
    assert errors == [20, 24]
    print("QP-E06", [int(n) for n in estimates], observed, errors)

    cells = Counter({(True, True): 20, (True, False): 5, (False, True): 20, (False, False): 55})
    total = sum(cells.values())
    p_total = sum(amount for (p, _), amount in cells.items() if p)
    q_total = sum(amount for (_, q), amount in cells.items() if q)
    joint = cells[True, True]
    independent = Fraction(p_total * q_total, total)
    conditional = Fraction(joint, p_total)
    ratio = independent / joint
    assert (p_total, q_total, total, joint) == (25, 40, 100, 20)
    assert (independent, conditional, ratio) == (10, Fraction(4, 5), Fraction(1, 2))
    print("QP-E07", independent, joint, conditional, ratio)

    print("QP-E08", e08_plan_costs())

    full_costs = {"hash": 12 + 9, "merge": 18}
    assert full_costs == {"hash": 21, "merge": 18}
    assert min(full_costs, key=full_costs.get) == "merge"
    print("QP-E09", full_costs)

    print("QP-E10", e10_outer_join(connection))
    print("QP-E11", "SQLite", sqlite3.sqlite_version, e11_sqlite_plan(connection))

    added_t = T + [("t3", "x"), ("t4", "x"), ("t5", "x")]
    new_middle, new_rows, new_steps, new_totals = run_plans(connection, added_t)
    assert new_middle == (6, 9) and len(new_rows) == 14
    assert new_steps == ((15, 25), (19, 27)) and new_totals == (40, 46)
    assert new_totals[1] - new_totals[0] == 6
    print("QP-E12", totals, new_middle, len(new_rows), new_totals, "旧方案多 6")


if __name__ == "__main__":
    with closing(sqlite3.connect(":memory:")) as database:
        main(database)
