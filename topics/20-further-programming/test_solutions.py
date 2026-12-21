"""28 deterministic original tests; only temporary files are written."""
import tempfile
from pathlib import Path
import unittest
from solutions import (operand, total_nonnegative, Item, Kit, Basket, eligible,
    Record, validate, write_records, read_records, find_serial, find_sequential,
    safe_load, SLOT, create_random, slot_offset, put_random, get_random)


class ProgrammingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "records.dat"
        self.rows = [Record(1, 2, "Lens"), Record(3, 0, "Stand")]

    def test_01_immediate(self):
        self.assertEqual(operand("immediate", 4, [9]), 4)

    def test_02_direct(self):
        self.assertEqual(operand("direct", 1, [7, 8]), 8)

    def test_03_indirect(self):
        self.assertEqual(operand("indirect", 0, [2, 9, 6]), 6)

    def test_04_indexed(self):
        self.assertEqual(operand("indexed", 0, [4, 5, 6], ix=2), 6)

    def test_05_relative(self):
        self.assertEqual(operand("relative", -1, [4, 5, 6], pc=2), 5)

    def test_06_address_errors(self):
        for mode, arg in [("direct", -1), ("indirect", 0), ("direct", True)]:
            with self.assertRaises(IndexError):
                operand(mode, arg, [10])
        with self.assertRaises(ValueError):
            operand("other", 0, [])

    def test_07_procedural_total(self):
        self.assertEqual(total_nonnegative([0, 3, 4]), 7)
        self.assertEqual(total_nonnegative([]), 0)
        with self.assertRaises(ValueError):
            total_nonnegative([True])
        with self.assertRaises(ValueError):
            total_nonnegative([-1])

    def test_08_instance_state(self):
        a, b = Item("A", 2), Item("B", 5)
        a.set_days(3)
        self.assertEqual((a.get_days(), b.get_days()), (3, 5))
        self.assertEqual(a.get_code(), "A")

    def test_09_setter_preserves_state(self):
        a = Item("A", 2)
        with self.assertRaises(ValueError):
            a.set_days(0)
        self.assertEqual(a.get_days(), 2)

    def test_10_polymorphism(self):
        self.assertEqual([x.fee() for x in [Item("A", 2), Kit("B", 2)]], [4, 7])
        self.assertIsInstance(Kit("K", 1), Item)

    def test_11_aggregation(self):
        a = Item("A", 2)
        basket = Basket([a, Kit("B", 1)])
        self.assertEqual(basket.total_fee(), 9)
        a.set_days(3)
        self.assertEqual(basket.total_fee(), 11)
        self.assertEqual(Basket().total_fee(), 0)

    def test_12_class_validation(self):
        with self.assertRaises(TypeError):
            Basket([3])
        with self.assertRaises(ValueError):
            Item("", 1)

    def test_13_relation_join(self):
        self.assertEqual(eligible([("Uma", "art")], [("art", "brush")]), {("Uma", "brush")})

    def test_14_relation_failure(self):
        self.assertEqual(eligible([("Uma", "art")], [("music", "drum")]), set())
        self.assertEqual(eligible([], []), set())

    def test_15_multiple_relation_answers(self):
        answers = eligible([("Uma", "art"), ("Uma", "art"), ("Sol", "art")],
                           [("art", "brush"), ("art", "easel")])
        self.assertEqual(len(answers), 4)

    def test_16_serial_roundtrip(self):
        write_records(self.path, self.rows[::-1])
        self.assertEqual(read_records(self.path), self.rows[::-1])

    def test_17_append(self):
        write_records(self.path, self.rows[:1])
        write_records(self.path, self.rows[1:], append=True)
        self.assertEqual(read_records(self.path), self.rows)

    def test_18_write_truncates(self):
        write_records(self.path, self.rows)
        write_records(self.path, [])
        self.assertEqual(read_records(self.path), [])

    def test_19_record_validation(self):
        for r in [Record(0, 1, "A"), Record(1, -1, "A"), Record(1, 1, ""),
                  Record(1, 1, "too-long!"), Record(1, 1, "é"), Record(True, 1, "A")]:
            with self.assertRaises(ValueError):
                validate(r)

    def test_20_bad_csv(self):
        for text in ["1,2\n", "x,2,A\n", "1,-2,A\n"]:
            self.path.write_text(text, encoding="utf-8")
            with self.assertRaises(ValueError):
                read_records(self.path)

    def test_21_sequential(self):
        write_records(self.path, self.rows, sequential=True)
        self.assertEqual(read_records(self.path, sequential=True), self.rows)
        self.assertEqual(find_sequential(self.rows, 3), self.rows[1])
        self.assertIsNone(find_sequential(self.rows, 2))

    def test_22_sequential_rejects(self):
        for rows in [self.rows[::-1], self.rows[:1] * 2]:
            with self.assertRaises(ValueError):
                write_records(self.path, rows, sequential=True)
        with self.assertRaises(ValueError):
            write_records(self.path, [], append=True, sequential=True)
        write_records(self.path, self.rows[::-1])
        with self.assertRaises(ValueError):
            read_records(self.path, sequential=True)

    def test_23_serial_search(self):
        self.assertEqual(find_serial(self.rows[::-1], 1), self.rows[0])
        self.assertIsNone(find_serial(self.rows, 2))

    def test_24_safe_load(self):
        self.assertEqual(safe_load(self.path), ([], "FileNotFoundError"))
        self.path.write_text("broken", encoding="utf-8")
        self.assertEqual(safe_load(self.path), ([], "ValueError"))
        write_records(self.path, self.rows)
        self.assertEqual(safe_load(self.path), (self.rows, None))

    def test_25_random_offsets(self):
        self.assertEqual(SLOT.size, 16)
        self.assertEqual(slot_offset(3, 5), 32)
        create_random(self.path, 5)
        self.assertEqual(self.path.stat().st_size, 80)
        self.assertIsNone(get_random(self.path, 3))

    def test_26_random_update(self):
        create_random(self.path, 4)
        put_random(self.path, self.rows[1])
        put_random(self.path, self.rows[0])
        changed = Record(3, 8, "Tripod")
        put_random(self.path, changed)
        self.assertEqual(get_random(self.path, 3), changed)
        self.assertEqual(get_random(self.path, 1), self.rows[0])
        self.assertIsNone(get_random(self.path, 2))

    def test_27_random_bounds(self):
        create_random(self.path, 2)
        for key in [0, 3, -1, True]:
            with self.assertRaises(ValueError):
                get_random(self.path, key)
        with self.assertRaises(ValueError):
            create_random(self.path, 0)
        with self.assertRaises(ValueError):
            put_random(self.path, self.rows[1])

    def test_28_random_corruption(self):
        self.path.write_bytes(b"short")
        with self.assertRaises(ValueError):
            get_random(self.path, 1)
        self.path.write_bytes(SLOT.pack(2, 4, b"Wrong"))
        with self.assertRaises(ValueError):
            get_random(self.path, 1)
        self.path.write_bytes(SLOT.pack(0, 1, b""))
        with self.assertRaises(ValueError):
            get_random(self.path, 1)


if __name__ == "__main__":
    unittest.main()
