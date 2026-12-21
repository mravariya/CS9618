"""Original 9618 Topic 4 teaching models. Python 3.10+, standard library.
8-bit words, 256 word-addressed locations. Not a Cambridge machine emulator.
Instructions occupy one word regardless of their textual length.
Only equality is modelled in the status register. Other real flags are omitted.
"""
import re

MASK = 255
OPS = set('LDM LDD LDI LDX LDR MOV STO ADD SUB INC DEC JMP CMP CMI JPE JPN IN OUT END AND OR XOR LSL LSR'.split())

def fetch_trace(pc, memory):
    """Register transfers at fetch, not a complete execute cycle."""
    if not 0 <= pc < 256:
        raise ValueError('PC outside address space')
    return [('MAR', pc), ('MDR', memory.get(pc, 0)),
            ('CIR', memory.get(pc, 0)), ('PC', (pc + 1) & MASK)]

def effective(mode, operand, memory, ix=0, next_pc=0):
    """Return a value for immediate; an address otherwise. No wrap on addresses.
    Relative displacement is signed and based on the already incremented PC.
    """
    if mode == 'immediate':
        return operand
    if mode == 'direct':
        result = operand
    elif mode == 'indirect':
        result = memory[operand]
    elif mode == 'indexed':
        result = operand + ix
    elif mode == 'relative':
        result = next_pc + operand
    else:
        raise ValueError('unknown addressing mode')
    if not isinstance(result, int) or not 0 <= result < 256:
        raise ValueError('address outside model memory')
    return result

def number(token):
    if token.startswith('#'):
        return int(token[1:], 10)
    if token.startswith('B') and re.fullmatch(r'B[01]+', token):
        return int(token[1:], 2)
    if token.startswith('&'):
        return int(token[1:], 16)
    return int(token, 10)

def assemble(source):
    """Two passes. Labels case-sensitive; opcodes uppercase. No macros/directives.
    A line is [label:] instruction [operand] or label: integer-data.
    Comments follow ';'. Return memory and symbol table. Reject unknown labels.
    """
    rows, symbols = [], {}
    for raw in source.splitlines():
        line = raw.split(';')[0].strip()
        if not line:
            continue
        if ':' in line:
            label, line = line.split(':', 1)
            label = label.strip()
            if not re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]*', label) or label in symbols:
                raise ValueError('invalid or duplicate label')
            symbols[label] = len(rows)
            line = line.strip()
        if not line:
            raise ValueError('label requires instruction or data')
        rows.append(line)
    if len(rows) > 256:
        raise ValueError('program too large')
    memory = {}
    for address, line in enumerate(rows):
        parts = line.split()
        op = parts[0]
        if op not in OPS:
            if len(parts) != 1:
                raise ValueError('unknown instruction')
            try:
                value = number(op)
            except ValueError as exc:
                raise ValueError('unknown instruction or invalid data') from exc
            if not 0 <= value <= MASK:
                raise ValueError('data must be unsigned byte')
            memory[address] = value
            continue
        no_arg = op in ('IN', 'OUT', 'END')
        if len(parts) != (1 if no_arg else 2):
            raise ValueError('wrong operand count')
        token = None if no_arg else parts[1]
        if token is None:
            operand = None
        elif token in ('ACC', 'IX'):
            operand = token
        elif token in symbols:
            operand = symbols[token]
        else:
            try:
                operand = number(token)
            except ValueError as exc:
                raise ValueError('unresolved symbol') from exc
        immediate = token is not None and token.startswith(('#', 'B', '&'))
        if op in ('LDM', 'LDR', 'LSL', 'LSR') and not immediate:
            raise ValueError('immediate operand required')
        if op == 'MOV' and operand != 'IX':
            raise ValueError('MOV supports IX only')
        if op in ('INC', 'DEC') and operand not in ('ACC', 'IX'):
            raise ValueError('register required')
        if isinstance(operand, int) and not 0 <= operand < 256:
            raise ValueError('operand outside byte model')
        if op not in ('MOV', 'INC', 'DEC') and isinstance(operand, str):
            raise ValueError('numeric operand required')
        if immediate and op in ('LDD', 'LDI', 'LDX', 'STO', 'JMP', 'JPE', 'JPN', 'CMI'):
            raise ValueError('address required')
        memory[address] = (op, operand, immediate)
    return memory, symbols

