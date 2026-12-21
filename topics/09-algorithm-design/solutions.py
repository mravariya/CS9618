"""Original Topic 9 models, Python 3.10+, standard library only.
No real orders/eligibility decisions: fixtures are fictional classroom data.
"""

def _integer(value, low, high, name):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(name + " outside integer range")

def abstract_request(raw):
    """Lab 1: retain only boxes and express; ignore presentation-only fields.
    Missing required fields raise ValueError. No input object is changed.
    """
    if not isinstance(raw, dict) or "boxes" not in raw or "express" not in raw:
        raise ValueError("boxes and express are required")
    boxes, express = raw["boxes"], raw["express"]
    _integer(boxes, 0, 20, "boxes")
    if type(express) is not bool:
        raise ValueError("express must be Boolean")
    return (boxes, express)

def delivery_quote(boxes, express):
    """Lab 2: fictional integer-credit tariff; 3 per box, express +5 if nonempty."""
    boxes, express = abstract_request({"boxes": boxes, "express": express})
    base = boxes * 3
    surcharge = 5 if express and boxes > 0 else 0
    return base + surcharge

def club_eligible(age, member, guest_pass):
    """Lab 3: invented rule: age >= 12 AND (member OR guest_pass).
    This is a Boolean-reasoning example, not real access approval.
    """
    _integer(age, 0, 120, "age")
    if type(member) is not bool or type(guest_pass) is not bool:
        raise ValueError("flags must be Boolean")
    return age >= 12 and (member or guest_pass)

def summarise_counts(values):
    """Lab 4: process 0..20 values up to first -1 sentinel; ignore unread tail.
    Return (total, count, mean), where mean=None for no accepted values.
    Raise ValueError for invalid consumed input or a missing sentinel.
    A finite supplied sequence models an input stream; it is not file I/O.
    """
    total, count = 0, 0
    for value in values:
        if type(value) is not int:
            raise ValueError("counts must be integers")
        if value == -1:
            return total, count, total / count if count else None
        _integer(value, 0, 20, "count")
        total += value
        count += 1
    raise ValueError("missing sentinel")

def pack_batches(total, capacity):
    """Lab 5: repeated-subtraction refinement, not a claim of efficiency.
    Return (full_batches, remainder); 0<=total<=10000, 1<=capacity<=100.
    Loop invariant: original_total = full_batches*capacity + remaining.
    """
    _integer(total, 0, 10000, "total")
    _integer(capacity, 1, 100, "capacity")
    full_batches, remaining = 0, total
    while remaining >= capacity:
        remaining -= capacity
        full_batches += 1
    return full_batches, remaining

if __name__ == "__main__":
    request = abstract_request({"boxes": 4, "express": True, "colour": "blue"})
    print(delivery_quote(*request))
    print(summarise_counts([4, 0, 6, -1]))
    print(pack_batches(17, 5))
  
