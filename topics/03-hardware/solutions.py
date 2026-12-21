"""Topic 3 reference models; standard library only. Not physical/safety models."""
from itertools import product
from math import isfinite


def nonnegative(n):
    if type(n) is not int or n < 0:
        raise ValueError("expected a non-negative integer")
    return n


def bit(v):
    if type(v) is not int or v not in (0, 1):
        raise ValueError("expected integer bit 0 or 1")
    return v


def buffer_trace(arrivals, capacity, service):
    """Receive first, reject excess, then consume; (accepted,rejected,remaining)."""
    nonnegative(capacity)
    nonnegative(service)
    occupancy = 0
    result = []
    for count in arrivals:
        nonnegative(count)
        accepted = min(count, capacity - occupancy)
        rejected = count - accepted
        occupancy = max(0, occupancy + accepted - service)
        result.append((accepted, rejected, occupancy))
    return result


def hit_test(x, y, rectangle):
    """Half-open rectangle (left,top,right,bottom); finite numeric coordinates."""
    values = (x, y, *rectangle)
    if len(rectangle) != 4 or any(type(v) not in (int, float) or not isfinite(v) for v in values):
        raise ValueError("four finite bounds and finite coordinates required")
    left, top, right, bottom = rectangle
    if left >= right or top >= bottom:
        raise ValueError("empty or reversed rectangle")
    return left <= x < right and top <= y < bottom


def thermostat(readings, low=18, high=22, initial=0):
    """Heating on <=low, off >=high; retain state between; no real hardware."""
    bit(initial)
    if any(type(v) not in (int, float) or not isfinite(v) for v in (low, high)) or low >= high:
        raise ValueError("finite low < high required")
    state = initial
    out = []
    for value in readings:
        if type(value) not in (int, float) or not isfinite(value):
            raise ValueError("finite reading required")
        if value <= low:
            state = 1
        elif value >= high:
            state = 0
        out.append(state)
    return out


def gate(name, a, b=None):
    """Exactly one bit for NOT, two for AND/OR/NAND/NOR/XOR."""
    bit(a)
    if name == "NOT":
        if b is not None:
            raise ValueError("NOT takes one input")
        return 1 - a
    if name not in ("AND", "OR", "NAND", "NOR", "XOR"):
        raise ValueError("unknown gate")
    bit(b)
    return {"AND": a & b, "OR": a | b, "NAND": 1 - (a & b),
            "NOR": 1 - (a | b), "XOR": a ^ b}[name]


def evaluate(expr, inputs):
    """Safe tuple-tree evaluator, never Python eval: ('AND','A',('NOT','B'))."""
    if type(expr) is int:
        return bit(expr)
    if isinstance(expr, str):
        if expr not in inputs:
            raise ValueError("unknown input")
        return bit(inputs[expr])
    if not isinstance(expr, tuple) or not expr:
        raise ValueError("malformed expression")
    name = expr[0]
    if name == "NOT" and len(expr) == 2:
        return gate(name, evaluate(expr[1], inputs))
    if name in ("AND", "OR", "NAND", "NOR", "XOR") and len(expr) == 3:
        return gate(name, evaluate(expr[1], inputs), evaluate(expr[2], inputs))
    raise ValueError("unknown operation or wrong arity")


def truth_table(expr, names):
    if not names or len(set(names)) != len(names) or any(not isinstance(n, str) or not n for n in names):
        raise ValueError("distinct non-empty input names required")
    return [(*row, evaluate(expr, dict(zip(names, row)))) for row in product((0, 1), repeat=len(names))]


def from_rows(names, ones):
    """Build a two-input-gate sum-of-products tree from the rows whose output is 1."""
    if not names or len(set(names)) != len(names) or any(not isinstance(n, str) or not n for n in names):
        raise ValueError("distinct non-empty input names required")
    rows = list(ones)
    terms = []
    for row in rows:
        if len(row) != len(names):
            raise ValueError("row width differs from names")
        literals = [name if bit(v) else ("NOT", name) for name, v in zip(names, row)]
        term = literals[0]
        for literal in literals[1:]:
            term = ("AND", term, literal)
        terms.append(term)
    if not terms:
        return 0
    result = terms[0]
    for term in terms[1:]:
        result = ("OR", result, term)
    return result
    
