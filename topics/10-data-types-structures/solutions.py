"""Original Topic 10 reference models. Python 3.10+, standard library only.
Fixed-capacity lists model arrays; Python itself does not enforce array typing.
No user files are touched: file lab callers supply a temporary directory.
"""
from dataclasses import dataclass, replace
from datetime import date
from pathlib import Path


@dataclass(frozen=True)
class Loan:
    code: str
    units: int
    rate: float
    returned: bool
    due: date
    bay: str


def make_loan(code, units, rate, returned, due, bay):
    if not isinstance(code, str) or not code:
        raise ValueError("non-empty code required")
    if type(units) is not int or units < 0:
        raise ValueError("units must be a non-negative integer")
    if type(rate) not in (int, float) or not 0 <= rate < float('inf'):
        raise ValueError("rate must be finite and non-negative")
    if type(returned) is not bool or type(due) is not date:
        raise ValueError("Boolean and date required")
    if not isinstance(bay, str) or len(bay) != 1:
        raise ValueError("bay must be one character")
    return Loan(code, units, float(rate), returned, due, bay)


def return_loan(loan):
    return replace(loan, returned=True)


def cell(grid, row, column):
    """One-based rectangular grid access; reject Python's negative indexing."""
    if not grid or not grid[0] or any(len(r) != len(grid[0]) for r in grid):
        raise ValueError("non-empty rectangular grid required")
    if type(row) is not int or type(column) is not int:
        raise IndexError("integer indices required")
    if not 1 <= row <= len(grid) or not 1 <= column <= len(grid[0]):
        raise IndexError("index outside declared bounds")
    return grid[row - 1][column - 1]


def row_totals(grid):
    if not grid:
        return []
    if not grid[0] or any(len(r) != len(grid[0]) for r in grid):
        raise ValueError("rectangular non-empty rows required")
    totals = []
    for row in grid:
        total = 0
        for value in row:
            total += value
        totals.append(total)
    return totals


def linear_search(values, target):
    """First one-based position, or 0 when absent; no sorting assumed."""
    for position, value in enumerate(values, start=1):
        if value == target:
            return position
    return 0


def bubble_sort(values):
    """Ascending copy. Each snapshot is the list after one full pass."""
    result = list(values)
    passes = []
    last = len(result) - 1
    while last > 0:
        swapped = False
        for i in range(last):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        passes.append(result.copy())
        if not swapped:
            break
        last -= 1
    return result, passes


def write_lines(path, lines, append=False):
    """One supplied string per line; reject embedded CR/LF before opening."""
    lines = list(lines)
    if any(not isinstance(x, str) or '\n' in x or '\r' in x for x in lines):
        raise ValueError("one string without newline per line required")
    with Path(path).open('a' if append else 'w', encoding='utf-8', newline='\n') as stream:
        for line in lines:
            stream.write(line + '\n')


def read_lines(path):
    """Preserve blank lines/spaces; strip only a line terminator."""
    with Path(path).open('r', encoding='utf-8') as stream:
        return [line.removesuffix('\n') for line in stream]


class ArrayStack:
    """Top = count-1. Empty top=-1. Capacity is fixed by contract."""
    def __init__(self, capacity):
        if type(capacity) is not int or capacity < 1:
            raise ValueError("positive capacity required")
        self.data = [None] * capacity
        self.count = 0

    def push(self, value):
        if self.count == len(self.data):
            raise OverflowError("stack full")
        self.data[self.count] = value
        self.count += 1

    def pop(self):
        if self.count == 0:
            raise IndexError("stack empty")
        self.count -= 1
        value = self.data[self.count]
        self.data[self.count] = None
        return value

    def edit_top(self, value):
        if self.count == 0:
            raise IndexError("stack empty")
        self.data[self.count - 1] = value


class ArrayQueue:
    """Circular array; front points at next removal, rear at next insertion.
    count disambiguates full and empty when front==rear.
    """
    def __init__(self, capacity):
        if type(capacity) is not int or capacity < 1:
            raise ValueError("positive capacity required")
        self.data = [None] * capacity
        self.front = self.rear = self.count = 0

    def enqueue(self, value):
        if self.count == len(self.data):
            raise OverflowError("queue full")
        self.data[self.rear] = value
        self.rear = (self.rear + 1) % len(self.data)
        self.count += 1

    def dequeue(self):
        if self.count == 0:
            raise IndexError("queue empty")
        value = self.data[self.front]
        self.data[self.front] = None
        self.front = (self.front + 1) % len(self.data)
        self.count -= 1
        return value

    def edit_front(self, value):
        if self.count == 0:
            raise IndexError("queue empty")
        self.data[self.front] = value


class ArrayLinkedList:
    """Indices are links, -1 is null; unused cells form a free chain.
    Operations use one-based logical positions, not physical slots.
    """
    def __init__(self, capacity):
        if type(capacity) is not int or capacity < 1:
            raise ValueError("positive capacity required")
        self.data = [None] * capacity
        self.links = list(range(1, capacity)) + [-1]
        self.head = -1
        self.free = 0
        self.count = 0

    def _node(self, position):
        if type(position) is not int or not 1 <= position <= self.count:
            raise IndexError("logical position outside list")
        node = self.head
        for _ in range(position - 1):
            node = self.links[node]
        return node

    def add_front(self, value):
        if self.free == -1:
            raise OverflowError("no free node")
        node = self.free
        self.free = self.links[node]
        self.data[node] = value
        self.links[node] = self.head
        self.head = node
        self.count += 1

    def edit(self, position, value):
        self.data[self._node(position)] = value

    def delete(self, position):
        node = self._node(position)
        if position == 1:
            self.head = self.links[node]
        else:
            previous = self._node(position - 1)
            self.links[previous] = self.links[node]
        value = self.data[node]
        self.data[node] = None
        self.links[node] = self.free
        self.free = node
        self.count -= 1
        return value

    def values(self):
        result, node = [], self.head
        while node != -1:
            result.append(self.data[node])
            node = self.links[node]
        return result
        
