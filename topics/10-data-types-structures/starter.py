"""Topic 10 learner contracts. See practicals.md; implement without importing solutions.
Use Python 3.10+. No third-party packages. Work only in a temporary directory.
"""
from dataclasses import dataclass
from datetime import date

@dataclass(frozen=True)
class Loan:
    code: str
    units: int
    rate: float
    returned: bool
    due: date
    bay: str

def make_loan(code, units, rate, returned, due, bay):
    """Lab1: validated Loan; errors described in practicals.md."""
    raise NotImplementedError

def return_loan(loan):
    """Lab1: return an updated copy, leaving the input unchanged."""
    raise NotImplementedError

def cell(grid, row, column):
    """Lab2: one-based rectangular access, IndexError/ValueError on bad input."""
    raise NotImplementedError

def row_totals(grid):
    """Lab2: totals of rectangular rows; [] gives []; reject empty/ragged rows."""
    raise NotImplementedError

def linear_search(values, target):
    """Lab3: first one-based position or 0 if missing."""
    raise NotImplementedError

def bubble_sort(values):
    """Lab3: return (sorted copy, snapshots after each pass); never mutate input."""
    raise NotImplementedError

def write_lines(path, lines, append=False):
    """Lab4: validate all strings before opening; UTF-8, one line each."""
    raise NotImplementedError

def read_lines(path):
    """Lab4: preserve blank lines/spaces, remove only line terminators."""
    raise NotImplementedError

class ArrayStack:
    def __init__(self, capacity):
        raise NotImplementedError
    def push(self, value):
        raise NotImplementedError
    def pop(self):
        raise NotImplementedError
    def edit_top(self, value):
        raise NotImplementedError

class ArrayQueue:
    def __init__(self, capacity):
        raise NotImplementedError
    def enqueue(self, value):
        raise NotImplementedError
    def dequeue(self):
        raise NotImplementedError
    def edit_front(self, value):
        raise NotImplementedError

class ArrayLinkedList:
    def __init__(self, capacity):
        raise NotImplementedError
    def add_front(self, value):
        raise NotImplementedError
    def edit(self, position, value):
        raise NotImplementedError
    def delete(self, position):
        raise NotImplementedError
    def values(self):
        raise NotImplementedError
      
