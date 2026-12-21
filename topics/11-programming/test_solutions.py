"""28 tests for reference contracts; not evidence for written reasoning.
To test student work, replace the import with 'import starter as s'.
"""
import unittest
import solutions as s

class ProgrammingTests(unittest.TestCase):
    def test_01_ticket_example(self):
        self.assertEqual(s.ticket_cost(3, 2), 29)
    def test_02_ticket_zero(self):
        self.assertEqual(s.ticket_cost(0, 0), 0)
    def test_03_ticket_negative(self):
        with self.assertRaises(ValueError): s.ticket_cost(-1, 2)
    def test_04_ticket_no_bool(self):
        with self.assertRaises(ValueError): s.ticket_cost(True, 2)
    def test_05_code_normal(self):
        self.assertEqual(s.code_label('ab07'), ('AB', 7))
    def test_06_code_strip(self):
        self.assertEqual(s.code_label(' xy90 '), ('XY', 90))
    def test_07_code_length(self):
        for x in ('', 'A12', 'ABC12'): self.assertIsNone(s.code_label(x))
    def test_08_code_positions(self):
        for x in ('1A12', 'ABx2', 'AB１２', 'éB12'): self.assertIsNone(s.code_label(x))
    def test_09_code_type(self):
        with self.assertRaises(ValueError): s.code_label(1234)
    def test_10_dispatch_first_boundary(self):
        self.assertEqual(s.dispatch(2, False), 5)
        self.assertEqual(s.dispatch(2.01, False), 9)
    def test_11_dispatch_second_boundary(self):
        self.assertEqual(s.dispatch(5, True), 12)
        self.assertEqual(s.dispatch(5.01, True), 17)
    def test_12_dispatch_invalid(self):
        for w in (0, -2, float('nan'), float('inf'), True):
            with self.assertRaises(ValueError): s.dispatch(w, False)
    def test_13_dispatch_flag(self):
        with self.assertRaises(ValueError): s.dispatch(2, 1)
    def test_14_menu_options(self):
        self.assertEqual([s.menu_action(x) for x in ('A', 'V', 'Q')], ['add', 'view', 'quit'])
    def test_15_menu_otherwise(self):
        self.assertEqual(s.menu_action('a'), 'invalid')
    def test_16_count_normal(self):
        self.assertEqual(s.count_total(4), 10)
    def test_17_count_empty(self):
        self.assertEqual(s.count_total(0), 0)
    def test_18_count_invalid(self):
        with self.assertRaises(ValueError): s.count_total(2.5)
    def test_19_sentinel_normal(self):
        self.assertEqual(s.sentinel_total([4, 0, 6, -1]), (10, 3))
    def test_20_sentinel_first(self):
        self.assertEqual(s.sentinel_total([-1]), (0, 0))
    def test_21_sentinel_ignores_tail(self):
        self.assertEqual(s.sentinel_total([3, -1, -8]), (3, 1))
    def test_22_sentinel_missing(self):
        for x in ([], [2, 3]):
            with self.assertRaises(ValueError): s.sentinel_total(x)
    def test_23_sentinel_invalid(self):
        with self.assertRaises(ValueError): s.sentinel_total([2, -3, -1])
    def test_24_attempt_retry(self):
        self.assertEqual(s.first_valid_attempt(['bad', '0', '3']), (3, 3))
        self.assertEqual(s.first_valid_attempt(['5']), (5, 1))
    def test_25_attempt_exhaustion(self):
        with self.assertRaises(ValueError): s.first_valid_attempt([])
        with self.assertRaises(ValueError): s.first_valid_attempt(['6'])
    def test_26_mean(self):
        self.assertEqual(s.mean(9, 2), 4.5)
        self.assertIsNone(s.mean(0, 0))
    def test_27_reference_model(self):
        box = [4]
        self.assertIsNone(s.add_to_box(box, 3))
        self.assertEqual(box, [7])
        with self.assertRaises(ValueError): s.add_to_box(box, -1)
        self.assertEqual(box, [7])
    def test_28_composition_no_mutation(self):
        data = [4, 6, -1]
        self.assertEqual(s.session_report(data), {'total': 10, 'count': 2, 'mean': 5.0})
        self.assertEqual(data, [4, 6, -1])
        self.assertEqual(s.session_report([-1]), {'total': 0, 'count': 0, 'mean': None})

if __name__ == '__main__':
    unittest.main()
