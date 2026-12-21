"""Topic 13 reference models. Synthetic data, in-memory storage, no external packages.
File hashing is addressing only, not cryptography. See practicals.md for contracts.
"""
from dataclasses import dataclass
from enum import Enum
from fractions import Fraction


class State(Enum):
    AVAILABLE = 1
    LOANED = 2
    REPAIR = 3


@dataclass(frozen=True)
class Tool:
    key: int
    label: str
    state: State = State.AVAILABLE

    def __post_init__(self):
        if type(self.key) is not int or self.key < 0:
            raise ValueError("nonnegative integer key required")
        if not isinstance(self.label, str) or not self.label.strip():
            raise ValueError("nonblank label required")
        if not isinstance(self.state, State):
            raise ValueError("State member required")


def shared_tags(left, right):
    """Distinct tags common to two iterables; inputs are not mutated."""
    return set(left) & set(right)


def dereference(cells, pointer):
    """A checked array-index model of a pointer, NOT a Python memory address."""
    if type(pointer) is not int or not 0 <= pointer < len(cells):
        raise ValueError("invalid simulated pointer")
    return cells[pointer]


def serial_find(records, key):
    """Read arrival order until match or end. None means absent."""
    for item in records:
        if item.key == key:
            return item
    return None


def sequential_insert(records, item):
    """Return new key-ordered list. Precondition: unique keys in ascending order."""
    if any(records[i].key >= records[i + 1].key for i in range(len(records) - 1)):
        raise ValueError("source must have unique ascending keys")
    if any(old.key == item.key for old in records):
        raise ValueError("duplicate key")
    result = list(records)
    at = 0
    while at < len(result) and result[at].key < item.key:
        at += 1
    result.insert(at, item)
    return result


def make_index(records):
    """Key -> slot directory for a sequential file model; rebuild after movement."""
    if len({r.key for r in records}) != len(records):
        raise ValueError("duplicate key")
    return {r.key: slot for slot, r in enumerate(records)}


def indexed_find(records, directory, key):
    slot = directory.get(key)
    if slot is None:
        return None
    if not 0 <= slot < len(records) or records[slot].key != key:
        raise ValueError("stale directory")
    return records[slot]


def _key_size(key, size):
    if type(key) is not int or key < 0 or type(size) is not int or size < 1:
        raise ValueError("nonnegative integer key and positive integer size required")


def remainder_address(key, size):
    _key_size(key, size)
    return key % size


def folded_address(key, size):
    """Sum base-100 chunks from right, then remainder. Example: 123456 -> 12+34+56."""
    _key_size(key, size)
    total = 0
    while key:
        total += key % 100
        key //= 100
    return total % size


class RandomStore:
    """Fixed slots + linear probing. No deletion; reads use the SAME address rule."""
    def __init__(self, size, address=remainder_address):
        _key_size(0, size)
        self.slots = [None] * size
        self.address = address

    def _positions(self, key):
        _key_size(key, len(self.slots))
        start = self.address(key, len(self.slots))
        if type(start) is not int or not 0 <= start < len(self.slots):
            raise ValueError("address outside store")
        for step in range(len(self.slots)):
            yield (start + step) % len(self.slots)

    def put(self, item):
        for slot in self._positions(item.key):
            old = self.slots[slot]
            if old is None or old.key == item.key:
                self.slots[slot] = item
                return slot
        raise OverflowError("store full")

    def get(self, key):
        for slot in self._positions(key):
            item = self.slots[slot]
            if item is None:
                return None
            if item.key == key:
                return item
        return None


def signed(bits):
    if not isinstance(bits, str) or len(bits) < 2 or set(bits) - {'0', '1'}:
        raise ValueError("at least two binary digits required")
    n = int(bits, 2)
    return n - (1 << len(bits)) if bits[0] == '1' else n


def power2(exponent):
    return Fraction(2 ** exponent, 1) if exponent >= 0 else Fraction(1, 2 ** -exponent)


def decode(mantissa, exponent):
    """Binary point just after sign in two's complement mantissa; signed exponent."""
    return Fraction(signed(mantissa), 2 ** (len(mantissa) - 1)) * power2(signed(exponent))


def _widths(m, b):
    if type(m) is not int or type(b) is not int or not 3 <= m <= 16 or not 2 <= b <= 8:
        raise ValueError("teaching limits: mantissa 3..16 bits, exponent 2..8 bits")


def normalise(n, e, m=5, b=4):
    """n is SIGNED mantissa integer, not fraction; exact shifts only; canonical zero."""
    _widths(m, b)
    limit = 2 ** (m - 1)
    emin, emax = -(2 ** (b - 1)), 2 ** (b - 1) - 1
    if type(n) is not int or type(e) is not int or not -limit <= n < limit or not emin <= e <= emax:
        raise ValueError("input pair outside format")
    if n == 0:
        return (0, 0)
    while -limit // 2 <= n < limit // 2:
        n *= 2
        e -= 1
    if e < emin:
        raise ArithmeticError("normalisation underflow: no subnormal model")
    return n, e


def encode_positive(x, m=5, b=4):
    """Nonnegative int/Fraction -> (signed mantissa integer, exponent).
    Normalised model, no subnormals, nearest/ties-to-even. Exact out-of-range
    nonzero inputs reject BEFORE rounding. Python float inputs deliberately reject.
    """
    _widths(m, b)
    if type(x) is not int and not isinstance(x, Fraction):
        raise ValueError("use int or exact Fraction")
    x = Fraction(x)
    if x < 0:
        raise ValueError("positive encoder only; decode supports both signs")
    if x == 0:
        return 0, 0
    limit = 2 ** (m - 1)
    emin, emax = -(2 ** (b - 1)), 2 ** (b - 1) - 1
    if x < power2(emin - 1):
        raise ArithmeticError("underflow")
    if x > Fraction(limit - 1, limit) * power2(emax):
        raise OverflowError("overflow")
    e = 0
    while x < power2(e - 1):
        e -= 1
    while x >= power2(e):
        e += 1
    n = round(x * limit / power2(e))
    if n == limit:
        n //= 2
        e += 1
    if e > emax:
        raise OverflowError("rounded exponent overflow")
    return n, e


def pair_value(n, e, m=5):
    """Exact oracle for pairs emitted above; not a finite-width input validator."""
    return Fraction(n, 2 ** (m - 1)) * power2(e)
