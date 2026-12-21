"""Topic 15: finite teaching models; no hardware/VMs/parallel threads used.
Python 3.10+, standard library only. All tasks and code are original.
"""
from itertools import product


def integer(value, minimum=0):
    """Reject bool, floats and strings; accept genuine integers >= minimum."""
    if type(value) is not int or value < minimum:
        raise ValueError("integer outside contract")
    return value


def bit(value):
    integer(value)
    if value > 1:
        raise ValueError("expected bit")
    return value


def pipeline_cycles(instructions, stages):
    """Ideal equal-duration pipeline; zero instructions take zero cycles."""
    integer(instructions)
    integer(stages, 1)
    return 0 if instructions == 0 else instructions + stages - 1


def pipeline_grid(instructions, stages):
    """Rows: instructions, columns: cycles. Stage numbers start at 1; idle=0.
    Bound the display to 100 instructions and 20 stages for this lab.
    """
    cycles = pipeline_cycles(instructions, stages)
    if instructions > 100 or stages > 20:
        raise ValueError("display too large")
    return [[c - i + 1 if i <= c < i + stages else 0
             for c in range(cycles)] for i in range(instructions)]


def flynn(instruction_streams, data_streams):
    """Counts reduced to single or multiple; not a chip-count classifier."""
    integer(instruction_streams, 1)
    integer(data_streams, 1)
    return { (True, True): "SISD", (True, False): "SIMD",
             (False, True): "MISD", (False, False): "MIMD" }[
        instruction_streams == 1, data_streams == 1]


def chunk_sums(values, workers):
    """Round-robin partition and serial partial sums. Not parallel execution.
    workers may exceed the item count; empty chunks contribute zero.
    """
    integer(workers, 1)
    if workers > 100:
        raise ValueError("lab worker limit")
    values = list(values)
    if any(type(v) is not int for v in values):
        raise ValueError("integer data required")
    return [sum(values[i::workers]) for i in range(workers)]


def admit_guests(host_mib, reserve_mib, requests_mib):
    """No overcommit; process positive requests in order, reject then continue.
    Return (decisions, remaining_MiB). Does not install or start any VM.
    """
    integer(host_mib, 1)
    integer(reserve_mib)
    if reserve_mib > host_mib:
        raise ValueError("reserve exceeds host")
    requests = list(requests_mib)
    for request in requests:
        integer(request, 1)
    free = host_mib - reserve_mib
    accepted = []
    for request in requests:
        fits = request <= free
        accepted.append(fits)
        if fits:
            free -= request
    return accepted, free


def half_adder(a, b):
    bit(a); bit(b)
    return a ^ b, a & b  # (sum, carry)


def full_adder(a, b, carry_in):
    bit(a); bit(b); bit(carry_in)
    partial, carry1 = half_adder(a, b)
    total, carry2 = half_adder(partial, carry_in)
    return total, carry1 | carry2


def truth_rows(function, inputs):
    """Binary input order, inputs 1..4; callable must return int 0 or 1.
    No eval and no expression strings are accepted or executed.
    """
    integer(inputs, 1)
    if inputs > 4:
        raise ValueError("lab supports 1..4 inputs")
    rows = []
    for args in product((0, 1), repeat=inputs):
        output = bit(function(*args))
        rows.append((args, output))
    return rows


def equivalent(left, right, inputs):
    return truth_rows(left, inputs) == truth_rows(right, inputs)


def kmap3(minterms):
    """Three-input map: rows A=0,1; columns BC=00,01,11,10.
    Duplicate/out-of-range minterms are errors. Does NOT find groups.
    """
    terms = list(minterms)
    for term in terms:
        integer(term)
        if term > 7:
            raise ValueError("minterm outside 0..7")
    if len(set(terms)) != len(terms):
        raise ValueError("duplicate minterm")
    present = set(terms)
    return [[int(4*a + bc in present) for bc in (0, 1, 3, 2)]
            for a in (0, 1)]


def sr_next(q, s, r, active=True):
    """Ideal active-high SR transition. Active 11 rejected, not resolved.
    active is a Boolean event/enable abstraction, not an electrical clock.
    """
    bit(q); bit(s); bit(r)
    if type(active) is not bool:
        raise ValueError("active must be Boolean")
    if not active:
        return q
    if s == r == 1:
        raise ValueError("forbidden active SR inputs")
    return 1 if s else (0 if r else q)


def jk_next(q, j, k, edge=True):
    """Ideal positive-edge state update; no edge means hold."""
    bit(q); bit(j); bit(k)
    if type(edge) is not bool:
        raise ValueError("edge must be Boolean")
    if not edge:
        return q
    return (j & (1-q)) | ((1-k) & q)
