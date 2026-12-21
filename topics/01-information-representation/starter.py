"""Topic 1 learner file. Python 3.10+, no dependencies. See practicals.md."""

def to_base(value, base):
    """Non-negative integer -> uppercase base-2 or base-16 string; no bin/hex/format."""
    raise NotImplementedError

def signed_value(bits):
    """Decode a non-empty 0/1 string as two's complement. Reject malformed input."""
    raise NotImplementedError

def add_fixed(a, b, width):
    """Return (bit_string, signed_overflow) for signed integers; reject out-of-range inputs."""
    raise NotImplementedError

def bitmap_bytes(width, height, depth):
    """Contiguous packed payload only; round the final total up to whole bytes."""
    raise NotImplementedError

def audio_bytes(rate, seconds, depth, channels):
    """Whole-number inputs, fixed-width samples, no header; round final total up."""
    raise NotImplementedError

def rle_encode(data):
    """Return (count, symbol) list; split counts at 255. Empty input -> []."""
    raise NotImplementedError

def rle_decode(pairs):
    """Rebuild text. Require counts 1..255 and one-character string symbols."""
    raise NotImplementedError
