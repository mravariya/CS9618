"""Original reference solutions. Do not distribute before independent attempts."""

def whole(value, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError("expected whole integer in range")
    return value

def to_base(value, base):
    whole(value)
    if base not in (2, 16):
        raise ValueError("base must be 2 or 16")
    if value == 0:
        return "0"
    digits = "0123456789ABCDEF"
    answer = ""
    while value:
        value, remainder = divmod(value, base)
        answer = digits[remainder] + answer
    return answer

def signed_value(bits):
    if not isinstance(bits, str) or not bits or any(c not in "01" for c in bits):
        raise ValueError("expected non-empty binary string")
    value = int(bits, 2)
    return value - (1 << len(bits)) if bits[0] == "1" else value

def add_fixed(a, b, width):
    whole(width, 1)
    low, high = -(1 << (width - 1)), (1 << (width - 1)) - 1
    for value in (a, b):
        if type(value) is not int or not low <= value <= high:
            raise ValueError("operand outside signed range")
    total = a + b
    stored = total & ((1 << width) - 1)
    return format(stored, "0" + str(width) + "b"), not low <= total <= high

def bitmap_bytes(width, height, depth):
    bits = whole(width, 1) * whole(height, 1) * whole(depth, 1)
    return (bits + 7) // 8

def audio_bytes(rate, seconds, depth, channels):
    bits = whole(rate, 1) * whole(seconds) * whole(depth, 1) * whole(channels, 1)
    return (bits + 7) // 8

def rle_encode(data):
    if not isinstance(data, str):
        raise ValueError("expected a string")
    result = []
    for symbol in data:
        if result and result[-1][1] == symbol and result[-1][0] < 255:
            count, _ = result[-1]
            result[-1] = (count + 1, symbol)
        else:
            result.append((1, symbol))
    return result

def rle_decode(pairs):
    result = []
    for pair in pairs:
        if not isinstance(pair, (tuple, list)) or len(pair) != 2:
            raise ValueError("expected count/symbol pair")
        count, symbol = pair
        if type(count) is not int or not 1 <= count <= 255:
            raise ValueError("count outside 1..255")
        if not isinstance(symbol, str) or len(symbol) != 1:
            raise ValueError("expected one character")
        result.append(symbol * count)
    return "".join(result)

if __name__ == "__main__":
    print("182 in binary/hex:", to_base(182, 2), to_base(182, 16))
    print("100 + 40 in eight signed bits:", add_fixed(100, 40, 8))
    print("Bitmap bytes:", bitmap_bytes(320, 200, 6))
    print("Audio bytes:", audio_bytes(24000, 12, 16, 2))
    print("RLE:", rle_encode("AAAAABBCCCC"))
