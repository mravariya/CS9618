"""Topic 19 student starter. Replace each NotImplementedError with original code.
Use solutions.py only AFTER predicting/tracing and attempting the five labs.
The reference tests import solutions; to test a separate attempt, copy this file
as attempt.py, match the documented class interfaces and adapt a PRIVATE copy
of the test import. Never overwrite the published reference to hide failures.
"""

def linear_search(items, target):
    """Lab 1: first matching zero-based index, else -1; unsorted input allowed."""
    raise NotImplementedError


def binary_search(items, target):
    """Lab 1: ascending input; inclusive bounds; any matching index, else -1."""
    raise NotImplementedError


def bubble_sort(items):
    """Lab 2: (sorted copy, key comparisons), shrinking end, early stop."""
    raise NotImplementedError


def insertion_sort(items):
    """Lab 2: (sorted copy, key comparisons); count executed key comparisons only."""
    raise NotImplementedError


class Stack:
    """Lab 3: __init__(capacity), push(value), pop(); next-free top."""
    def __init__(self, capacity):
        raise NotImplementedError


class Queue:
    """Lab 3: __init__(capacity), enqueue(value), dequeue(); circular array."""
    def __init__(self, capacity):
        raise NotImplementedError


class LinkedList:
    """Lab 4: __init__(capacity), insert(value), find(value), delete(value), to_list().
    Public state: values, links, head, free; -1 null. Return delete success bool.
    """
    def __init__(self, capacity):
        raise NotImplementedError


class PairMap:
    """Lab 4: __init__(), put(key,value), get(key); missing get raises KeyError."""
    def __init__(self):
        raise NotImplementedError


class BinaryTree:
    """Lab 4/5: __init__(), insert(key)->bool, contains(key)->bool, inorder()->list.
    Node has key,left,right; root uses None for empty. Reject duplicate keys.
    """
    def __init__(self):
        raise NotImplementedError


def factorial(n):
    """Lab 5: recursion, 0!=1, reject negative/non-integer n with ValueError."""
    raise NotImplementedError


def recursive_sum(items, index=0):
    """Lab 5: use an index, not slices; empty suffix sum is zero."""
    raise NotImplementedError


def recursive_binary(items, target, low=0, high=None):
    """Lab 5: ascending input, inclusive bounds; -1 when interval is empty."""
    raise NotImplementedError
