"""Topic 16: deterministic, bounded teaching models; Python 3.10+.
No real process, disk, memory mapping, source execution or OS settings changed.
"""
from collections import deque
import re


def schedule(jobs, policy='FCFS', quantum=2):
    """jobs=(unique name, nonnegative arrival, positive burst).
    Integer time, one CPU, one burst, zero overhead, no I/O or priorities.
    Ties: arrival then input order. SRT keeps earliest-arrived on equal remainder.
    RR: arrivals at an endpoint join before the unfinished current job.
    Returns (name,start,end) slices, with explicit IDLE intervals.
    """
    if policy not in ('FCFS', 'SJF', 'SRT', 'RR'):
        raise ValueError('unknown policy')
    if type(quantum) is not int or quantum <= 0:
        raise ValueError('positive integer quantum required')
    jobs = list(jobs)
    names = set()
    for name, arrival, burst in jobs:
        if not isinstance(name, str) or not name or name == 'IDLE' or name in names:
            raise ValueError('unique nonempty names, excluding IDLE')
        if type(arrival) is not int or arrival < 0 or type(burst) is not int or burst <= 0:
            raise ValueError('integer arrival >= 0 and burst > 0 required')
        names.add(name)
    pending = sorted(range(len(jobs)), key=lambda i: (jobs[i][1], i))
    remaining = [j[2] for j in jobs]
    trace, ready = [], deque()
    time, cursor = 0, 0
    while cursor < len(pending) or ready:
        if not ready and cursor < len(pending) and time < jobs[pending[cursor]][1]:
            later = jobs[pending[cursor]][1]
            trace.append(('IDLE', time, later))
            time = later
        while cursor < len(pending) and jobs[pending[cursor]][1] <= time:
            ready.append(pending[cursor])
            cursor += 1
        if policy in ('SJF', 'SRT'):
            chosen = min(ready, key=lambda i: (remaining[i], jobs[i][1], i))
            ready.remove(chosen)
        else:
            chosen = ready.popleft()
        duration = min(quantum, remaining[chosen]) if policy == 'RR' else (1 if policy == 'SRT' else remaining[chosen])
        name = jobs[chosen][0]
        if policy == 'SRT' and trace and trace[-1][0] == name and trace[-1][2] == time:
            trace[-1] = (name, trace[-1][1], time + duration)
        else:
            trace.append((name, time, time + duration))
        time += duration
        remaining[chosen] -= duration
        while cursor < len(pending) and jobs[pending[cursor]][1] <= time:
            ready.append(pending[cursor])
            cursor += 1
        if remaining[chosen]:
            ready.append(chosen)
    return trace


def metrics(jobs, trace):
    """For a valid trace from schedule; one CPU burst and no I/O."""
    completion = {name: end for name, start, end in trace if name != 'IDLE'}
    return {name: {'completion': completion[name],
                   'turnaround': completion[name] - arrival,
                   'waiting': completion[name] - arrival - burst}
            for name, arrival, burst in jobs}


def page_address(address, page_size, table):
    """table maps page number to frame number or None (non-resident).
    Unknown page is invalid; None raises LookupError to model a page fault.
    """
    if type(address) is not int or address < 0 or type(page_size) is not int or page_size <= 0:
        raise ValueError('nonnegative address and positive page size required')
    page, offset = divmod(address, page_size)
    if page not in table:
        raise ValueError('invalid virtual page')
    frame = table[page]
    if frame is None:
        raise LookupError('page fault')
    if type(frame) is not int or frame < 0:
        raise ValueError('invalid frame')
    return frame * page_size + offset


def segment_address(segment, offset, table):
    """table maps segment identifier to (base,length), no compaction model."""
    if segment not in table or type(offset) is not int or offset < 0:
        raise ValueError('invalid segment or offset')
    base, length = table[segment]
    if type(base) is not int or base < 0 or type(length) is not int or length <= 0 or offset >= length:
        raise ValueError('segment bounds violation')
    return base + offset


def replace_pages(references, frames, policy='FIFO'):
    """Returns fault count and (page,hit,resident tuple) after each access.
    Tuple order: oldest load first for FIFO, least recent first for LRU.
    Page identifiers must be nonnegative integers. No dirty-bit or I/O model.
    """
    if type(frames) is not int or frames <= 0 or policy not in ('FIFO', 'LRU'):
        raise ValueError('positive frame count and FIFO/LRU required')
    resident, log, faults = [], [], 0
    for page in references:
        if type(page) is not int or page < 0:
            raise ValueError('nonnegative integer pages required')
        hit = page in resident
        if hit:
            if policy == 'LRU':
                resident.remove(page)
                resident.append(page)
        else:
            faults += 1
            if len(resident) == frames:
                resident.pop(0)
            resident.append(page)
        log.append((page, hit, tuple(resident)))
    return faults, log


_TOKEN = re.compile(r'\s+|:=|[A-Za-z][A-Za-z0-9]*|[0-9]+|[+*()\-]')

def tokens(source):
    """Toy lexemes only; not Python tokenisation and not syntax checking."""
    result, position = [], 0
    while position < len(source):
        match = _TOKEN.match(source, position)
        if not match:
            raise ValueError('invalid character at position ' + str(position))
        text = match.group()
        position = match.end()
        if not text.isspace():
            result.append(text)
    return result


def valid_name(text):
    """Recognise exactly the slide grammar [AB][AB01]*, not Python names."""
    return re.fullmatch(r'[AB][AB01]*', text) is not None


def rpn(expression):
    """Whitespace-separated signed integers and + - * /; / uses Python division.
    Never uses eval/exec. Operators are binary; malformed stacks raise ValueError.
    Floating-point rounding/overflow is outside exact-integer claims.
    """
    stack = []
    for token in expression.split():
        if re.fullmatch(r'[+-]?[0-9]+', token):
            stack.append(int(token))
        elif token in ('+', '-', '*', '/'):
            if len(stack) < 2:
                raise ValueError('stack underflow')
            right, left = stack.pop(), stack.pop()
            if token == '+':
                stack.append(left + right)
            elif token == '-':
                stack.append(left - right)
            elif token == '*':
                stack.append(left * right)
            else:
                stack.append(left / right)
        else:
            raise ValueError('unknown token: ' + token)
    if len(stack) != 1:
        raise ValueError('exactly one result required')
    return stack[0]
  
