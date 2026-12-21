"""Topic 12: replace each TODO from practicals.md, then test.
Use only synthetic data. Paper 2 answers are pseudocode, not Python.
"""


def valid_count(count):
    raise NotImplementedError("Lab 1: strict integer count in 1..12")


def charge(count):
    raise NotImplementedError("Lab 1: 750 minor units per seat")


def quote(count, pricing=charge):
    raise NotImplementedError("Lab 2: coordinator with pricing stub seam")


def transition(state, event):
    raise NotImplementedError("Lab 3: implement the state table")


def trace_events(events, start="AVAILABLE"):
    raise NotImplementedError("Lab 3: include initial state in result")


def mean_wait(waits):
    raise NotImplementedError("Lab 4: fix sum/count; empty returns None")


def enhanced_charge(count, member=False):
    raise NotImplementedError("Lab 5: members 700/seat; retain others")
