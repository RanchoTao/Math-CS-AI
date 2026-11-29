"""Execute the SQL examples and check the functional-dependency calculations."""

from contextlib import closing
from itertools import combinations, product
import sqlite3


def check(label, actual, expected):
    assert actual == expected, f"{label}: {actual!r} != {expected!r}"
    print(f"{label}: {actual}")


def subsets(items):
    values = tuple(items)
    for size in range(len(values) + 1):
        for group in combinations(values, size):
            yield frozenset(group)


def closure(attributes, dependencies):
    result = set(attributes)
    while True:
        added = set()
        for left, right in dependencies:
            if set(left) <= result:
                added.update(right)
        if added <= result:
            return frozenset(result)
        result.update(added)


def candidate_keys(attributes, dependencies):
    keys = []
    for group in subsets(attributes):
        if closure(group, dependencies) == set(attributes):
            if not any(key <= group for key in keys):
                keys.append(group)
    return keys


def holds(rows, left, right):
    observed = {}
    for row in rows:
        key = tuple(row[index] for index in left)
        value = tuple(row[index] for index in right)
        if key in observed and observed[key] != value:
            return False
        observed[key] = value
    return True


def lesson(db):
    rows = [
        ("r1", "k1", "A", "北楼"),
        ("r1", "k2", "B", "南楼"),
        ("r2", "k1", "A", "北楼"),
        ("r3", "k1", "C", "北楼"),
    ]
    assert holds(rows, (0, 1), (2,)) and holds(rows, (2,), (3,))
    db.execute("CREATE TABLE Borrow(reader, kit, room, building)")
    db.executemany("INSERT INTO Borrow VALUES(?, ?, ?, ?)", rows)
    db.execute("CREATE VIEW Loan AS SELECT DISTINCT reader,kit,room FROM Borrow")
    db.execute("CREATE VIEW Room AS SELECT DISTINCT room,building FROM Borrow")
    result = db.execute(
        "SELECT reader,kit,room,building FROM Loan JOIN Room USING(room) ORDER BY reader,kit"
    ).fetchall()
    check("worked join", result, rows)
    counts = db.execute("SELECT (SELECT COUNT(*) FROM Loan), (SELECT COUNT(*) FROM Room)").fetchone()
    check("worked projection sizes", counts, (4, 3))

    db.execute("CREATE TEMP TABLE Tiny(a,x,b)")
    valid = 0
    for instance in subsets(product(range(2), repeat=3)):
        if not holds(instance, (1,), (2,)):
            continue
        db.execute("DELETE FROM Tiny")
        db.executemany("INSERT INTO Tiny VALUES(?,?,?)", instance)
        restored = db.execute(
            """
            SELECT DISTINCT a,x,b
            FROM (SELECT DISTINCT a,x FROM Tiny)
            JOIN (SELECT DISTINCT x,b FROM Tiny) USING(x)
            """
        ).fetchall()
        assert set(restored) == instance
        valid += 1
    check("lossless binary instances satisfying x→b", valid, 49)


