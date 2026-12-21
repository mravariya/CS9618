"""Original regression tests. From this folder: python3 -m unittest -v."""
import unittest
from itertools import product
from solutions import buffer_trace, hit_test, thermostat, gate, evaluate, truth_table, from_rows


class HardwareModels(unittest.TestCase):
    def test_buffer_empty(self):
        self.assertEqual(buffer_trace([], 4, 1), [])

    def test_buffer_burst(self):
        self.assertEqual(buffer_trace([5, 0, 2], 4, 1), [(4, 1, 3), (0, 0, 2), (2, 0, 3)])

    def test_buffer_no_service(self):
        self.assertEqual(buffer_trace([2, 3], 3, 0), [(2, 0, 2), (1, 2, 3)])

    def test_buffer_zero_capacity(self):
        self.assertEqual(buffer_trace([3, 0], 0, 2), [(0, 3, 0), (0, 0, 0)])

    def test_buffer_rejects_invalid(self):
        for args in (([-1], 3, 1), ([1], -1, 1), ([1], 3, -1), ([1.5], 3, 1), ([True], 3, 1)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                buffer_trace(*args)

    def test_touch_inside(self):
        self.assertTrue(hit_test(12, 22, (10, 20, 30, 40)))

    def test_touch_edges(self):
        self.assertTrue(hit_test(10, 20, (10, 20, 30, 40)))
        self.assertFalse(hit_test(30, 20, (10, 20, 30, 40)))
        self.assertFalse(hit_test(10, 40, (10, 20, 30, 40)))

    def test_touch_outside(self):
        self.assertFalse(hit_test(9, 22, (10, 20, 30, 40)))
        self.assertFalse(hit_test(12, 19, (10, 20, 30, 40)))

    def test_touch_bad_bounds(self):
        for rect in ((0, 0, 0, 5), (3, 0, 2, 5), (0, 0, 2), (0, 0, 2, float('inf'))):
            with self.subTest(rect=rect), self.assertRaises(ValueError):
                hit_test(1, 1, rect)

    def test_touch_bad_coordinate(self):
        for val in (float('nan'), float('inf'), True, '1'):
            with self.subTest(val=val), self.assertRaises(ValueError):
                hit_test(val, 1, (0, 0, 2, 2))

    def test_heat_sequence(self):
        self.assertEqual(thermostat([17, 20, 23, 20]), [1, 1, 0, 0])

    def test_heat_thresholds(self):
        self.assertEqual(thermostat([18, 22, 18]), [1, 0, 1])

    def test_heat_history(self):
        self.assertEqual(thermostat([20], initial=1), [1])
        self.assertEqual(thermostat([20], initial=0), [0])

    def test_heat_empty(self):
        self.assertEqual(thermostat([]), [])

    def test_heat_invalid(self):
        for readings in ([None], [float('nan')], [True], ['19']):
            with self.subTest(readings=readings), self.assertRaises(ValueError):
                thermostat(readings)
        with self.assertRaises(ValueError):
            thermostat([20], low=22, high=18)
        with self.assertRaises(ValueError):
            thermostat([20], initial=2)

    def test_not(self):
        self.assertEqual([gate('NOT', a) for a in (0, 1)], [1, 0])

    def test_and_or(self):
        rows = list(product((0, 1), repeat=2))
        self.assertEqual([gate('AND', *r) for r in rows], [0, 0, 0, 1])
        self.assertEqual([gate('OR', *r) for r in rows], [0, 1, 1, 1])

    def test_nand_nor(self):
        rows = list(product((0, 1), repeat=2))
        self.assertEqual([gate('NAND', *r) for r in rows], [1, 1, 1, 0])
        self.assertEqual([gate('NOR', *r) for r in rows], [1, 0, 0, 0])

    def test_xor(self):
        self.assertEqual([gate('XOR', *r) for r in product((0, 1), repeat=2)], [0, 1, 1, 0])

    def test_gate_invalid(self):
        for args in (('NOT', 0, 1), ('OR', 0), ('BAD', 0, 1), ('AND', 2, 0), ('AND', True, 0)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                gate(*args)

    def test_circuit_trace(self):
        expr = ('AND', ('OR', 'A', 'B'), ('NOT', 'C'))
        self.assertEqual(evaluate(expr, {'A': 0, 'B': 1, 'C': 1}), 0)
        self.assertEqual(evaluate(expr, {'A': 0, 'B': 1, 'C': 0}), 1)

    def test_complete_table(self):
        expr = ('AND', ('OR', 'A', 'B'), ('NOT', 'C'))
        self.assertEqual(truth_table(expr, ['A', 'B', 'C']),
                         [(0,0,0,0), (0,0,1,0), (0,1,0,1), (0,1,1,0),
                          (1,0,0,1), (1,0,1,0), (1,1,0,1), (1,1,1,0)])

    def test_bad_expression(self):
        for expr in ((), ('NOT', 'A', 'B'), ('BAD', 'A', 'B'), ['AND', 'A', 'B'], 'C'):
            with self.subTest(expr=expr), self.assertRaises(ValueError):
                evaluate(expr, {'A': 0, 'B': 1})

    def test_bad_names(self):
        for names in ([], ['A', 'A'], ['']):
            with self.subTest(names=names), self.assertRaises(ValueError):
                truth_table(0, names)

    def test_from_rows_xor(self):
        expr = from_rows(['A', 'B'], [(0, 1), (1, 0)])
        self.assertEqual([r[-1] for r in truth_table(expr, ['A', 'B'])], [0, 1, 1, 0])

    def test_from_rows_constant_and_single(self):
        self.assertEqual([r[-1] for r in truth_table(from_rows(['A'], []), ['A'])], [0, 0])
        self.assertEqual([r[-1] for r in truth_table(from_rows(['A'], [(0,), (1,)]), ['A'])], [1, 1])
        expr = from_rows(['A', 'B', 'C'], [(1, 0, 1)])
        self.assertEqual([r[-1] for r in truth_table(expr, ['A', 'B', 'C'])], [0,0,0,0,0,1,0,0])

    def test_from_rows_invalid(self):
        for names, rows in (([], []), (['A', 'A'], []), (['A'], [(2,)]), (['A', 'B'], [(1,)])):
            with self.subTest(names=names, rows=rows), self.assertRaises(ValueError):
                from_rows(names, rows)


if __name__ == '__main__':
    unittest.main()
  
