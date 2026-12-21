"""28 reference methods: examples/boundaries, not universal proof or approval."""
import unittest
from solutions import eligible, missing_credit, selection_rate, rate_gap, energy_kwh, review_gaps

class EthicsSupportTests(unittest.TestCase):
    def test_eligible(self):
        self.assertTrue(eligible({"cost": 10, "rights": ["study", "modify"]}, {"modify"}, 10))
    def test_budget(self):
        self.assertFalse(eligible({"cost": 11, "rights": ["study"]}, {"study"}, 10))
    def test_missing_right(self):
        self.assertFalse(eligible({"cost": 0, "rights": ["run"]}, {"share"}, 10))
    def test_empty_needs(self):
        self.assertTrue(eligible({"cost": 0, "rights": []}, [], 0))
    def test_bad_budget(self):
        for value in (-1, True, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                eligible({"cost": 0, "rights": []}, [], value)
    def test_bad_card(self):
        for card in ({}, {"cost": -1, "rights": []}, {"cost": 0, "rights": "run"}):
            with self.assertRaises(ValueError):
                eligible(card, [], 10)
    def test_bad_needs(self):
        with self.assertRaises(ValueError):
            eligible({"cost": 0, "rights": []}, [1], 10)
    def test_credit_complete(self):
        self.assertEqual(missing_credit([{"name": "A", "source": "local card", "version": "1", "licence": "Fictional", "credit": "Team A"}]), [])
    def test_credit_missing(self):
        self.assertEqual(missing_credit([{"name": "A"}]), [("A", ["source", "version", "licence", "credit"])])
    def test_credit_whitespace(self):
        self.assertEqual(missing_credit([{"name": "A", "source": " ", "version": "1", "licence": "L", "credit": "C"}]), [("A", ["source"])])
    def test_credit_empty(self):
        self.assertEqual(missing_credit([]), [])
    def test_bad_name(self):
        for record in ({}, {"name": " "}, 2):
            with self.assertRaises(ValueError):
                missing_credit([record])
    def test_rate(self):
        self.assertAlmostEqual(selection_rate(30, 100), 0.3)
    def test_rate_boundaries(self):
        self.assertEqual(selection_rate(0, 5), 0)
        self.assertEqual(selection_rate(5, 5), 1)
    def test_zero_total(self):
        with self.assertRaises(ValueError):
            selection_rate(0, 0)
    def test_bad_counts(self):
        for selected, total in ((-1, 5), (6, 5), (True, 5), (1, 2.0)):
            with self.assertRaises(ValueError):
                selection_rate(selected, total)
    def test_gap(self):
        self.assertAlmostEqual(rate_gap(30, 100, 10, 20), 0.2)
    def test_equal_rates(self):
        self.assertEqual(rate_gap(1, 2, 2, 4), 0)
    def test_gap_invalid(self):
        with self.assertRaises(ValueError):
            rate_gap(1, 2, 0, 0)
    def test_energy(self):
        self.assertEqual(energy_kwh(250, 2, 4), 2)
    def test_energy_zero(self):
        self.assertEqual(energy_kwh(250, 2, 0), 0)
        self.assertEqual(energy_kwh(0, 2), 0)
    def test_energy_fraction(self):
        self.assertAlmostEqual(energy_kwh(100, 0.5), 0.05)
    def test_energy_bad_values(self):
        for watts, hours in ((-1, 2), (1, float("inf")), (True, 2)):
            with self.assertRaises(ValueError):
                energy_kwh(watts, hours)
    def test_energy_bad_runs(self):
        for runs in (-1, True, 1.5):
            with self.assertRaises(ValueError):
                energy_kwh(100, 2, runs)
    def test_review_complete(self):
        plan = {key: "Recorded evidence" for key in ("stakeholders", "evidence", "risks", "safeguards", "owner", "review_trigger")}
        self.assertEqual(review_gaps(plan), [])
    def test_review_missing(self):
        self.assertEqual(review_gaps({}), ["stakeholders", "evidence", "risks", "safeguards", "owner", "review_trigger"])
    def test_review_blank(self):
        self.assertEqual(review_gaps({"owner": " "}), ["stakeholders", "evidence", "risks", "safeguards", "owner", "review_trigger"])
    def test_review_invalid(self):
        with self.assertRaises(ValueError):
            review_gaps([])

if __name__ == "__main__":
    unittest.main()