def sql_exercises(db):
    db.executescript(
        """
        PRAGMA foreign_keys=ON;
        CREATE TABLE Person(person_id INTEGER PRIMARY KEY, name TEXT NOT NULL);
        CREATE TABLE Visit(
            id INTEGER PRIMARY KEY,
            person_id INTEGER NOT NULL REFERENCES Person(person_id),
            room TEXT NOT NULL,
            minutes INTEGER CHECK(minutes>=0)
        );
        """
    )
    db.executemany("INSERT INTO Person VALUES(?,?)", [(1,"安"), (2,"柏"), (3,"岑"), (4,"丁")])
    visits = [(10,1,"A",12), (11,1,"A",8), (12,1,"B",None), (13,2,"A",5),
              (14,2,"C",0), (15,4,"B",None)]
    db.executemany("INSERT INTO Visit VALUES(?,?,?,?)", visits)
    trials = [
        ("INSERT INTO Person VALUES(?,?)", (1,"新名")),
        ("INSERT INTO Visit VALUES(?,?,?,?)", (16,99,"A",4)),
        ("INSERT INTO Visit VALUES(?,?,?,?)", (16,2,"B",None)),
        ("INSERT INTO Visit VALUES(?,?,?,?)", (17,2,"B",-1)),
    ]
    outcomes = []
    for statement, values in trials:
        db.execute("SAVEPOINT insertion")
        try:
            db.execute(statement, values)
        except sqlite3.IntegrityError as error:
            outcomes.append(error.sqlite_errorname)
        else:
            outcomes.append("accepted")
        finally:
            db.execute("ROLLBACK TO insertion")
            db.execute("RELEASE insertion")
    check("RD-E01 constraints", outcomes, [
        "SQLITE_CONSTRAINT_PRIMARYKEY", "SQLITE_CONSTRAINT_FOREIGNKEY", "accepted",
        "SQLITE_CONSTRAINT_CHECK",
    ])
    assert db.execute("SELECT * FROM Visit ORDER BY id").fetchall() == visits

    projected = db.execute("SELECT room FROM Visit WHERE minutes>=0 ORDER BY id").fetchall()
    distinct = db.execute("SELECT DISTINCT room FROM Visit WHERE minutes>=0 ORDER BY room").fetchall()
    check("RD-E02 projection", (projected, distinct), (
        [("A",), ("A",), ("A",), ("C",)], [("A",), ("C",)]
    ))

    cross = db.execute("SELECT COUNT(*) FROM Person CROSS JOIN Visit").fetchone()[0]
    joined = db.execute(
        """
        SELECT p.name,v.room FROM Person p JOIN Visit v ON p.person_id=v.person_id ORDER BY v.id
        """
    ).fetchall()
    check("RD-E03 product, join, and distinct sizes", (cross, len(joined), len(set(joined))), (24, 6, 5))
    check("RD-E03 joined rows", joined, [
        ("安","A"), ("安","A"), ("安","B"), ("柏","A"), ("柏","C"), ("丁","B"),
    ])

    filters = []
    for condition in ("minutes>=8", "NOT (minutes>=8)", "minutes IS NULL", "minutes = NULL"):
        filters.append([row[0] for row in db.execute(f"SELECT id FROM Visit WHERE {condition} ORDER BY id")])
    check("RD-E04 four filters", filters, [[10, 11], [13, 14], [12, 15], []])

    grouped = db.execute(
        "SELECT room,COUNT(*),COUNT(minutes),SUM(minutes) FROM Visit GROUP BY room ORDER BY room"
    ).fetchall()
    missing = db.execute(
        "SELECT room FROM Visit GROUP BY room HAVING COUNT(minutes)=0 ORDER BY room"
    ).fetchall()
    check("RD-E05 groups and HAVING", (grouped, missing), (
        [("A",3,3,25), ("B",2,0,None), ("C",1,1,0)], [("B",)]
    ))

    from_clause = "FROM Person p LEFT JOIN Visit v ON p.person_id=v.person_id"
    group_clause = "GROUP BY p.person_id ORDER BY p.person_id"
    on_rows = db.execute(
        f"SELECT p.person_id,COUNT(v.id) {from_clause} AND v.minutes>=8 {group_clause}"
    ).fetchall()
    where_rows = db.execute(
        f"SELECT p.person_id,COUNT(v.id) {from_clause} WHERE v.minutes>=8 {group_clause}"
    ).fetchall()
    all_on_rows = db.execute(
        f"SELECT p.person_id,COUNT(*) {from_clause} AND v.minutes>=8 {group_clause}"
    ).fetchall()
    check("RD-E06 ON, WHERE, and padded-row counts", (on_rows, where_rows, all_on_rows), (
        [(1,2), (2,0), (3,0), (4,0)], [(1,2)], [(1,2), (2,1), (3,1), (4,1)],
    ))

    anti = db.execute(
        """
        SELECT p.person_id FROM Person p
        WHERE NOT EXISTS (
            SELECT 1 FROM Visit v WHERE v.person_id=p.person_id AND v.room='A'
        )
        ORDER BY p.person_id
        """
    ).fetchall()
    difference = db.execute(
        """
        SELECT person_id FROM Person
        EXCEPT SELECT person_id FROM Visit WHERE room='A'
        ORDER BY person_id
        """
    ).fetchall()
    check("RD-E07 NOT EXISTS and EXCEPT", (anti, difference), ([(3,), (4,)], [(3,), (4,)]))


