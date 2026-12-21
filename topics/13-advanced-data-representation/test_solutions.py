"""28 original test methods; selected contracts, not proof of every program path."""
import unittest
from fractions import Fraction as F
from solutions import (State, Tool, shared_tags, dereference, serial_find,
                       sequential_insert, make_index, indexed_find,
                       remainder_address, folded_address, RandomStore,
                       signed, decode, normalise, encode_positive, pair_value)


class RepresentationTests(unittest.TestCase):
    def test_01_enum(self):
        self.assertEqual(Tool(1, 'Clamp').state, State.AVAILABLE)
        self.assertNotEqual(State.AVAILABLE, 1)

    def test_02_record_validation(self):
        for args in [(-1, 'Clamp'), (True, 'Clamp'), (1, ''), (1, 'Clamp', 'ready')]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                Tool(*args)

    def test_03_set(self):
        left = ['cut', 'cut', 'grip']
        self.assertEqual(shared_tags(left, ['cut', 'hold']), {'cut'})
        self.assertEqual(left, ['cut', 'cut', 'grip'])

    def test_04_pointer(self):
        cell = Tool(7, 'Vice')
        self.assertIs(dereference([cell], 0), cell)
        for p in [-1, 1, None, True]:
            with self.subTest(p=p), self.assertRaises(ValueError):
                dereference([cell], p)

    def test_05_serial(self):
        rows = [Tool(8, 'A'), Tool(2, 'B')]
        self.assertEqual(serial_find(rows, 2), rows[1])
        self.assertIsNone(serial_find(rows, 9))
        self.assertIsNone(serial_find([], 2))

    def test_06_ordered_insert(self):
        rows = [Tool(2, 'A'), Tool(8, 'B')]
        self.assertEqual([x.key for x in sequential_insert(rows, Tool(5, 'C'))], [2, 5, 8])
        self.assertEqual([x.key for x in rows], [2, 8])

    def test_07_insert_edges(self):
        rows = sequential_insert([], Tool(5, 'A'))
        rows = sequential_insert(rows, Tool(1, 'B'))
        rows = sequential_insert(rows, Tool(9, 'C'))
        self.assertEqual([r.key for r in rows], [1, 5, 9])

    def test_08_insert_rejections(self):
        with self.assertRaises(ValueError):
            sequential_insert([Tool(2, 'A')], Tool(2, 'B'))
        with self.assertRaises(ValueError):
            sequential_insert([Tool(8, 'A'), Tool(1, 'B')], Tool(4, 'C'))

    def test_09_index(self):
        rows = [Tool(2, 'A'), Tool(8, 'B')]
        index = make_index(rows)
        self.assertEqual(index, {2: 0, 8: 1})
        self.assertEqual(indexed_find(rows, index, 8), rows[1])
        self.assertIsNone(indexed_find(rows, index, 7))

    def test_10_index_integrity(self):
        with self.assertRaises(ValueError):
            make_index([Tool(2, 'A'), Tool(2, 'B')])
        with self.assertRaises(ValueError):
            indexed_find([Tool(1, 'A'), Tool(2, 'B')], {2: 0}, 2)

    def test_11_remainder(self):
        self.assertEqual(remainder_address(18, 7), 4)
        self.assertEqual(remainder_address(25, 7), 4)
        self.assertEqual(remainder_address(0, 7), 0)

    def test_12_fold(self):
        self.assertEqual(folded_address(123456, 7), 4)
        self.assertEqual(folded_address(0, 7), 0)
        self.assertEqual(folded_address(345, 7), 6)

    def test_13_hash_contracts(self):
        for fun in [remainder_address, folded_address]:
            for key, size in [(-1, 7), (1, 0), (True, 7), (1, 2.5)]:
                with self.subTest(fun=fun.__name__, key=key, size=size), self.assertRaises(ValueError):
                    fun(key, size)

    def test_14_collision_read(self):
        store = RandomStore(7)
        self.assertEqual(store.put(Tool(18, 'A')), 4)
        self.assertEqual(store.put(Tool(25, 'B')), 5)
        self.assertEqual(store.get(25).label, 'B')
        self.assertIsNone(store.get(32))

    def test_15_wrap(self):
        store = RandomStore(7)
        self.assertEqual(store.put(Tool(6, 'A')), 6)
        self.assertEqual(store.put(Tool(13, 'B')), 0)
        self.assertEqual(store.get(13).label, 'B')

    def test_16_update(self):
        store = RandomStore(2)
        store.put(Tool(0, 'A'))
        store.put(Tool(2, 'B'))
        self.assertEqual(store.put(Tool(2, 'New')), 1)
        self.assertEqual(store.get(2).label, 'New')

    def test_17_full_and_missing(self):
        store = RandomStore(1)
        store.put(Tool(1, 'A'))
        with self.assertRaises(OverflowError):
            store.put(Tool(2, 'B'))
        self.assertIsNone(store.get(2))

    def test_18_alternative_rule(self):
        store = RandomStore(7, folded_address)
        self.assertEqual(store.put(Tool(123456, 'A')), 4)
        self.assertEqual(store.get(123456).label, 'A')
        with self.assertRaises(ValueError):
            RandomStore(0)
        with self.assertRaises(ValueError):
            RandomStore(7, lambda k, s: 7).get(1)

    def test_19_signed(self):
        self.assertEqual(signed('10011'), -13)
        self.assertEqual(signed('01101'), 13)
        self.assertEqual(signed('1000'), -8)
        for bad in ['', '1', '1020', 10]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                signed(bad)

    def test_20_decode(self):
        self.assertEqual(decode('01101', '0011'), F(13, 2))
        self.assertEqual(decode('10011', '0011'), F(-13, 2))
        self.assertEqual(decode('01100', '1110'), F(3, 16))

    def test_21_normalise_positive(self):
        self.assertEqual(normalise(6, 4), (12, 3))
        self.assertEqual(pair_value(6, 4), pair_value(12, 3))

    def test_22_normalise_negative(self):
        self.assertEqual(normalise(-4, 5), (-16, 3))
        self.assertEqual(normalise(-8, 0), (-16, -1))
        self.assertEqual(normalise(-13, 3), (-13, 3))

    def test_23_zero_and_limits(self):
        self.assertEqual(normalise(0, 7), (0, 0))
        with self.assertRaises(ArithmeticError):
            normalise(1, -8)
        for args in [(16, 0), (8, 8), (True, 0), (8, 0, 2, 4)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                normalise(*args)

    def test_24_exact_encode(self):
        self.assertEqual(encode_positive(F(13, 2)), (13, 3))
        self.assertEqual(encode_positive(0), (0, 0))
        self.assertEqual(encode_positive(F(1, 512)), (8, -8))
        self.assertEqual(encode_positive(120), (15, 7))

    def test_25_round_ties(self):
        self.assertEqual(encode_positive(F(1, 10)), (13, -3))
        self.assertEqual(encode_positive(F(25, 32)), (12, 0))
        self.assertEqual(encode_positive(F(27, 32)), (14, 0))
        self.assertEqual(encode_positive(F(31, 32)), (8, 1))

    def test_26_range_errors(self):
        with self.assertRaises(ArithmeticError):
            encode_positive(F(1, 1024))
        with self.assertRaises(OverflowError):
            encode_positive(121)
        for x in [-1, 0.1, True]:
            with self.subTest(x=x), self.assertRaises(ValueError):
                encode_positive(x)

    def test_27_quantisation_error(self):
        n, e = encode_positive(F(1, 10))
        self.assertEqual(pair_value(n, e) - F(1, 10), F(1, 640))
        n2, e2 = encode_positive(F(1, 10), 7, 4)
        self.assertLess(abs(pair_value(n2, e2, 7) - F(1, 10)), F(1, 640))

    def test_28_positive_round_trip(self):
        for e in [-8, -1, 0, 7]:
            for n in range(8, 16):
                with self.subTest(n=n, e=e):
                    self.assertEqual(encode_positive(pair_value(n, e)), (n, e))


if __name__ == '__main__':
    unittest.main()
