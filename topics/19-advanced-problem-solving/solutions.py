"""Original Topic 19 reference models. Python 3.10+, standard library only.
Search indices are zero-based; -1 means absent. Binary searches require sorted
ascending inputs. Sorts copy their input: distinguish auxiliary algorithm space
from the O(n) returned copy. Counts measure key comparisons, not elapsed time.
"""

def linear_search(items, target):
    for i, value in enumerate(items):
        if value == target:
            return i
    return -1


def binary_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def bubble_sort(items):
    """Return (sorted copy, number of adjacent key comparisons)."""
    a = list(items)
    comparisons = 0
    for end in range(len(a) - 1, 0, -1):
        swapped = False
        for i in range(end):
            comparisons += 1
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
        if not swapped:
            break
    return a, comparisons


def insertion_sort(items):
    """Count only executed a[j] > key comparisons, not j >= 0."""
    a = list(items)
    comparisons = 0
    for i in range(1, len(a)):
        key, j = a[i], i - 1
        while j >= 0:
            comparisons += 1
            if a[j] <= key:
                break
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a, comparisons


def _capacity(value):
    if type(value) is not int or value <= 0:
        raise ValueError('capacity must be a positive integer')
    return value


class Stack:
    """Fixed array; top is the next free index, not the last occupied one."""
    def __init__(self, capacity):
        self.data = [None] * _capacity(capacity)
        self.top = 0

    def push(self, value):
        if self.top == len(self.data):
            raise OverflowError('stack full')
        self.data[self.top] = value
        self.top += 1

    def pop(self):
        if self.top == 0:
            raise IndexError('stack empty')
        self.top -= 1
        value = self.data[self.top]
        self.data[self.top] = None
        return value


class Queue:
    """Fixed circular array, front index and occupied count; rear is derived."""
    def __init__(self, capacity):
        self.data = [None] * _capacity(capacity)
        self.front = 0
        self.count = 0

    def enqueue(self, value):
        if self.count == len(self.data):
            raise OverflowError('queue full')
        rear = (self.front + self.count) % len(self.data)
        self.data[rear] = value
        self.count += 1

    def dequeue(self):
        if self.count == 0:
            raise IndexError('queue empty')
        value = self.data[self.front]
        self.data[self.front] = None
        self.front = (self.front + 1) % len(self.data)
        self.count -= 1
        return value


class LinkedList:
    """Array-simulated singly linked list, -1 null, free list reuses slots.
    Insert at head; duplicates allowed; delete removes first logical match.
    """
    def __init__(self, capacity):
        n = _capacity(capacity)
        self.values = [None] * n
        self.links = list(range(1, n)) + [-1]
        self.head = -1
        self.free = 0

    def insert(self, value):
        if self.free == -1:
            raise OverflowError('list full')
        node = self.free
        self.free = self.links[node]
        self.values[node] = value
        self.links[node] = self.head
        self.head = node

    def find(self, target):
        node = self.head
        while node != -1:
            if self.values[node] == target:
                return node
            node = self.links[node]
        return -1

    def delete(self, target):
        previous, node = -1, self.head
        while node != -1 and self.values[node] != target:
            previous, node = node, self.links[node]
        if node == -1:
            return False
        if previous == -1:
            self.head = self.links[node]
        else:
            self.links[previous] = self.links[node]
        self.values[node] = None
        self.links[node] = self.free
        self.free = node
        return True

    def to_list(self):
        result, node = [], self.head
        while node != -1:
            result.append(self.values[node])
            node = self.links[node]
        return result


class PairMap:
    """Dictionary ADT built from a list of unique-key pairs, NOT hashing.
    Keys need equality; update/get are O(n); output ordering is not the contract.
    """
    def __init__(self):
        self.pairs = []

    def put(self, key, value):
        for i, (k, _) in enumerate(self.pairs):
            if k == key:
                self.pairs[i] = (key, value)
                return
        self.pairs.append((key, value))

    def get(self, key):
        for k, value in self.pairs:
            if k == key:
                return value
        raise KeyError(key)


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinaryTree:
    """Unbalanced binary SEARCH tree with unique comparable keys.
    Equal keys are rejected, returning False. No deletion is required here.
    """
    def __init__(self):
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
            return True
        node = self.root
        while True:
            if key == node.key:
                return False
            side = 'left' if key < node.key else 'right'
            child = getattr(node, side)
            if child is None:
                setattr(node, side, Node(key))
                return True
            node = child

    def contains(self, key):
        node = self.root
        while node is not None:
            if key == node.key:
                return True
            node = node.left if key < node.key else node.right
        return False

    def inorder(self):
        result = []
        def visit(node):
            if node is not None:
                visit(node.left)
                result.append(node.key)
                visit(node.right)
        visit(self.root)
        return result


def factorial(n):
    if type(n) is not int or n < 0:
        raise ValueError('n must be a non-negative integer')
    if n == 0:
        return 1
    return n * factorial(n - 1)


def recursive_sum(items, index=0):
    if not 0 <= index <= len(items):
        raise ValueError('index out of bounds')
    if index == len(items):
        return 0
    return items[index] + recursive_sum(items, index + 1)


def recursive_binary(items, target, low=0, high=None):
    """Sorted ascending input; bounds are inclusive; use default bounds normally."""
    if high is None:
        high = len(items) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return recursive_binary(items, target, mid + 1, high)
    return recursive_binary(items, target, low, mid - 1)
