"""28 original test methods. Run: python -m unittest discover -s this-folder -v"""
import unittest
from solutions import (rank_frontier, neuron, linear_predictions,
                       mean_squared_error, gradient_step, discounted_return)


class AITests(unittest.TestCase):
    def test_01_astar_priority(self):
        self.assertEqual(rank_frontier([("B", 5, 4), ("A", 2, 5)]),
                         [("A", 7), ("B", 9)])

    def test_02_dijkstra_priority(self):
        self.assertEqual(rank_frontier([("B", 1, 9), ("A", 2, 0)], False),
                         [("B", 1), ("A", 2)])

    def test_03_alphabetical_ties(self):
        self.assertEqual(rank_frontier([("C", 1, 3), ("A", 2, 2)]),
                         [("A", 4), ("C", 4)])

    def test_04_empty_frontier(self):
        self.assertEqual(rank_frontier([]), [])

    def test_05_reject_negative(self):
        for row in [("A", -1, 0), ("A", 0, -1)]:
            with self.subTest(row=row), self.assertRaises(ValueError):
                rank_frontier([row])

    def test_06_labels(self):
        for rows in [[("A", 0, 0), ("A", 1, 1)], [("", 0, 0)]]:
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                rank_frontier(rows)

    def test_07_no_mutation(self):
        rows = [("B", 5, 4), ("A", 2, 5)]
        original = rows[:]
        rank_frontier(rows)
        self.assertEqual(rows, original)

    def test_08_neuron_example(self):
        self.assertEqual(neuron([2, 1], [0.5, -1], 0.25), (0.25, 1))

    def test_09_neuron_boundary(self):
        self.assertEqual(neuron([1], [0]), (0, 1))

    def test_10_neuron_negative(self):
        self.assertEqual(neuron([2], [-1], 0.5), (-1.5, 0))

    def test_11_vector_validation(self):
        for xs, ws in [([], []), ([1], [1, 2])]:
            with self.subTest(xs=xs), self.assertRaises(ValueError):
                neuron(xs, ws)

    def test_12_predictions(self):
        self.assertEqual(linear_predictions([1, 2, 3], 2, 1), [3, 5, 7])

    def test_13_prediction_empty(self):
        self.assertEqual(linear_predictions([], 2, 1), [])

    def test_14_constant_model(self):
        self.assertEqual(linear_predictions([-3, 0, 8], 0, 4), [4, 4, 4])

    def test_15_zero_mse(self):
        self.assertEqual(mean_squared_error([3, 5, 7], [3, 5, 7]), 0)

    def test_16_nonzero_mse(self):
        self.assertAlmostEqual(mean_squared_error([3, 5, 7], [2, 3, 4]), 14 / 3)

    def test_17_signed_residuals(self):
        self.assertEqual(mean_squared_error([0, 2], [2, 0]), 4)

    def test_18_mse_validation(self):
        for ys, ps in [([], []), ([1], [1, 2])]:
            with self.subTest(ys=ys), self.assertRaises(ValueError):
                mean_squared_error(ys, ps)

    def test_19_gradient_update(self):
        w, b, loss = gradient_step(2, 5, 1, 0, 0.1)
        self.assertAlmostEqual(w, 1.6)
        self.assertAlmostEqual(b, 0.3)
        self.assertEqual(loss, 4.5)

    def test_20_zero_error_update(self):
        self.assertEqual(gradient_step(2, 5, 2, 1, 0.1), (2, 1, 0))

    def test_21_loss_reduction(self):
        w, b, old_loss = gradient_step(2, 5, 1, 0, 0.1)
        self.assertLess((w * 2 + b - 5) ** 2 / 2, old_loss)

    def test_22_invalid_rate(self):
        for rate in [0, -0.1]:
            with self.subTest(rate=rate), self.assertRaises(ValueError):
                gradient_step(1, 1, 0, 0, rate)

    def test_23_undiscounted(self):
        self.assertEqual(discounted_return([2, -1, 5]), 6)

    def test_24_discounted(self):
        self.assertEqual(discounted_return([2, 0, 8], 0.5), 4)

    def test_25_discount_zero(self):
        self.assertEqual(discounted_return([2, 10, 20], 0), 2)

    def test_26_empty_episode(self):
        self.assertEqual(discounted_return([], 0.5), 0)

    def test_27_invalid_discount(self):
        for gamma in [-0.1, 1.1]:
            with self.subTest(gamma=gamma), self.assertRaises(ValueError):
                discounted_return([1], gamma)

    def test_28_nonfinite_and_boolean(self):
        cases = [lambda: neuron([float("nan")], [1]),
                 lambda: linear_predictions([True], 1, 0),
                 lambda: mean_squared_error([1], [float("inf")]),
                 lambda: rank_frontier([("A", 0, float("inf"))]),
                 lambda: gradient_step(1, 1, 1, 0, float("nan")),
                 lambda: discounted_return([1], True)]
        for call in cases:
            with self.subTest(call=call), self.assertRaises(ValueError):
                call()


if __name__ == "__main__":
    unittest.main()
