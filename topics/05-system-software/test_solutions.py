"""27 independent test methods; run in this topic directory."""
import unittest
import zlib
from solutions import (allocate, round_robin, archive, unpack, snapshot,
                       restore_file, library_call, costs, run_toy)


class MemoryTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(allocate(24, 6, [10, 4, 5]), ([True, True, False], 4))
    def test_exact(self):
        self.assertEqual(allocate(8, 2, [6]), ([True], 0))
    def test_rejection_keeps_free(self):
        self.assertEqual(allocate(8, 2, [7, 2]), ([False, True], 4))
    def test_zero(self):
        self.assertEqual(allocate(0, 0, [0]), ([True], 0))
    def test_invalid(self):
        for args in [(-1, 0, []), (2, 3, []), (3, 0, [-1]),
                     (3, 0, [True]), (3, 0, [1.5])]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                allocate(*args)


class ProcessTests(unittest.TestCase):
    def test_two(self):
        self.assertEqual(round_robin([('A', 3), ('B', 2)]), ['A','B','A','B','A'])
    def test_empty(self):
        self.assertEqual(round_robin([]), [])
    def test_single(self):
        self.assertEqual(round_robin([('A', 2)]), ['A','A'])
    def test_does_not_mutate(self):
        jobs = [('A', 1), ('B', 1)]
        self.assertEqual(round_robin(jobs), ['A','B'])
        self.assertEqual(jobs, [('A', 1), ('B', 1)])
    def test_bad_jobs(self):
        for jobs in [[('A', 0)], [('A', -1)], [('A', 1), ('A', 2)], [('', 1)]]:
            with self.subTest(jobs=jobs), self.assertRaises(ValueError):
                round_robin(jobs)


class CompressionTests(unittest.TestCase):
    def test_repeated(self):
        data = b'A' * 1000
        blob = archive(data)
        self.assertEqual(unpack(blob), data)
        self.assertLess(len(blob), len(data))
    def test_empty(self):
        self.assertEqual(unpack(archive(b'')), b'')
    def test_varied(self):
        data = bytes(range(256))
        self.assertEqual(unpack(archive(data)), data)
    def test_bad_input(self):
        with self.assertRaises(TypeError):
            archive('text')
        with self.assertRaises(zlib.error):
            unpack(b'not a compressed stream')


class BackupLibraryTests(unittest.TestCase):
    def test_independent(self):
        files = {'a': b'old'}
        saved = snapshot(files)
        files['a'] = b'new'
        del files['a']
        self.assertEqual(restore_file(saved, 'a'), b'old')
    def test_missing(self):
        self.assertEqual(snapshot({}), {})
        with self.assertRaises(KeyError):
            restore_file({}, 'missing')
    def test_bad_contents(self):
        with self.assertRaises(TypeError):
            snapshot({'a': ['mutable']})
    def test_library_and_dependency(self):
        lib = {'double': lambda x: 2*x}
        self.assertEqual(library_call(lib, 'double', 4), 8)
        with self.assertRaises(KeyError):
            library_call(lib, 'missing', 4)


class TranslatorTests(unittest.TestCase):
    def test_cost_crossover(self):
        self.assertEqual(costs(12, 2, 5, 4), (20,20))
        self.assertEqual(costs(12, 2, 5, 5), (22,25))
    def test_no_runs(self):
        self.assertEqual(costs(12, 2, 5, 0), (0,0))
    def test_bad_costs(self):
        for args in [(-1,2,5,1), (1,2,5,-1), (1,2,5,True), (float('nan'),2,5,1)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                costs(*args)
    def test_both_modes(self):
        for mode in ('build', 'interpret'):
            self.assertEqual(run_toy(['SET 4','ADD 3','PRINT'], mode), ([7], None))
    def test_error_timing(self):
        lines = ['SET 4','PRINT','WRONG']
        self.assertEqual(run_toy(lines, 'build'), ([], 'line 3: expected SET integer, ADD integer or PRINT'))
        self.assertEqual(run_toy(lines), ([4], 'line 3: expected SET integer, ADD integer or PRINT'))
    def test_negative_and_whitespace(self):
        self.assertEqual(run_toy([' SET -2 ', 'ADD +5', 'PRINT']), ([3], None))
    def test_empty_and_initial(self):
        self.assertEqual(run_toy([]), ([], None))
        self.assertEqual(run_toy(['PRINT']), ([0], None))
    def test_bad_operand(self):
        self.assertEqual(run_toy(['SET x']), ([], 'line 1: operand must be an integer'))
        self.assertIsNotNone(run_toy(['PRINT 2'])[1])
    def test_unknown_mode(self):
        with self.assertRaises(ValueError):
            run_toy([], 'magic')


if __name__ == '__main__':
    unittest.main()
