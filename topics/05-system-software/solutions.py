"""Topic 5 reference models, Python 3.10+, standard library only.
No real OS settings, files, devices or processes are modified.
"""
import zlib


def natural(value, name):
    if type(value) is not int or value < 0:
        raise ValueError(name + " must be a non-negative integer")


def allocate(total, reserved, requests):
    """Return (accepted flags, free units); rejected requests consume nothing.
    No layout, paging or fragmentation is modelled. Zero requests are allowed.
    """
    natural(total, "total")
    natural(reserved, "reserved")
    if reserved > total:
        raise ValueError("reserved exceeds total")
    requests = list(requests)
    for request in requests:
        natural(request, "request")
    free = total - reserved
    accepted = []
    for request in requests:
        ok = request <= free
        accepted.append(ok)
        if ok:
            free -= request
    return accepted, free


def round_robin(jobs):
    """One tick per unfinished job per turn; all arrive together, no I/O.
    jobs: iterable of unique (nonempty name, positive integer duration).
    Return names in tick order. Input is not mutated.
    """
    work = list(jobs)
    names = []
    remaining = []
    for name, duration in work:
        if not isinstance(name, str) or not name or name in names:
            raise ValueError("job names must be unique nonempty strings")
        natural(duration, "duration")
        if duration == 0:
            raise ValueError("duration must be positive")
        names.append(name)
        remaining.append(duration)
    trace = []
    while any(remaining):
        for i, name in enumerate(names):
            if remaining[i]:
                trace.append(name)
                remaining[i] -= 1
    return trace


def archive(data):
    """Lossless in-memory compression using a real standard library."""
    if not isinstance(data, bytes):
        raise TypeError("data must be bytes")
    return zlib.compress(data)


def unpack(blob):
    """Invalid streams raise zlib.error; not a malware or integrity checker."""
    if not isinstance(blob, bytes):
        raise TypeError("blob must be bytes")
    return zlib.decompress(blob)


def snapshot(files):
    """Copy a str-to-bytes mapping. Bytes are immutable; no file I/O occurs.
    This does NOT supply an off-device backup or preservation guarantee.
    """
    if any(not isinstance(k, str) or not isinstance(v, bytes)
           for k, v in files.items()):
        raise TypeError("expected string names and bytes contents")
    return dict(files)


def restore_file(backup, name):
    """Missing names raise KeyError instead of inventing a file."""
    return backup[name]


def library_call(library, name, *args):
    """A dictionary dispatch analogy, not native DLL loading."""
    return library[name](*args)


def costs(build, native, interpreted, runs):
    """Return (build + native*runs, interpreted*runs) in model time units.
    No build is done when runs is zero. Not a benchmark of real languages.
    """
    natural(runs, "runs")
    for x in (build, native, interpreted):
        if type(x) not in (int, float) or not 0 <= x < float('inf'):
            raise ValueError("costs must be finite non-negative numbers")
    if runs == 0:
        return 0, 0
    return build + native * runs, interpreted * runs


def parse_statement(line):
    """Toy grammar: SET integer | ADD integer | PRINT. No empty statements."""
    bits = line.split()
    if bits == ["PRINT"]:
        return "PRINT", 0
    if len(bits) == 2 and bits[0] in ("SET", "ADD"):
        try:
            value = int(bits[1])
        except ValueError:
            raise ValueError("operand must be an integer") from None
        return bits[0], value
    raise ValueError("expected SET integer, ADD integer or PRINT")


def run_toy(lines, mode="interpret"):
    """Return (output list, diagnostic or None).
    'build' validates every statement before executing pre-parsed tuples.
    'interpret' validates then executes each statement on reaching it.
    Both use Python to execute: this is NOT a native compiler or real JVM.
    """
    if mode not in ("interpret", "build"):
        raise ValueError("unknown mode")
    lines = list(lines)
    parsed = []
    if mode == "build":
        for i, line in enumerate(lines, 1):
            try:
                parsed.append(parse_statement(line))
            except ValueError as error:
                return [], f"line {i}: {error}"
    value = 0
    output = []
    for i, line in enumerate(lines):
        try:
            op, operand = parsed[i] if mode == "build" else parse_statement(line)
        except ValueError as error:
            return output, f"line {i + 1}: {error}"
        if op == "SET":
            value = operand
        elif op == "ADD":
            value += operand
        else:
            output.append(value)
    return output, None
