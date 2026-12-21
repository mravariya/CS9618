"""28 original reference tests: samples, not a proof for all algorithms."""
import unittest
from solutions import (abstract_request, delivery_quote, club_eligible,
                       summarise_counts, pack_batches)

class Abstraction(unittest.TestCase):
    def test_relevant(self):
        self.assertEqual(abstract_request({"boxes": 4, "express": True}), (4, True))
    def test_ignores_presentation(self):
        self.assertEqual(abstract_request({"boxes": 0, "express": False, "colour": "blue"}), (0, False))
    def test_preserves_input(self):
        row = {"boxes": 2, "express": False, "label": "fiction"}
        before = row.copy()
        abstract_request(row)
        self.assertEqual(row, before)
    def test_missing(self):
        with self.assertRaises(ValueError):
            abstract_request({"boxes": 2})
    def test_types_and_range(self):
        for boxes, express in [(True, False), (-1, True), (21, False), (2, "yes")]:
            with self.assertRaises(ValueError):
                abstract_request({"boxes": boxes, "express": express})

class Decomposition(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(delivery_quote(4, False), 12)
    def test_express(self):
        self.assertEqual(delivery_quote(4, True), 17)
    def test_zero(self):
        self.assertEqual(delivery_quote(0, True), 0)
    def test_upper(self):
        self.assertEqual(delivery_quote(20, True), 65)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            delivery_quote(2.5, False)

class Logic(unittest.TestCase):
    def test_member_boundary(self):
        self.assertTrue(club_eligible(12, True, False))
    def test_pass_boundary(self):
        self.assertTrue(club_eligible(12, False, True))
    def test_neither(self):
        self.assertFalse(club_eligible(12, False, False))
    def test_young_with_both(self):
        self.assertFalse(club_eligible(11, True, True))
    def test_eight_combinations(self):
        for old in (False, True):
            for member in (False, True):
                for guest in (False, True):
                    expected = old and (member or guest)
                    self.assertEqual(club_eligible(12 if old else 11, member, guest), expected)
    def test_invalid(self):
        for args in [(True, False, False), (121, True, False), (12, 1, False)]:
            with self.assertRaises(ValueError):
                club_eligible(*args)

class Iteration(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(summarise_counts([4, 0, 6, -1]), (10, 3, 10/3))
    def test_first_sentinel(self):
        self.assertEqual(summarise_counts([-1]), (0, 0, None))
    def test_zero_data(self):
        self.assertEqual(summarise_counts([0, -1]), (0, 1, 0))
    def test_boundary(self):
        self.assertEqual(summarise_counts([20, -1]), (20, 1, 20))
    def test_ignores_unread_tail(self):
        self.assertEqual(summarise_counts([2, -1, "unread"]), (2, 1, 2))
    def test_invalid_or_missing(self):
        for values in [[], [4], [-2, -1], [21, -1], [True, -1]]:
            with self.assertRaises(ValueError):
                summarise_counts(values)

class Refinement(unittest.TestCase):
    def test_remainder(self):
        self.assertEqual(pack_batches(17, 5), (3, 2))
    def test_exact(self):
        self.assertEqual(pack_batches(15, 5), (3, 0))
    def test_zero(self):
        self.assertEqual(pack_batches(0, 5), (0, 0))
    def test_less_than_capacity(self):
        self.assertEqual(pack_batches(4, 5), (0, 4))
    def test_invariant_grid(self):
        for total in range(40):
            for capacity in range(1, 9):
                full, remainder = pack_batches(total, capacity)
                self.assertEqual(total, full * capacity + remainder)
                self.assertTrue(0 <= remainder < capacity)
    def test_invalid(self):
        for args in [(5, 0), (-1, 4), (10001, 5), (5, 101), (5, True)]:
            with self.assertRaises(ValueError):
                pack_batches(*args)

if __name__ == "__main__":
    unittest.main()
  
