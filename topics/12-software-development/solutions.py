"""Original Topic 12 reference models. Synthetic data; standard library only.
Contracts use ValueError for invalid values, including wrong types. No I/O.
"""


def valid_count(count):
    """Only exact integers 1..12 are accepted (bool is not a seat count)."""
    return type(count) is int and 1 <= count <= 12


def charge(count):
    """R1: seats 1..12; R2: each costs 750 minor units; no discounts."""
    if not valid_count(count):
        raise ValueError("count must be an integer from 1 to 12")
    return count * 750


def quote(count, pricing=charge):
    """Coordinator contract: validate before calling pricing once.

    pricing(valid_count) must return a non-negative integer of minor units.
    Dependency injection is a teaching seam for a stub, not exam notation.
    """
    if not valid_count(count):
        raise ValueError("invalid count")
    total = pricing(count)
    if type(total) is not int or total < 0:
        raise ValueError("invalid pricing result")
    return f"{count} seats: {total} units"


STATES = ("AVAILABLE", "HELD", "CONFIRMED")
EVENTS = ("hold", "pay", "cancel", "expire")
TRANSITIONS = {
    ("AVAILABLE", "hold"): "HELD",
    ("HELD", "pay"): "CONFIRMED",
    ("HELD", "cancel"): "AVAILABLE",
    ("HELD", "expire"): "AVAILABLE",
    ("CONFIRMED", "cancel"): "AVAILABLE",
}


def transition(state, event):
    """Unknown names raise ValueError; known but disallowed events do nothing.

    This is a single synthetic booking state model, not a payment service.
    """
    if state not in STATES or event not in EVENTS:
        raise ValueError("unknown state or event")
    return TRANSITIONS.get((state, event), state)


def trace_events(events, start="AVAILABLE"):
    """Return initial state then one state per event, without mutating events."""
    if start not in STATES:
        raise ValueError("unknown initial state")
    history = [start]
    for event in events:
        history.append(transition(history[-1], event))
    return history


def mean_wait(waits):
    """Exact integer waits >=0; empty list has no mean, represented by None."""
    if any(type(wait) is not int or wait < 0 for wait in waits):
        raise ValueError("waits must be non-negative integers")
    if not waits:
        return None
    return sum(waits) / len(waits)


def enhanced_charge(count, member=False):
    """Perfective R3: members pay 700/seat; others retain 750/seat.

    Strict boolean membership; old non-member behaviour must not regress.
    """
    if not valid_count(count) or type(member) is not bool:
        raise ValueError("invalid count or membership")
    return count * (700 if member else 750)
