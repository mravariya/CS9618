"""Topic 5 student contracts. Implement, then test with your own cases first.
Use standard library only; no disk formatting, device commands or real malware.
Copy test_solutions.py to a private workspace and change its import to starter
only when ready. Teacher answers are public: avoid them during first attempts.
"""


def allocate(total, reserved, requests):
    """Non-negative integer units; reserved <= total. Return (flags, free)."""
    raise NotImplementedError


def round_robin(jobs):
    """Unique named positive-duration jobs. Return one-tick turn trace."""
    raise NotImplementedError


def archive(data):
    """bytes -> compressed bytes, using zlib."""
    raise NotImplementedError


def unpack(blob):
    """compressed bytes -> original bytes; invalid stream must raise."""
    raise NotImplementedError


def snapshot(files):
    """str -> bytes mapping -> independent dictionary copy."""
    raise NotImplementedError


def restore_file(backup, name):
    """Return saved bytes; absent name raises KeyError."""
    raise NotImplementedError


def library_call(library, name, *args):
    """Call named function in a dictionary (analogy, not real DLL loading)."""
    raise NotImplementedError


def costs(build, native, interpreted, runs):
    """Return build+native*runs, interpreted*runs; zero runs -> (0,0)."""
    raise NotImplementedError


def run_toy(lines, mode="interpret"):
    """SET integer | ADD integer | PRINT. Initial value 0.
    Return (outputs, diagnostic or None). Build mode prechecks all input.
    Diagnostics include one-based line number. Modes: interpret or build.
    """
    raise NotImplementedError
    
