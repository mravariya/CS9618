"""Topic 11 reference models. Original; Python 3.10+, standard library only.
Inputs are already parsed unless a function explicitly accepts strings.
Negative/non-integer counts are rejected, not silently coerced.
Python passes object references by assignment; it has no BYREF keyword.
"""
import math


def whole(value):
    if type(value) is not int or value < 0:
        raise ValueError('expected a non-negative integer')
    return value


def ticket_cost(adults, children):
    """Lab 1: integer currency units; child=4, adult=7; no rounding."""
    return 7 * whole(adults) + 4 * whole(children)


def code_label(text):
    """Lab 2: normalise whitespace/case; exactly two ASCII letters + two digits.
    Return the upper-case two-letter part and numeric suffix, or None.
    String routines are explained in practicals.md; do not assume exam recall.
    """
    if not isinstance(text, str):
        raise ValueError('expected text')
    code = text.strip().upper()
    if len(code) != 4:
        return None
    if not all('A' <= ch <= 'Z' for ch in code[:2]):
        return None
    if not all('0' <= ch <= '9' for ch in code[2:]):
        return None
    return code[:2], int(code[2:])


def dispatch(weight, express):
    """Lab 3: nested selection. Return integer price, including express=3."""
    if type(weight) not in (int, float) or not math.isfinite(weight) or weight <= 0:
        raise ValueError('weight must be finite and positive')
    if type(express) is not bool:
        raise ValueError('express must be Boolean')
    if weight <= 2:
        base = 5
    elif weight <= 5:
        base = 9
    else:
        base = 14
    if express:
        base += 3
    return base


def menu_action(code):
    """CASE model: other input returns a message, never executes an action."""
    if code == 'A':
        return 'add'
    if code == 'V':
        return 'view'
    if code == 'Q':
        return 'quit'
    return 'invalid'


def count_total(n):
    """Lab 4A: count-controlled loop, total of 1..n inclusive."""
    whole(n)
    total = 0
    for value in range(1, n + 1):
        total += value
    return total


def sentinel_total(values):
    """Lab 4B: -1 terminates. Ignore later entries; require terminator.
    Return (sum, number of accepted non-negative integer values).
    Reject invalid values before sentinel. Do not mutate the input.
    """
    total = count = 0
    position = 0
    while position < len(values) and values[position] != -1:
        total += whole(values[position])
        count += 1
        position += 1
    if position == len(values):
        raise ValueError('missing sentinel')
    return total, count


def first_valid_attempt(attempts):
    """Lab 4C: post-condition model, try at least once; accept integer 1..5.
    Exhausting this supplied simulation stream raises ValueError.
    Invalid attempts are strings; no live console is used by tests.
    """
    position = 0
    while True:
        if position == len(attempts):
            raise ValueError('no valid attempt')
        text = attempts[position]
        position += 1
        if isinstance(text, str) and text in ('1', '2', '3', '4', '5'):
            return int(text), position


def mean(total, count):
    """Lab 5 pure function: undefined for zero items, return None."""
    whole(total)
    whole(count)
    if count == 0:
        return None
    return total / count


def add_to_box(box, amount):
    """Lab 5 procedure-like mutation. A one-item list models caller storage.
    This is an analogy for BYREF, not Python parameter-passing equivalence.
    """
    if type(box) is not list or len(box) != 1:
        raise ValueError('expected one-item list')
    old = whole(box[0])
    increment = whole(amount)
    box[0] = old + increment


def session_report(values):
    """Compose smaller interfaces; missing sentinel still rejected."""
    total, count = sentinel_total(values)
    return {'total': total, 'count': count, 'mean': mean(total, count)}
