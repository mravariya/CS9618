"""Topic 20: work only in a disposable directory. No third-party packages.
Implement the public contracts in practicals.md. Do not import solutions here.
The test suite targets solutions.py: to test personal work, copy starter.py
into a separate scratch folder as solutions.py alongside test_solutions.py.
"""
from dataclasses import dataclass


def operand(mode, arg, memory, *, ix=0, pc=0):
    raise NotImplementedError("Lab 1: toy addressing modes")


def total_nonnegative(values):
    raise NotImplementedError("Lab 1: procedural state")


class Item:
    def __init__(self, code, days):
        raise NotImplementedError("Lab 2: instance attributes and validation")

    def get_code(self):
        raise NotImplementedError

    def get_days(self):
        raise NotImplementedError

    def set_days(self, days):
        raise NotImplementedError

    def fee(self):
        raise NotImplementedError


class Kit(Item):
    def fee(self):
        raise NotImplementedError("Lab 2: override; preserve base behaviour")


class Basket:
    def __init__(self, items=()):
        raise NotImplementedError("Lab 2: aggregation")

    def total_fee(self):
        raise NotImplementedError


def eligible(members, stock):
    raise NotImplementedError("Lab 3: relational join model, not Prolog")


@dataclass(frozen=True)
class Record:
    key: int
    quantity: int
    label: str


def validate(record):
    raise NotImplementedError("Lab 4: Record contract")


def write_records(path, records, *, append=False, sequential=False):
    raise NotImplementedError("Lab 4: CSV serial/sequential processing")


def read_records(path, *, sequential=False):
    raise NotImplementedError


def find_serial(records, key):
    raise NotImplementedError


def find_sequential(records, key):
    raise NotImplementedError


def safe_load(path):
    raise NotImplementedError("Lab 5: handle expected failures at UI boundary")


# Lab 5: import struct; define SLOT = struct.Struct('<ii8s').
def create_random(path, capacity):
    raise NotImplementedError


def slot_offset(key, capacity):
    raise NotImplementedError


def put_random(path, record):
    raise NotImplementedError


def get_random(path, key):
    raise NotImplementedError
