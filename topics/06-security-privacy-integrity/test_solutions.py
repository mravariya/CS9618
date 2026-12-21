"""Reference examples + boundaries, not proof of universal correctness."""
import unittest
from solutions import (may, validate, within_limit, double_entry, check_digit,
                       code_ok, add_even, even_ok, block_frame, parity_report, checksum)

class SecurityIntegrityTests(unittest.TestCase):
    def test_read(self):
        self.assertTrue(may("reader", "read"))
    def test_reader_denied(self):
        self.assertFalse(may("reader", "correct"))
    def test_clerk(self):
        self.assertTrue(may("clerk", "append"))
        self.assertFalse(may("clerk", "correct"))
    def test_manager(self):
        self.assertTrue(may("manager", "correct"))
    def test_default_deny(self):
        self.assertFalse(may("unknown", "read"))
        self.assertFalse(may("manager", "delete"))
    def test_valid_boundaries(self):
        for q in (1, 25):
            self.assertEqual(validate("AB042", q, "N", {"N"}), [])
    def test_range_fail(self):
        for q in (0, 26, True, "2", 2.0):
            self.assertIn("range", validate("AB042", q, "N", {"N"}))
    def test_presence(self):
        self.assertIn("presence", validate("   ", 2, "N", {"N"}))
    def test_length(self):
        self.assertIn("length", validate("AB42", 2, "N", {"N"}))
    def test_format(self):
        for code in ("ab042", "AB04X", "AB０４２"):
            self.assertIn("format", validate(code, 2, "N", {"N"}))
    def test_existence(self):
        self.assertEqual(validate("AB042", 2, "S", {"N"}), ["existence"])
    def test_all_errors(self):
        self.assertEqual(validate(None, 0, "S", {"N"}),
                         ["presence", "length", "format", "range", "existence"])
    def test_limit(self):
        self.assertTrue(within_limit(25, 25))
        self.assertTrue(within_limit(-1, 25))
        self.assertFalse(within_limit(26, 25))
        self.assertFalse(within_limit(True, 25))
    def test_double_entry(self):
        self.assertTrue(double_entry("31424", "31424"))
        self.assertFalse(double_entry("Ab", "AB"))
        self.assertFalse(double_entry("AB", "AB "))
    def test_check_digit(self):
        self.assertEqual(check_digit("3142"), "4")
    def test_zero_digit(self):
        self.assertEqual(check_digit("0000"), "0")
        self.assertTrue(code_ok("00000"))
    def test_bad_payload(self):
        for value in ("123", "12a4", "１２３４", 1234):
            with self.assertRaises(ValueError):
                check_digit(value)
    def test_complete_code(self):
        self.assertTrue(code_ok("31424"))
        for value in ("31425", "3142", None, "3142x"):
            self.assertFalse(code_ok(value))
    def test_parity_append(self):
        self.assertEqual(add_even("1011"), "10111")
        self.assertEqual(add_even("00000000"), "000000000")
    def test_byte_parity(self):
        self.assertTrue(even_ok("10111"))
        self.assertFalse(even_ok("00111"))
    def test_bad_bits(self):
        for value in ("", "102", 101):
            with self.assertRaises(ValueError):
                add_even(value)
    def test_block(self):
        self.assertEqual(block_frame(["1011", "0110", "1100"]),
                         ["10111", "01100", "11000", "00011"])
    def test_block_clean(self):
        self.assertEqual(parity_report(block_frame(["1011", "0110", "1100"])), ([], []))
    def test_single_noise_bit(self):
        self.assertEqual(parity_report(["10111", "01000", "11000", "00011"]), ([1], [2]))
    def test_corner_noise(self):
        self.assertEqual(parity_report(["10111", "01100", "11000", "00010"]), ([3], [4]))
    def test_bad_shapes(self):
        for value in ([], ["01", "1"], ["02"]):
            with self.assertRaises(ValueError):
                block_frame(value)
        for value in ([], ["0"], ["01", "1"]):
            with self.assertRaises(ValueError):
                parity_report(value)
    def test_checksum(self):
        self.assertEqual(checksum([100, 90, 80]), 14)
        self.assertEqual(checksum([]), 0)
        self.assertEqual(checksum([255, 1]), 0)
    def test_checksum_bad_bytes(self):
        for value in (-1, 256, True, 1.5):
            with self.assertRaises(ValueError):
                checksum([value])

if __name__ == "__main__":
    unittest.main()
