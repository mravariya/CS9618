"""Run from repo root with unittest discover; set CS9618_STUDENT=1 to test starter.py."""
import importlib
import os
import unittest

s = importlib.import_module("starter" if os.getenv("CS9618_STUDENT") == "1" else "solutions")

class RepresentationTests(unittest.TestCase):
    def test_base_examples(self):
        self.assertEqual(s.to_base(182, 2), "10110110")
        self.assertEqual(s.to_base(182, 16), "B6")
        self.assertEqual(s.to_base(0, 2), "0")

    def test_base_round_trips(self):
        for base in (2, 16):
            for n in range(1025):
                self.assertEqual(int(s.to_base(n, base), base), n)

    def test_invalid_base_inputs(self):
        for n, base in [(-1, 2), (1.5, 2), (5, 8), (True, 2)]:
            with self.assertRaises(ValueError):
                s.to_base(n, base)

    def test_all_eight_bit_signed_patterns(self):
        for n in range(256):
            self.assertEqual(s.signed_value(format(n, "08b")), n if n < 128 else n - 256)

    def test_signed_invalid(self):
        for value in ("", "102", " 01", 7):
            with self.assertRaises(ValueError):
                s.signed_value(value)

    def test_addition_examples(self):
        self.assertEqual(s.add_fixed(100, 40, 8), ("10001100", True))
        self.assertEqual(s.add_fixed(-1, 1, 8), ("00000000", False))
        self.assertEqual(s.add_fixed(-128, -1, 8), ("01111111", True))
        self.assertEqual(s.add_fixed(23, -9, 8), ("00001110", False))

    def test_four_bit_addition_exhaustive(self):
        for a in range(-8, 8):
            for b in range(-8, 8):
                bits, overflow = s.add_fixed(a, b, 4)
                self.assertEqual(int(bits, 2), (a + b) % 16)
                self.assertEqual(overflow, not -8 <= a + b <= 7)

    def test_addition_rejects_invalid(self):
        for args in ((128, 0, 8), (0, -129, 8), (0, 0, 0), (1.2, 0, 8)):
            with self.assertRaises(ValueError):
                s.add_fixed(*args)

    def test_bitmap(self):
        self.assertEqual(s.bitmap_bytes(320, 200, 6), 48000)
        self.assertEqual(s.bitmap_bytes(1, 1, 1), 1)
        self.assertEqual(s.bitmap_bytes(100, 80, 4), 4000)

    def test_audio(self):
        self.assertEqual(s.audio_bytes(24000, 12, 16, 2), 1152000)
        self.assertEqual(s.audio_bytes(16000, 0, 8, 1), 0)
        self.assertEqual(s.audio_bytes(1, 1, 1, 1), 1)

    def test_media_rejects_invalid(self):
        for args in ((0, 1, 1), (1, 2, -1), (True, 2, 1)):
            with self.assertRaises(ValueError):
                s.bitmap_bytes(*args)
        with self.assertRaises(ValueError):
            s.audio_bytes(100, -1, 8, 1)

    def test_rle_examples(self):
        self.assertEqual(s.rle_encode("AAAAABBCCCC"), [(5,"A"),(2,"B"),(4,"C")])
        self.assertEqual(s.rle_encode("A" * 300), [(255,"A"),(45,"A")])
        self.assertEqual(s.rle_encode(""), [])

    def test_rle_round_trip(self):
        for text in ("", "A", "ABAB", "A"*510, "éé字字字", "1,1,1"):
            self.assertEqual(s.rle_decode(s.rle_encode(text)), text)

    def test_rle_bad_data(self):
        for pairs in ([(0,"A")], [(256,"A")], [(1,"AB")], [(True,"A")], [(1,) ]):
            with self.assertRaises(ValueError):
                s.rle_decode(pairs)
        with self.assertRaises(ValueError):
            s.rle_encode(42)

if __name__ == "__main__":
    unittest.main()
