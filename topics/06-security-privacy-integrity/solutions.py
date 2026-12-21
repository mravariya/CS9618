"""Safe in-memory teaching models; Python 3.10+, no third-party packages.
Not authentication, encryption or a production data-import service.
All byte parity here is even parity. Checksums/check digits model accidental errors.
"""
import re


def may(role, action):
    """Unknown roles/actions are denied; this is policy, not a login system."""
    rights = {"reader": {"read"}, "clerk": {"read", "append"},
              "manager": {"read", "append", "correct"}}
    return action in rights.get(role, set())


def validate(code, quantity, branch, branches):
    """Return all failed rules in fixed order; do not silently coerce input.
    code: two uppercase ASCII letters + three ASCII digits.
    quantity: an actual int (not bool), inclusive 1..25; branch in reference set.
    """
    errors = []
    if not isinstance(code, str) or not code.strip():
        errors.append("presence")
    if not isinstance(code, str) or len(code) != 5:
        errors.append("length")
    if not isinstance(code, str) or re.fullmatch(r"[A-Z]{2}[0-9]{3}", code) is None:
        errors.append("format")
    if type(quantity) is not int or not 1 <= quantity <= 25:
        errors.append("range")
    if branch not in branches:
        errors.append("existence")
    return errors


def within_limit(value, upper):
    """Upper-bound check only: no implicit lower bound."""
    return type(value) is int and type(upper) is int and value <= upper


def double_entry(first, second):
    """Exact comparison: case/spacing are meaningful, no copy independence proven."""
    return first == second


def check_digit(payload):
    """Original four-ASCII-digit weighted modulo-10 classroom scheme."""
    if not isinstance(payload, str) or re.fullmatch(r"[0-9]{4}", payload) is None:
        raise ValueError("Expected four ASCII digits")
    total = sum(int(ch) * weight for ch, weight in zip(payload, (1, 3, 1, 3)))
    return str((-total) % 10)


def code_ok(code):
    if not isinstance(code, str) or re.fullmatch(r"[0-9]{5}", code) is None:
        return False
    return code[-1] == check_digit(code[:4])


def _bits(bits):
    if not isinstance(bits, str) or not bits or any(ch not in "01" for ch in bits):
        raise ValueError("Expected nonempty binary string")


def add_even(bits):
    """Append parity at the right; groups can be any positive length."""
    _bits(bits)
    return bits + str(bits.count("1") % 2)


def even_ok(frame):
    _bits(frame)
    return frame.count("1") % 2 == 0


def block_frame(rows):
    """Add right-hand row parity, then a bottom column parity row + corner.
    Input is a nonempty rectangular list/tuple of nonempty binary strings.
    """
    if not isinstance(rows, (list, tuple)) or not rows:
        raise ValueError("Expected rows")
    for row in rows:
        _bits(row)
    if len({len(row) for row in rows}) != 1:
        raise ValueError("Ragged block")
    framed = [add_even(row) for row in rows]
    bottom = "".join(str(sum(int(row[col]) for row in framed) % 2)
                     for col in range(len(framed[0])))
    return framed + [bottom]


def parity_report(frame):
    """Report zero-based failing rows/columns, including parity row/column.
    An empty report is not a security guarantee; no automatic correction.
    """
    if not isinstance(frame, (list, tuple)) or len(frame) < 2:
        raise ValueError("Expected framed block")
    for row in frame:
        _bits(row)
    if len({len(row) for row in frame}) != 1 or len(frame[0]) < 2:
        raise ValueError("Invalid framed shape")
    bad_rows = [i for i, row in enumerate(frame) if not even_ok(row)]
    bad_cols = [j for j in range(len(frame[0]))
                if sum(int(row[j]) for row in frame) % 2]
    return bad_rows, bad_cols


def checksum(data):
    """Teaching sum modulo 256, not a cryptographic or protocol implementation."""
    values = list(data)
    if any(type(value) is not int or not 0 <= value <= 255 for value in values):
        raise ValueError("Expected byte integers")
    return sum(values) % 256