def design_exercises(db):
    borrow_attributes = ("reader", "kit", "room", "building")
    borrow_rules = [(("reader","kit"), ("room",)), (("room",), ("building",))]
    groups = [("room",), ("reader",), ("reader","kit")]
    trial_closures = [sorted(closure(group, borrow_rules)) for group in groups]
    check("RD-E08 closures", trial_closures, [["building","room"], ["reader"], sorted(borrow_attributes)])
    check("RD-E08 keys", [sorted(key) for key in candidate_keys(borrow_attributes, borrow_rules)],
          [["kit", "reader"]])

    tag_rules = [(("member",), ("member_name",)), (("member","kit"), ("room",))]
    tag_keys = candidate_keys(("member", "kit", "member_name", "room"), tag_rules)
    assert tag_keys == [frozenset(("member", "kit"))]
    assert "member_name" in closure(("member",), tag_rules) and "member_name" not in tag_keys[0]
    tag_rows = [("m1","k1","安","A"), ("m1","k2","安","B"), ("m2","k1","柏","A")]
    db.execute("CREATE TABLE Tag(member,kit,member_name,room)")
    db.executemany("INSERT INTO Tag VALUES(?,?,?,?)", tag_rows)
    db.execute("CREATE VIEW MemberInfo AS SELECT DISTINCT member,member_name FROM Tag")
    db.execute("CREATE VIEW Allocation AS SELECT DISTINCT member,kit,room FROM Tag")
    tag_counts = db.execute(
        "SELECT (SELECT COUNT(*) FROM MemberInfo), (SELECT COUNT(*) FROM Allocation)"
    ).fetchone()
    tag_join = db.execute(
        "SELECT member,kit,member_name,room FROM MemberInfo JOIN Allocation USING(member) ORDER BY member,kit"
    ).fetchall()
    check("RD-E09 key, projection sizes, and restored rows",
          (sorted(tag_keys[0]), tag_counts, tag_join), (["kit","member"], (2,3), tag_rows))

    db.execute("CREATE TABLE Seat(student,session,desk)")
    db.executemany("INSERT INTO Seat VALUES(?,?,?)", [("r1","S","D1"), ("r2","S","D2"), ("r1","T","D3")])
    db.execute("CREATE VIEW StudentSession AS SELECT DISTINCT student,session FROM Seat")
    db.execute("CREATE VIEW SessionDesk AS SELECT DISTINCT session,desk FROM Seat")
    db.execute(
        "CREATE VIEW RebuiltSeat AS SELECT student,session,desk FROM StudentSession JOIN SessionDesk USING(session)"
    )
    seat_counts = db.execute(
        """
        SELECT (SELECT COUNT(*) FROM StudentSession), (SELECT COUNT(*) FROM SessionDesk),
               (SELECT COUNT(*) FROM RebuiltSeat)
        """
    ).fetchone()
    spurious = db.execute(
        "SELECT * FROM RebuiltSeat EXCEPT SELECT * FROM Seat ORDER BY student,session,desk"
    ).fetchall()
    assert not db.execute("SELECT * FROM Seat EXCEPT SELECT * FROM RebuiltSeat").fetchall()
    check("RD-E10 projection and join sizes, and spurious rows", (seat_counts, spurious), (
        (3,3,5), [("r1","S","D2"), ("r2","S","D1")],
    ))

    attributes = frozenset("ABCD")
    rules = [("AB","CD"), ("C","B"), ("D","A")]
    keys = candidate_keys("ABCD", rules)
    prime = frozenset().union(*keys)
    implied = [(left, right) for left in subsets("ABCD") for right in closure(left, rules) - left]
    assert all(closure(left, rules) == attributes or right in prime for left, right in implied)
    assert closure("C", rules) != attributes
    check("RD-E11 closures, keys, and prime attributes", (
        "".join(sorted(closure("C", rules))), "".join(sorted(closure("D", rules))),
        ["".join(sorted(key)) for key in keys], "".join(sorted(prime)),
    ), ("BC","AD",["AB","AC","BD","CD"],"ABCD"))

    left_attributes, right_attributes = frozenset("BC"), frozenset("ACD")
    left_rules, right_rules = [("C","B")], [("D","A"), ("AC","D")]
    assert closure(left_attributes & right_attributes, rules) >= left_attributes
    for local_attributes, local_rules in ((left_attributes,left_rules), (right_attributes,right_rules)):
        for group in subsets(sorted(local_attributes)):
            assert closure(group, local_rules) == closure(group, rules) & local_attributes
    assert closure("AB", left_rules + right_rules) == set("AB")

    cb_rows = [("c1","b1"), ("c2","b1")]
    acd_rows = [("a1","c1","d1"), ("a1","c2","d2")]
    assert holds(cb_rows, (0,), (1,))
    assert holds(acd_rows, (2,), (0,)) and holds(acd_rows, (0,1), (2,))
    db.execute("CREATE TABLE CB(c,b)")
    db.execute("CREATE TABLE ACD(a,c,d)")
    db.executemany("INSERT INTO CB VALUES(?,?)", cb_rows)
    db.executemany("INSERT INTO ACD VALUES(?,?,?)", acd_rows)
    witness = db.execute("SELECT a,b,c,d FROM CB JOIN ACD USING(c) ORDER BY c").fetchall()
    assert not holds(witness, (0,1), (2,3))
    check("RD-E12 local dependency closure and joined witness",
          ("".join(sorted(closure("AB", left_rules + right_rules))), witness),
          ("AB", [("a1","b1","c1","d1"), ("a1","b1","c2","d2")]))


if __name__ == "__main__":
    print(f"SQLite {sqlite3.sqlite_version}")
    # Keep the exercises' connection separate so PRAGMA precedes any inserts.
    with closing(sqlite3.connect(":memory:")) as database:
        lesson(database)
    with closing(sqlite3.connect(":memory:")) as database:
        sql_exercises(database)
        design_exercises(database)
