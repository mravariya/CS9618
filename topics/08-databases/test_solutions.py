"""28 original reference test methods. Tests are examples, not proof of all inputs."""
import sqlite3
import unittest
from solutions import (MEMBERS, VISITS, audit_keys, normalise_bookings,
                       make_database, query_report, update_visit, snapshot)

class Keys(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(audit_keys(MEMBERS, VISITS),
            {"member_duplicates": [], "visit_duplicates": [], "orphans": []})
    def test_member_duplicate(self):
        self.assertEqual(audit_keys(MEMBERS + [MEMBERS[0]], VISITS)["member_duplicates"], [1])
    def test_visit_duplicate(self):
        self.assertEqual(audit_keys(MEMBERS, VISITS + [VISITS[0]])["visit_duplicates"], [101])
    def test_orphan(self):
        self.assertEqual(audit_keys(MEMBERS, [(9, 88, 0, 0, "2027-01-01")])["orphans"], [9])
    def test_empty(self):
        self.assertEqual(audit_keys([], [])["orphans"], [])

class Normalisation(unittest.TestCase):
    def setUp(self):
        self.rows = [(1, "Asha", 10, "Clay", 7, "Mira", 2),
                     (2, "Bruno", 10, "Clay", 7, "Mira", 1),
                     (1, "Asha", 11, "Print", 7, "Mira", 1)]
    def test_members(self):
        self.assertEqual(normalise_bookings(self.rows)["Member"], [(1, "Asha"), (2, "Bruno")])
    def test_events(self):
        self.assertEqual(normalise_bookings(self.rows)["Event"], [(10, "Clay", 7), (11, "Print", 7)])
    def test_hosts(self):
        self.assertEqual(normalise_bookings(self.rows)["Host"], [(7, "Mira")])
    def test_booking(self):
        self.assertEqual(normalise_bookings(self.rows)["Booking"], [(1, 10, 2), (1, 11, 1), (2, 10, 1)])
    def test_conflict(self):
        with self.assertRaises(ValueError):
            normalise_bookings(self.rows + [(1, "Other", 12, "Ink", 7, "Mira", 1)])
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            normalise_bookings(self.rows + [self.rows[0]])
    def test_empty(self):
        self.assertEqual(normalise_bookings([]), {"Member": [], "Event": [], "Host": [], "Booking": []})

class Database(unittest.TestCase):
    def setUp(self):
        self.db = make_database()
    def tearDown(self):
        self.db.close()
    def test_seed(self):
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM Visit").fetchone()[0], 4)
    def test_fk_enabled(self):
        self.assertEqual(self.db.execute("PRAGMA foreign_keys").fetchone()[0], 1)
    def test_primary_key(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO Member VALUES (1, 'Dara', 'Oak')")
    def test_foreign_key(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO Visit VALUES (105, 99, 20, 2, '2027-01-07')")
    def test_negative_minutes(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("INSERT INTO Visit VALUES (105, 1, -1, 0, '2027-01-07')")
    def test_dictionary(self):
        self.assertEqual([r[1] for r in self.db.execute("PRAGMA table_info(Member)")],
                         ["MemberID", "MemberName", "House"])
    def test_threshold(self):
        self.assertEqual(query_report(self.db, 30), [("Asha", 40), ("Chika", 40)])
    def test_boundary(self):
        self.assertEqual(len(query_report(self.db, 40)), 2)
    def test_no_matches(self):
        self.assertEqual(query_report(self.db, 41), [])
    def test_invalid_threshold(self):
        for x in [-1, True, "30"]:
            with self.assertRaises(ValueError):
                query_report(self.db, x)
    def test_groups(self):
        self.assertEqual(self.db.execute("SELECT MemberID, COUNT(*), SUM(Minutes) FROM Visit GROUP BY MemberID ORDER BY MemberID").fetchall(),
                         [(1, 2, 65), (2, 1, 15), (3, 1, 40)])
    def test_average(self):
        self.assertEqual(self.db.execute("SELECT AVG(Minutes) FROM Visit").fetchone()[0], 30)
    def test_update(self):
        self.assertEqual(update_visit(self.db, 101, 50), 1)
        self.assertEqual(self.db.execute("SELECT Minutes, Fee FROM Visit WHERE VisitID=101").fetchone(), (50, 5.0))
        self.assertEqual(self.db.execute("SELECT Minutes FROM Visit WHERE VisitID=102").fetchone()[0], 40)
    def test_absent_update(self):
        self.assertEqual(update_visit(self.db, 999, 10), 0)
    def test_bad_update(self):
        with self.assertRaises(ValueError):
            update_visit(self.db, 101, -2)
        self.assertEqual(self.db.execute("SELECT Minutes FROM Visit WHERE VisitID=101").fetchone()[0], 25)
    def test_backup_and_rollback(self):
        copy = snapshot(self.db)
        try:
            update_visit(self.db, 101, 99)
            self.assertEqual(copy.execute("SELECT Minutes FROM Visit WHERE VisitID=101").fetchone()[0], 25)
            with self.assertRaises(sqlite3.IntegrityError):
                with self.db:
                    self.db.execute("DELETE FROM Visit WHERE VisitID=103")
                    self.db.execute("INSERT INTO Visit VALUES (105, 99, 10, 1, '2027-01-07')")
            self.assertEqual(self.db.execute("SELECT COUNT(*) FROM Visit WHERE VisitID=103").fetchone()[0], 1)
        finally:
            copy.close()

if __name__ == "__main__":
    unittest.main()
  
