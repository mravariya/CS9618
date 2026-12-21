"""Topic 9 learner starter. Python 3.10+, no third-party packages.
Read practicals.md for all contracts; implement privately before opening answers.
Public tests import solutions. Change that import to starter in a PRIVATE copy
when testing your work; unchanged public tests only test the reference.
"""

def abstract_request(raw):
    """Return (boxes,express), retaining only relevant fields; validate contract."""
    raise NotImplementedError

def delivery_quote(boxes, express):
    """3 credits/box plus 5 express credits only when boxes > 0."""
    raise NotImplementedError

def club_eligible(age, member, guest_pass):
    """Invented rule age>=12 AND (member OR guest_pass); validate types/ranges."""
    raise NotImplementedError

def summarise_counts(values):
    """Read to first -1; return total,count,mean (None if no data)."""
    raise NotImplementedError

def pack_batches(total, capacity):
    """Use repeated subtraction to return full batches and remainder."""
    raise NotImplementedError
  
