"""Reproduce the toy star schema, rollups, joins, and scan experiment."""

from fractions import Fraction as F
import json
from pathlib import Path
import sqlite3
from struct import Struct


FACTS = (
    ("O1", 1, 1, 1, 1, 1, 10, 0),
    ("O2", 1, 1, 1, 1, 2, 20, None),
    ("O1", 2, 1, 1, 2, 1, 30, 2),
    ("O3", 1, 1, 2, 1, 4, 40, None),
    ("O4", 1, 2, 1, 1, 5, 50, 0),
    ("O5", 1, 2, 2, 2, 8, 80, None),
    ("O6", 1, 3, 1, 2, 6, 60, 1),
    ("O7", 1, 3, 2, 1, 7, 70, 0),
)

INSERT_FACT = "INSERT INTO fact_sale VALUES (?,?,?,?,?,?,?,?)"
REGION_SUMMARY = """SELECT month, region, SUM(amount), COUNT(amount)
FROM sale GROUP BY month, region ORDER BY month, region"""
MONTH_SUMMARY = """SELECT month, SUM(amount), COUNT(amount)
FROM sale GROUP BY month ORDER BY month"""


def connect():
    db = sqlite3.connect(":memory:")
    db.executescript("""
        PRAGMA foreign_keys = ON;
        CREATE TABLE dim_day(day_key INTEGER PRIMARY KEY, day TEXT NOT NULL, month TEXT NOT NULL);
        CREATE TABLE dim_store(store_key INTEGER PRIMARY KEY, region TEXT NOT NULL);
        CREATE TABLE dim_product(product_key INTEGER PRIMARY KEY, category TEXT NOT NULL);
        CREATE TABLE fact_sale(
            order_id TEXT NOT NULL, line_no INT NOT NULL,
            day_key INT NOT NULL REFERENCES dim_day(day_key),
            store_key INT NOT NULL REFERENCES dim_store(store_key),
            product_key INT NOT NULL REFERENCES dim_product(product_key),
            qty INT NOT NULL, amount INT NOT NULL, coupon INT,
            PRIMARY KEY(order_id, line_no)
        );
        INSERT INTO dim_day VALUES (1,'2025-01-01','01'),(2,'2025-01-02','01'),(3,'2025-02-01','02');
        INSERT INTO dim_store VALUES (1,'N'),(2,'S');
        INSERT INTO dim_product VALUES (1,'Tea'),(2,'Food');
        CREATE VIEW sale AS
        SELECT f.order_id, f.line_no, d.day, d.month, s.region, p.category, f.qty, f.amount, f.coupon
        FROM fact_sale AS f
        JOIN dim_day AS d USING(day_key)
        JOIN dim_store AS s USING(store_key)
        JOIN dim_product AS p USING(product_key);
    """)
    with db:
        db.executemany(INSERT_FACT, FACTS)
    return db


def rows(db, sql, values=()):
    return db.execute(sql, values).fetchall()


def refresh_month(db, month):
    with db:
        db.execute("DELETE FROM month_cache WHERE month=?", (month,))
        db.execute("""INSERT INTO month_cache
                      SELECT month, SUM(amount), COUNT(amount) FROM sale
                      WHERE month=? GROUP BY month""", (month,))


def course_scan():
    row_format = Struct("<8q")
    item_format = Struct("<q")
    data = [(i, 1 + i % 2, i % 3, 2 * i, i + 4, 1, 0, 0) for i in range(10000)]
    row_bytes = b"".join(row_format.pack(*source_row) for source_row in data)
    columns = [b"".join(item_format.pack(value) for value in column) for column in zip(*data)]
    row_amounts = [row[3] for row in row_format.iter_unpack(row_bytes) if row[1] == 1 and row[2] == 0]
    wanted_bytes = [columns[i] for i in (1, 2, 3)]
    fields = [item_format.iter_unpack(column) for column in wanted_bytes]
    column_amounts = [amount for (month,), (region,), (amount,) in zip(*fields) if month == 1 and region == 0]
    assert row_amounts == column_amounts
    return len(row_amounts), sum(row_amounts), len(row_bytes), sum(map(len, wanted_bytes))


def check_page_numbering():
    root = Path(__file__).resolve().parents[3]
    page = json.loads((root / "content/pages/data-warehouses.json").read_text(encoding="utf-8"))
    assert len(page["exercises"]) == 12
    for i, exercise in enumerate(page["exercises"], 1):
        question, answer, check = exercise["description"].splitlines()
        assert question.startswith(f"DW-E{i:02d}｜题目：")
        assert answer.startswith("解析：") and check.startswith("掌握检查：")


