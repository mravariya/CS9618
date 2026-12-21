"""Topic 8 learner starter. Keep reference answers closed on first attempt.
Run: python -m unittest discover -s . -p 'test_*.py' -v
Tests import solutions by default; change that import to starter in a PRIVATE copy.
Never change public tests merely to get a green result.
"""
import sqlite3

def audit_keys(members, visits):
    """Lab 1: return member_duplicates, visit_duplicates, orphans (sorted lists)."""
    raise NotImplementedError

def normalise_bookings(rows):
    """Lab 2: return Member, Event, Host, Booking tuples; reject conflicts/duplicates."""
    raise NotImplementedError

def make_database():
    """Lab 3: create, constrain and seed two tables in :memory:; enable foreign keys."""
    raise NotImplementedError

def query_report(con, minimum):
    """Lab 4: named members and minutes >= minimum, sorted by name then visit ID."""
    raise NotImplementedError

def update_visit(con, visit_id, minutes):
    """Lab 5: validate integer minutes >= 0, update only target, set Fee=minutes/10."""
    raise NotImplementedError

def snapshot(con):
    """Lab 5 extension: independent in-memory backup; reject open transaction."""
    raise NotImplementedError
  
