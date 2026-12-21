"""28 original reference tests. Private learner copy may change import to starter."""
import unittest
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from solutions import (make_loan, return_loan, cell, row_totals, linear_search,
                       bubble_sort, write_lines, read_lines, ArrayStack,
                       ArrayQueue, ArrayLinkedList)

class Records(unittest.TestCase):
    def loan(self, **changes):
        args = dict(code='K07', units=3, rate=2.5, returned=False,
                    due=date(2027, 2, 6), bay='B')
        args.update(changes)
        return make_loan(**args)
    def test_fields(self):
        x = self.loan()
        self.assertEqual((x.code, x.units, x.rate, x.bay), ('K07', 3, 2.5, 'B'))
    def test_update_copy(self):
        x = self.loan()
        self.assertTrue(return_loan(x).returned)
        self.assertFalse(x.returned)
    def test_zero(self):
        self.assertEqual(self.loan(units=0, rate=0).rate, 0.0)
    def test_bad_count(self):
        for v in (-1, True, 2.5):
            with self.assertRaises(ValueError): self.loan(units=v)
    def test_bad_field_types(self):
        for changes in (dict(code=''), dict(rate=-1), dict(rate=float('nan')),
                        dict(returned=1), dict(due='2027-02-06'), dict(bay='BB')):
            with self.assertRaises(ValueError): self.loan(**changes)

class Arrays(unittest.TestCase):
    def test_corners(self):
        self.assertEqual(cell([[4, 2], [7, 1]], 2, 2), 1)
        self.assertEqual(cell([[4, 2], [7, 1]], 1, 1), 4)
    def test_bounds(self):
        for r, c in ((0, 1), (1, 0), (3, 1), (1, 3), (True, 1)):
            with self.assertRaises(IndexError): cell([[1, 2], [3, 4]], r, c)
    def test_bad_shape(self):
        for g in ([], [[]], [[1], [2, 3]]):
            with self.assertRaises(ValueError): cell(g, 1, 1)
    def test_totals(self):
        self.assertEqual(row_totals([[4, 2, 0], [1, 3, 5]]), [6, 9])
        self.assertEqual(row_totals([[-2, 2]]), [0])
    def test_empty_totals_and_ragged(self):
        self.assertEqual(row_totals([]), [])
        for g in ([[]], [[1], [2, 3]]):
            with self.assertRaises(ValueError): row_totals(g)

class Algorithms(unittest.TestCase):
    def test_first_duplicate(self):
        self.assertEqual(linear_search([7, 2, 7], 7), 1)
    def test_missing_empty_last(self):
        self.assertEqual(linear_search([], 8), 0)
        self.assertEqual(linear_search([3, 4], 8), 0)
        self.assertEqual(linear_search([3, 4], 4), 2)
    def test_passes(self):
        self.assertEqual(bubble_sort([7, 2, 5, 1]),
                         ([1, 2, 5, 7], [[2, 5, 1, 7], [2, 1, 5, 7], [1, 2, 5, 7]]))
    def test_sorted_and_short(self):
        self.assertEqual(bubble_sort([1, 2]), ([1, 2], [[1, 2]]))
        self.assertEqual(bubble_sort([]), ([], []))
        self.assertEqual(bubble_sort([4]), ([4], []))
    def test_copy_and_duplicates(self):
        x = [2, -1, 2, 0]
        self.assertEqual(bubble_sort(x)[0], [-1, 0, 2, 2])
        self.assertEqual(x, [2, -1, 2, 0])
    def test_small_domain(self):
        from itertools import product
        for n in range(5):
            for x in product(range(3), repeat=n):
                self.assertEqual(bubble_sort(x)[0], sorted(x))

class Files(unittest.TestCase):
    def test_roundtrip_blank_spaces_unicode(self):
        with TemporaryDirectory() as d:
            p = Path(d) / 'notes.txt'
            write_lines(p, ['kit', '', '  return  ', 'café'])
            self.assertEqual(read_lines(p), ['kit', '', '  return  ', 'café'])
    def test_write_replaces(self):
        with TemporaryDirectory() as d:
            p = Path(d) / 'notes.txt'
            write_lines(p, ['old', 'extra'])
            write_lines(p, ['new'])
            self.assertEqual(read_lines(p), ['new'])
    def test_append_preserves(self):
        with TemporaryDirectory() as d:
            p = Path(d) / 'notes.txt'
            write_lines(p, ['a'])
            write_lines(p, ['b'], append=True)
            self.assertEqual(read_lines(p), ['a', 'b'])
    def test_empty_and_missing(self):
        with TemporaryDirectory() as d:
            p = Path(d) / 'notes.txt'
            with self.assertRaises(FileNotFoundError): read_lines(p)
            write_lines(p, [])
            self.assertEqual(read_lines(p), [])
    def test_reject_before_truncate(self):
        with TemporaryDirectory() as d:
            p = Path(d) / 'notes.txt'
            write_lines(p, ['keep'])
            for bad in (['x\ny'], ['x\ry'], [3]):
                with self.assertRaises(ValueError): write_lines(p, bad)
                self.assertEqual(read_lines(p), ['keep'])

class ADTs(unittest.TestCase):
    def test_stack_lifo_edit(self):
        s = ArrayStack(2)
        s.push('A'); s.push('B'); s.edit_top('C')
        self.assertEqual([s.pop(), s.pop()], ['C', 'A'])
        self.assertEqual(s.count, 0)
    def test_stack_bounds(self):
        s = ArrayStack(1)
        with self.assertRaises(IndexError): s.pop()
        with self.assertRaises(IndexError): s.edit_top('X')
        s.push('A')
        with self.assertRaises(OverflowError): s.push('B')
        self.assertEqual(s.pop(), 'A')
    def test_queue_fifo_edit(self):
        q = ArrayQueue(3)
        q.enqueue('A'); q.enqueue('B'); q.edit_front('C')
        self.assertEqual([q.dequeue(), q.dequeue()], ['C', 'B'])
    def test_queue_wrap_and_bounds(self):
        q = ArrayQueue(2)
        with self.assertRaises(IndexError): q.dequeue()
        with self.assertRaises(IndexError): q.edit_front('X')
        q.enqueue('A'); q.enqueue('B')
        with self.assertRaises(OverflowError): q.enqueue('C')
        self.assertEqual(q.dequeue(), 'A')
        q.enqueue('C')
        self.assertEqual([q.dequeue(), q.dequeue()], ['B', 'C'])
    def test_list_add_edit_delete(self):
        x = ArrayLinkedList(3)
        x.add_front('A'); x.add_front('B'); x.add_front('C')
        x.edit(2, 'D')
        self.assertEqual(x.values(), ['C', 'D', 'A'])
        self.assertEqual(x.delete(2), 'D')
        self.assertEqual(x.values(), ['C', 'A'])
        self.assertEqual(x.delete(2), 'A')
        self.assertEqual(x.delete(1), 'C')
        self.assertEqual(x.values(), [])
    def test_list_reuse_and_bounds(self):
        x = ArrayLinkedList(1)
        with self.assertRaises(IndexError): x.delete(1)
        x.add_front('A')
        with self.assertRaises(OverflowError): x.add_front('B')
        with self.assertRaises(IndexError): x.edit(0, 'B')
        x.delete(1); x.add_front('B')
        self.assertEqual(x.values(), ['B'])
    def test_invalid_capacities(self):
        for cls in (ArrayStack, ArrayQueue, ArrayLinkedList):
            for cap in (0, -1, True, 1.5):
                with self.assertRaises(ValueError): cls(cap)

if __name__ == '__main__':
    unittest.main()
  