def main():
    check_page_numbering()
    db = connect()
    regions = rows(db, REGION_SUMMARY)
    assert regions == [("01", "N", 110, 4), ("01", "S", 120, 2), ("02", "N", 60, 1), ("02", "S", 70, 1)]
    assert rows(db, MONTH_SUMMARY) == [("01", 230, 6), ("02", 130, 2)]
    jan = [F(total, count) for m, _, total, count in regions if m == "01"]
    assert jan == [F(55, 2), F(60)]
    assert sum(jan) / 2 == F(175, 4) and F(230, 6) == F(115, 3)
    print("lesson: January region states (110,4),(120,2); merged average 115/3 versus naive 175/4")

    assert rows(db, "SELECT COUNT(*),COUNT(DISTINCT order_id) FROM sale") == [(8, 7)]
    assert rows(db, "SELECT line_no FROM fact_sale WHERE order_id='O1' ORDER BY line_no") == [(1,), (2,)]
    try:
        with db:
            db.execute(INSERT_FACT, FACTS[0])
    except sqlite3.IntegrityError:
        pass
    else:
        raise AssertionError("duplicate order line was accepted")
    print("DW-E01: eight atomic lines and seven orders; composite key rejects an exact duplicate")

    by_category = rows(db, """SELECT region,category,SUM(amount),COUNT(*)
        FROM sale WHERE month='01' GROUP BY region,category ORDER BY region,category""")
    assert by_category == [("N", "Food", 30, 1), ("N", "Tea", 80, 3), ("S", "Food", 80, 1), ("S", "Tea", 40, 1)]
    print("DW-E02: January region/category states N Food (30,1), N Tea (80,3), S Food (80,1), S Tea (40,1)")

    year = rows(db, "SELECT region,SUM(amount),COUNT(amount) FROM sale GROUP BY region ORDER BY region")
    assert year == [("N", 170, 5), ("S", 190, 3)]
    assert sum(F(total, count) for _, total, count in year) / 2 == F(146, 3)
    assert rows(db, "SELECT AVG(amount),SUM(amount),COUNT(amount) FROM sale") == [(45.0, 360, 8)]
    print("DW-E03: yearly regional naive average 146/3; exact merged mean 45")

    assert rows(db, """SELECT COUNT(*),COUNT(coupon),SUM(coupon)
        FROM sale WHERE month='01'""") == [(6, 3, 2)]
    average, = rows(db, "SELECT AVG(coupon) FROM sale WHERE month='01'")[0]
    assert abs(average - float(F(2, 3))) < 1e-12
    print("DW-E04: January coupon row count 6, non-NULL count 3, sum 2, average 2/3")

    counts = rows(db, """SELECT category,COUNT(DISTINCT order_id)
        FROM sale WHERE month='01' GROUP BY category ORDER BY category""")
    assert counts == [("Food", 2), ("Tea", 4)]
    assert rows(db, "SELECT COUNT(DISTINCT order_id) FROM sale WHERE month='01'") == [(5,)]
    print("DW-E05: January category counts 2 and 4; distinct order count 5")

    units = rows(db, """SELECT region,SUM(amount),SUM(qty)
        FROM sale WHERE month='01' GROUP BY region ORDER BY region""")
    assert units == [("N", 110, 9), ("S", 120, 12)]
    assert F(sum(row[1] for row in units), sum(row[2] for row in units)) == F(230, 21)
    assert sum(F(a, q) for _, a, q in units) / 2 == F(100, 9)
    print("DW-E06: regional amount per unit 110/9 and 10; pooled 230/21, naive 100/9")

    late = connect()
    late.execute("CREATE TABLE month_cache(month TEXT PRIMARY KEY, total INT, n INT)")
    for month in ("01", "02"):
        refresh_month(late, month)
    cache_copy = rows(late, "SELECT * FROM month_cache ORDER BY month")
    with late:
        late.execute(INSERT_FACT, ("O8", 1, 2, 1, 2, 2, 25, None))
    assert cache_copy == rows(late, "SELECT * FROM month_cache ORDER BY month")
    assert rows(late, MONTH_SUMMARY) == [("01", 255, 7), ("02", 130, 2)]
    refresh_month(late, "01")
    refresh_month(late, "01")
    assert rows(late, "SELECT * FROM month_cache ORDER BY month") == rows(late, MONTH_SUMMARY)
    late.close()
    print("DW-E07: late line makes January (255,7); refresh is idempotent and February is unchanged")

    roll = rows(db, """SELECT 'detail',month,region,SUM(amount),COUNT(amount) FROM sale GROUP BY month,region
        UNION ALL SELECT 'month',month,NULL,SUM(amount),COUNT(amount) FROM sale GROUP BY month
        UNION ALL SELECT 'total',NULL,NULL,SUM(amount),COUNT(amount) FROM sale""")
    expected = {
        *(("detail", *entry) for entry in regions),
        ("month", "01", None, 230, 6), ("month", "02", None, 130, 2),
        ("total", None, None, 360, 8),
    }
    assert set(roll) == expected and len(roll) == 7
    print("DW-E08: UNION ALL yields 4 detail buckets, 2 monthly buckets, 1 total (360,8)")

    db.executescript("""
        CREATE TABLE store_history(
            version_id INT PRIMARY KEY, store_key INT NOT NULL, region TEXT NOT NULL,
            begins_at TEXT NOT NULL, ends_at TEXT);
        INSERT INTO store_history VALUES
        (11,1,'N','2025-01-01','2025-02-01'),
        (12,1,'E','2025-02-01',NULL),
        (21,2,'S','2025-01-01',NULL);
    """)
    assert rows(db, """SELECT COUNT(*),SUM(f.amount) FROM fact_sale AS f
        JOIN store_history AS h USING(store_key)""") == [(13, 530)]
    accurate = rows(db, """SELECT h.region, SUM(f.amount) FROM fact_sale AS f
        JOIN dim_day AS d USING(day_key)
        JOIN store_history AS h ON f.store_key=h.store_key AND d.day>=h.begins_at
            AND (d.day<h.ends_at OR h.ends_at IS NULL)
        GROUP BY h.region ORDER BY h.region""")
    assert accurate == [("E", 60), ("N", 110), ("S", 190)]
    print("DW-E09: naive version join has 13 rows and 530 total; time join gives E,N,S 60,110,190")

    db.executescript("""
        CREATE TABLE product_tag(product_key INT, tag TEXT, PRIMARY KEY(product_key,tag));
        INSERT INTO product_tag VALUES (1,'hot'),(1,'cafe'),(2,'meal');
    """)
    assert rows(db, """SELECT COUNT(*),SUM(amount) FROM fact_sale
        JOIN product_tag USING(product_key)""") == [(13, 550)]
    assert rows(db, """SELECT COUNT(*),SUM(f.amount) FROM fact_sale AS f
        WHERE EXISTS (SELECT 1 FROM product_tag AS t
        WHERE t.product_key=f.product_key AND t.tag IN ('hot','cafe'))""") == [(5, 190)]
    print("DW-E10: joining a one-to-many bridge inflates total to 550; EXISTS counts matching lines once")

    count, amount, row_bytes, col_bytes = course_scan()
    assert (count, amount, row_bytes, col_bytes) == (1667, 16663332, 640000, 240000)
    assert F(col_bytes, row_bytes) == F(3, 8) and row_bytes - col_bytes == 400000
    print("DW-E11: both scans return (1667,16663332); logical bytes 640000 versus 240000")

    jan_tea = "SELECT SUM(amount) FROM sale WHERE month='01' AND category='Tea'"
    assert rows(db, jan_tea) == [(120,)]
    with db:
        db.execute("UPDATE fact_sale SET product_key=2 WHERE order_id='O1' AND line_no=1")
        db.execute("UPDATE fact_sale SET product_key=1 WHERE order_id='O1' AND line_no=2")
    assert rows(db, REGION_SUMMARY) == regions and rows(db, jan_tea) == [(140,)]
    db.close()
    print("DW-E12: identical region summaries cannot fix January Tea revenue; 120 or 140")

    baseline = connect()
    rolled = rows(baseline, """SELECT month,SUM(amount),SUM(n) FROM
        (SELECT month,region,SUM(amount) AS amount,COUNT(amount) AS n FROM sale GROUP BY month,region)
        GROUP BY month ORDER BY month""")
    assert rolled == rows(baseline, MONTH_SUMMARY)
    baseline.close()
    print(f"project: direct and two-stage monthly totals agree; SQLite {sqlite3.sqlite_version}")


if __name__ == "__main__":
    main()
