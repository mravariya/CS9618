"""Original Topic 20 reference models; Python 3.10+, standard library only.
Toy ISA and relational functions are models, NOT assembly/Prolog interpreters.
All file demos operate on caller-supplied scratch paths. Never use real records.
"""
from dataclasses import dataclass
import csv
import struct


def operand(mode, arg, memory, *, ix=0, pc=0):
    """Return operand value. Relative base is the NEXT instruction address pc."""
    def cell(address):
        if type(address) is not int or not 0 <= address < len(memory):
            raise IndexError("address outside memory")
        return memory[address]
    if mode == "immediate":
        return arg
    if mode == "direct":
        return cell(arg)
    if mode == "indirect":
        return cell(cell(arg))
    if mode == "indexed":
        return cell(arg + ix)
    if mode == "relative":
        return cell(pc + arg)
    raise ValueError("unknown addressing mode")


def total_nonnegative(values):
    """Procedural example: explicit state, validation, iteration, return."""
    total = 0
    for value in values:
        if type(value) is not int or value < 0:
            raise ValueError("expected nonnegative integer")
        total += value
    return total


class Item:
    """Underscore is a Python convention, not access-control enforcement."""
    def __init__(self, code, days):
        if not isinstance(code, str) or not code.strip():
            raise ValueError("nonempty code required")
        self._code = code
        self.set_days(days)

    def get_code(self):
        return self._code

    def get_days(self):
        return self._days

    def set_days(self, days):
        if type(days) is not int or days < 1:
            raise ValueError("days must be a positive integer")
        self._days = days

    def fee(self):
        return self._days * 2


class Kit(Item):
    def fee(self):
        return super().fee() + 3


class Basket:
    """Aggregation: retains references to independently created Items."""
    def __init__(self, items=()):
        self._items = list(items)
        if not all(isinstance(item, Item) for item in self._items):
            raise TypeError("basket expects Item objects")

    def total_fee(self):
        return sum(item.fee() for item in self._items)


def eligible(members, stock):
    """Fixed relational join: {(person, object)} for matching club facts.
    members: iterable of (person, club); stock: iterable of (club, object).
    This is NOT a general logic-programming engine or Prolog implementation.
    """
    return {(person, obj) for person, club in members
            for owner, obj in stock if club == owner}


@dataclass(frozen=True)
class Record:
    key: int
    quantity: int
    label: str


def validate(record):
    if not isinstance(record, Record):
        raise TypeError("Record required")
    if type(record.key) is not int or not 1 <= record.key <= 2147483647:
        raise ValueError("key must be a positive signed-32-bit integer")
    if type(record.quantity) is not int or not 0 <= record.quantity <= 2147483647:
        raise ValueError("quantity outside nonnegative signed-32-bit range")
    if (not isinstance(record.label, str) or not 1 <= len(record.label) <= 8
            or not all(32 <= ord(c) <= 126 for c in record.label)):
        raise ValueError("label must be 1..8 printable ASCII characters")
    return record


def write_records(path, records, *, append=False, sequential=False):
    """CSV line records. Sequential means strictly ascending unique keys.
    Appending to a sequential file requires rebuilding/merging instead.
    Validation occurs before opening w so invalid input does not truncate it.
    """
    rows = [validate(r) for r in records]
    if append and sequential:
        raise ValueError("sequential update requires merge/rewrite")
    if sequential and any(a.key >= b.key for a, b in zip(rows, rows[1:])):
        raise ValueError("sequential keys must strictly increase")
    with open(path, "a" if append else "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerows((r.key, r.quantity, r.label) for r in rows)


def read_records(path, *, sequential=False):
    result = []
    with open(path, "r", encoding="utf-8", newline="") as f:
        for line, row in enumerate(csv.reader(f, strict=True), 1):
            try:
                if len(row) != 3:
                    raise ValueError("three fields required")
                record = validate(Record(int(row[0]), int(row[1]), row[2]))
                if sequential and result and result[-1].key >= record.key:
                    raise ValueError("keys not strictly increasing")
            except (ValueError, csv.Error) as exc:
                raise ValueError(f"record {line}: {exc}") from exc
            result.append(record)
    return result


def find_serial(records, key):
    for record in records:
        if record.key == key:
            return record
    return None


def find_sequential(records, key):
    """Precondition: validated strictly increasing key order."""
    for record in records:
        if record.key == key:
            return record
        if record.key > key:
            break
    return None


def safe_load(path):
    """UI boundary: no silent success, partial dataset or invented defaults."""
    try:
        return read_records(path), None
    except (OSError, ValueError, csv.Error, UnicodeError) as exc:
        return [], type(exc).__name__


SLOT = struct.Struct("<ii8s")  # 16 bytes: key, quantity, padded ASCII label


def create_random(path, capacity):
    if type(capacity) is not int or not 1 <= capacity <= 1000:
        raise ValueError("capacity must be 1..1000")
    with open(path, "wb") as f:
        f.write(bytes(capacity * SLOT.size))


def slot_offset(key, capacity):
    if type(key) is not int or not 1 <= key <= capacity:
        raise ValueError("key outside direct-address file")
    return (key - 1) * SLOT.size


def _capacity(f):
    f.seek(0, 2)
    size = f.tell()
    if size == 0 or size % SLOT.size or size > 1000 * SLOT.size:
        raise ValueError("invalid fixed-record file size")
    return size // SLOT.size


def put_random(path, record):
    validate(record)
    with open(path, "r+b") as f:
        offset = slot_offset(record.key, _capacity(f))
        f.seek(offset)
        f.write(SLOT.pack(record.key, record.quantity, record.label.encode("ascii")))


def get_random(path, key):
    with open(path, "rb") as f:
        offset = slot_offset(key, _capacity(f))
        f.seek(offset)
        raw = f.read(SLOT.size)
        stored, quantity, label = SLOT.unpack(raw)
        if stored == 0:
            if any(raw):
                raise ValueError("corrupt empty slot")
            return None
        if stored != key:
            raise ValueError("record in wrong slot")
        try:
            text = label.rstrip(b"\0").decode("ascii")
        except UnicodeDecodeError as exc:
            raise ValueError("invalid ASCII label") from exc
        return validate(Record(stored, quantity, text))
