"""Original Topic 8 reference models. Python 3.10+, standard library only.
Synthetic in-memory data; no external files or services are modified.
"""
import sqlite3

MEMBERS = [(1, "Asha", "Cedar"), (2, "Bruno", "Oak"), (3, "Chika", "Cedar")]
VISITS = [(101, 1, 25, 2.5, "2027-01-05"), (102, 1, 40, 4.0, "2027-01-05"),
          (103, 2, 15, 1.5, "2027-01-06"), (104, 3, 40, 4.0, "2027-01-06")]

def audit_keys(members, visits):
    """Rows use the fixture layout. Return duplicate IDs and orphan visit IDs.
    Deliberately a key-only audit, not full field/type validation.
    """
    seen_m, duplicate_m, seen_v, duplicate_v = set(), set(), set(), set()
    for row in members:
        if row[0] in seen_m:
            duplicate_m.add(row[0])
        seen_m.add(row[0])
    orphans = []
    for row in visits:
        if row[0] in seen_v:
            duplicate_v.add(row[0])
        seen_v.add(row[0])
        if row[1] not in seen_m:
            orphans.append(row[0])
    return {"member_duplicates": sorted(duplicate_m),
            "visit_duplicates": sorted(duplicate_v), "orphans": sorted(orphans)}

def normalise_bookings(rows):
    """Input: (member_id, member_name, event_id, title, host_id, host_name, seats).
    Assumptions: one booking per member/event, one host per event.
    Returns 3NF relations, rejecting inconsistent dependencies/duplicate bookings.
    This checks declared dependencies, it cannot infer business rules from samples.
    """
    members, events, hosts, bookings = {}, {}, {}, {}
    def put(table, key, value):
        if key in table and table[key] != value:
            raise ValueError("Conflicting dependency")
        table[key] = value
    for mid, name, eid, title, hid, host, seats in rows:
        put(members, mid, (name,))
        put(events, eid, (title, hid))
        put(hosts, hid, (host,))
        if (mid, eid) in bookings:
            raise ValueError("Duplicate booking key")
        bookings[mid, eid] = seats
    return {"Member": [(k, *v) for k, v in sorted(members.items())],
            "Event": [(k, *v) for k, v in sorted(events.items())],
            "Host": [(k, *v) for k, v in sorted(hosts.items())],
            "Booking": [(m, e, s) for (m, e), s in sorted(bookings.items())]}

def make_database():
    """Lab 3: SQLite-specific executable schema, not portable exam SQL."""
    con = sqlite3.connect(":memory:")
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript("""
        CREATE TABLE Member (
            MemberID INTEGER NOT NULL PRIMARY KEY,
            MemberName VARCHAR(40) NOT NULL,
            House VARCHAR(20) NOT NULL
        );
        CREATE TABLE Visit (
            VisitID INTEGER NOT NULL PRIMARY KEY,
            MemberID INTEGER NOT NULL,
            Minutes INTEGER NOT NULL CHECK (Minutes >= 0),
            Fee REAL NOT NULL CHECK (Fee >= 0),
            VisitDate DATE NOT NULL,
            FOREIGN KEY (MemberID) REFERENCES Member(MemberID)
        );
    """)
    con.executemany("INSERT INTO Member VALUES (?, ?, ?)", MEMBERS)
    con.executemany("INSERT INTO Visit VALUES (?, ?, ?, ?, ?)", VISITS)
    con.commit()
    return con

def query_report(con, minimum):
    """Lab 4: at most two tables, inclusive threshold, explicit output order."""
    if type(minimum) is not int or minimum < 0:
        raise ValueError("minimum must be a non-negative integer")
    return con.execute("""
        SELECT Member.MemberName, Visit.Minutes
        FROM Member INNER JOIN Visit ON Member.MemberID = Visit.MemberID
        WHERE Visit.Minutes >= ?
        ORDER BY Member.MemberName ASC, Visit.VisitID ASC
    """, (minimum,)).fetchall()

def update_visit(con, visit_id, minutes):
    """Lab 5: atomic bounded maintenance. Fee is minutes / 10 in this toy tariff.
    Returns 0 for an absent visit, 1 for an updated visit; other rows unchanged.
    """
    if type(minutes) is not int or minutes < 0:
        raise ValueError("minutes must be a non-negative integer")
    with con:
        return con.execute("UPDATE Visit SET Minutes = ?, Fee = ? WHERE VisitID = ?",
                           (minutes, minutes / 10, visit_id)).rowcount

def snapshot(con):
    """Commit caller work before backing up. Return a separate in-memory copy."""
    if con.in_transaction:
        raise ValueError("Commit or roll back before backup")
    target = sqlite3.connect(":memory:")
    con.backup(target)
    target.execute("PRAGMA foreign_keys = ON")
    return target

if __name__ == "__main__":
    db = make_database()
    try:
        print(query_report(db, 30))
    finally:
        db.close()
      