def run(source, inputs='', limit=1000):
    """Execute with trace snapshots after each instruction. END stops this model;
    real END returns control to an OS. IN/OUT use ASCII, not decimal console I/O.
    Arithmetic wraps mod 256; CMP/CMI update equality only; loads preserve it.
    Missing data cells read as zero. Reading an instruction as data is rejected.
    """
    mem, symbols = assemble(source)
    pc = acc = ix = 0
    equal = False
    stream, output, trace = iter(inputs), [], []
    def data(address):
        value = mem.get(address, 0)
        if not isinstance(value, int):
            raise ValueError('instruction used as data')
        return value
    for _ in range(limit):
        old_pc = pc
        instruction = mem.get(pc)
        if not isinstance(instruction, tuple):
            raise ValueError('PC does not name an instruction')
        op, n, imm = instruction
        pc = (pc + 1) & MASK
        if op == 'LDM': acc = n
        elif op == 'LDD': acc = data(n)
        elif op == 'LDI': acc = data(effective('indirect', n, mem))
        elif op == 'LDX': acc = data(effective('indexed', n, mem, ix))
        elif op == 'LDR': ix = n
        elif op == 'MOV': ix = acc
        elif op == 'STO': mem[n] = acc
        elif op in ('ADD', 'SUB', 'AND', 'OR', 'XOR'):
            v = n if imm else data(n)
            if op == 'ADD': acc = (acc + v) & MASK
            elif op == 'SUB': acc = (acc - v) & MASK
            elif op == 'AND': acc &= v
            elif op == 'OR': acc |= v
            else: acc ^= v
        elif op in ('INC', 'DEC'):
            delta = 1 if op == 'INC' else -1
            if n == 'ACC': acc = (acc + delta) & MASK
            else: ix = (ix + delta) & MASK
        elif op in ('CMP', 'CMI'):
            v = data(effective('indirect', n, mem)) if op == 'CMI' else (n if imm else data(n))
            equal = acc == v
        elif op == 'JMP': pc = n
        elif op == 'JPE' and equal: pc = n
        elif op == 'JPN' and not equal: pc = n
        elif op == 'IN':
            try: acc = ord(next(stream))
            except StopIteration as exc: raise ValueError('input exhausted') from exc
            if acc > 127: raise ValueError('ASCII input only')
        elif op == 'OUT':
            if acc > 127: raise ValueError('not an ASCII output')
            output.append(chr(acc))
        elif op == 'LSL': acc = (acc << n) & MASK
        elif op == 'LSR': acc >>= n
        trace.append((old_pc, op, acc, ix, equal, pc))
        if op == 'END':
            return {'ACC': acc, 'IX': ix, 'equal': equal, 'PC': pc,
                    'memory': mem, 'symbols': symbols, 'output': ''.join(output), 'trace': trace}
    raise RuntimeError('step limit reached')

def shift(value, count, kind, direction):
    """8-bit logical/arithmetic/cyclic shifts. Arithmetic left has same bits as
    logical left: signed overflow still possible. Arithmetic right copies sign.
    Rotations reduce count mod 8; shifts >= 8 discard all original data bits.
    """
    if not 0 <= value <= MASK or count < 0:
        raise ValueError('byte and nonnegative count required')
    if kind not in ('logical', 'arithmetic', 'cyclic') or direction not in ('left', 'right'):
        raise ValueError('invalid shift')
    if kind == 'cyclic':
        count %= 8
        if direction == 'left': return ((value << count) | (value >> (8-count))) & MASK
        return ((value >> count) | (value << (8-count))) & MASK
    if direction == 'left': return (value << count) & MASK
    if kind == 'arithmetic':
        signed = value - 256 if value & 128 else value
        return (signed >> count) & MASK
    return value >> count

def bit(value, position, action):
    """Bit zero is rightmost; test returns bool, edits return an unsigned byte."""
    if not 0 <= value <= MASK or not 0 <= position < 8:
        raise ValueError('invalid byte or bit index')
    mask = 1 << position
    if action == 'test': return bool(value & mask)
    if action == 'set': return value | mask
    if action == 'clear': return value & (MASK ^ mask)
    if action == 'toggle': return value ^ mask
    raise ValueError('unknown bit action')
  
