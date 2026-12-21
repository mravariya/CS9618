"""28 reference tests; prose, diagrams and exhaustive correctness need review."""
import unittest
import solutions as s


class DevelopmentTests(unittest.TestCase):
    def test_lower_bound(self):
        self.assertTrue(s.valid_count(1))

    def test_upper_bound(self):
        self.assertTrue(s.valid_count(12))

    def test_normal_count(self):
        self.assertTrue(s.valid_count(6))

    def test_below_bound(self):
        self.assertFalse(s.valid_count(0))

    def test_above_bound(self):
        self.assertFalse(s.valid_count(13))

    def test_wrong_types(self):
        for value in (True, False, 2.0, "2", None):
            self.assertFalse(s.valid_count(value))

    def test_charge_normal(self):
        self.assertEqual(s.charge(4), 3000)

    def test_charge_extremes(self):
        self.assertEqual((s.charge(1), s.charge(12)), (750, 9000))

    def test_charge_rejects(self):
        for value in (0, 13, True, "2"):
            with self.assertRaises(ValueError):
                s.charge(value)

    def test_quote_real_integration(self):
        self.assertEqual(s.quote(2), "2 seats: 1500 units")

    def test_quote_stub_contract(self):
        calls = []
        def stub(count):
            calls.append(count)
            return 123
        self.assertEqual(s.quote(3, stub), "3 seats: 123 units")
        self.assertEqual(calls, [3])

    def test_quote_rejects_before_call(self):
        calls = []
        with self.assertRaises(ValueError):
            s.quote(0, lambda count: calls.append(count))
        self.assertEqual(calls, [])

    def test_quote_bad_dependency(self):
        for result in (-1, True, "750"):
            with self.assertRaises(ValueError):
                s.quote(1, lambda count: result)

    def test_hold(self):
        self.assertEqual(s.transition("AVAILABLE", "hold"), "HELD")

    def test_pay_held(self):
        self.assertEqual(s.transition("HELD", "pay"), "CONFIRMED")

    def test_cancel_held(self):
        self.assertEqual(s.transition("HELD", "cancel"), "AVAILABLE")

    def test_expire_held(self):
        self.assertEqual(s.transition("HELD", "expire"), "AVAILABLE")

    def test_cancel_confirmed(self):
        self.assertEqual(s.transition("CONFIRMED", "cancel"), "AVAILABLE")

    def test_disallowed_known_events(self):
        for state, event in (("AVAILABLE", "pay"), ("CONFIRMED", "expire"), ("HELD", "hold")):
            self.assertEqual(s.transition(state, event), state)

    def test_unknown_state_event(self):
        for state, event in (("BAD", "pay"), ("HELD", "refund")):
            with self.assertRaises(ValueError):
                s.transition(state, event)

    def test_trace_history(self):
        self.assertEqual(s.trace_events(["hold", "pay", "cancel"]), ["AVAILABLE", "HELD", "CONFIRMED", "AVAILABLE"])

    def test_trace_empty_and_invalid(self):
        self.assertEqual(s.trace_events([]), ["AVAILABLE"])
        with self.assertRaises(ValueError):
            s.trace_events([], "BAD")

    def test_mean_normal(self):
        self.assertEqual(s.mean_wait([2, 4, 9]), 5.0)

    def test_mean_empty_single_zero(self):
        self.assertIsNone(s.mean_wait([]))
        self.assertEqual(s.mean_wait([0]), 0.0)

    def test_mean_rejects_without_mutation(self):
        values = [2, -1]
        with self.assertRaises(ValueError):
            s.mean_wait(values)
        self.assertEqual(values, [2, -1])
        with self.assertRaises(ValueError):
            s.mean_wait([True])

    def test_enhancement_member(self):
        self.assertEqual(s.enhanced_charge(3, True), 2100)

    def test_enhancement_regression_all_counts(self):
        for count in range(1, 13):
            self.assertEqual(s.enhanced_charge(count), s.charge(count))

    def test_enhancement_rejects(self):
        for count, member in ((0, False), (13, True), (True, False), (1, "yes")):
            with self.assertRaises(ValueError):
                s.enhanced_charge(count, member)


if __name__ == "__main__":
    unittest.main()
