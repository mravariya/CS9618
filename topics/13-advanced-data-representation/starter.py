"""Topic13 student workspace. Work on a COPY; never overwrite teacher solutions.
Complete TODOs, predict results, then rename your copy solutions.py beside tests.
Use only synthetic data. No actual memory addresses or disk files are required.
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
        # TODO: nonnegative strict int key, nonblank string, State member.
        raise NotImplementedError


def shared_tags(left, right):
    raise NotImplementedError


def dereference(cells, pointer):
    raise NotImplementedError


def serial_find(records, key):
    raise NotImplementedError


def sequential_insert(records, item):
    raise NotImplementedError


def make_index(records):
    raise NotImplementedError


def indexed_find(records, directory, key):
    raise NotImplementedError


def remainder_address(key, size):
    raise NotImplementedError


def folded_address(key, size):
    raise NotImplementedError


class RandomStore:
    def __init__(self, size, address=remainder_address):
        # Public slots list is required by the learning contract.
        raise NotImplementedError

    def put(self, item):
        raise NotImplementedError

    def get(self, key):
        raise NotImplementedError


def signed(bits):
    raise NotImplementedError


def decode(mantissa, exponent):
    raise NotImplementedError


def normalise(n, e, m=5, b=4):
    raise NotImplementedError


def encode_positive(x, m=5, b=4):
    raise NotImplementedError


def pair_value(n, e, m=5):
    # Supplied independent exact arithmetic scaffold (does not validate widths).
    scale = Fraction(2 ** e, 1) if e >= 0 else Fraction(1, 2 ** -e)
    return Fraction(n, 2 ** (m - 1)) * scale
