"""28 original test methods; finite contracts, not physical verification."""
import unittest
from itertools import product
from solutions import (pipeline_cycles, pipeline_grid, flynn, chunk_sums,
    admit_guests, half_adder, full_adder, truth_rows, equivalent, kmap3,
    sr_next, jk_next)

class HardwareTests(unittest.TestCase):
    def test_01_pipeline_empty(self):
        self.assertEqual(pipeline_cycles(0, 3), 0)
        self.assertEqual(pipeline_grid(0, 3), [])

    def test_02_pipeline_single(self):
        self.assertEqual(pipeline_cycles(1, 3), 3)
        self.assertEqual(pipeline_grid(1, 3), [[1, 2, 3]])

    def test_03_pipeline_batch(self):
        self.assertEqual(pipeline_cycles(4, 3), 6)
        self.assertEqual(pipeline_cycles(10, 1), 10)

    def test_04_pipeline_grid(self):
        self.assertEqual(pipeline_grid(2, 3), [[1,2,3,0],[0,1,2,3]])
        self.assertEqual(pipeline_grid(4, 3)[-1], [0,0,0,1,2,3])

    def test_05_pipeline_invalid(self):
        for args in [(-1,3),(1,0),(True,3),(1,2.0),("2",3)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                pipeline_cycles(*args)
        for args in [(101,3),(2,21)]:
            with self.assertRaises(ValueError):
                pipeline_grid(*args)

    def test_06_flynn_single(self):
        self.assertEqual(flynn(1,1), "SISD")
        self.assertEqual(flynn(1,8), "SIMD")

    def test_07_flynn_multiple(self):
        self.assertEqual(flynn(3,1), "MISD")
        self.assertEqual(flynn(8,16), "MIMD")

    def test_08_flynn_invalid(self):
        for args in [(0,1),(1,-2),(1,True),(2.5,4)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                flynn(*args)

    def test_09_partition(self):
        self.assertEqual(chunk_sums([3,7,2,8],2), [5,15])
        self.assertEqual(sum(chunk_sums(range(11),3)), sum(range(11)))

    def test_10_partition_empty(self):
        self.assertEqual(chunk_sums([],3), [0,0,0])
        self.assertEqual(chunk_sums([4],3), [4,0,0])

    def test_11_partition_signed(self):
        self.assertEqual(chunk_sums([-3,5,-2],2), [-5,5])
        self.assertEqual(chunk_sums([4,8],1), [12])

    def test_12_partition_invalid(self):
        for data, workers in [([1],0),([1],101),([True],2),([1.0],2)]:
            with self.subTest(workers=workers), self.assertRaises(ValueError):
                chunk_sums(data, workers)

    def test_13_vm_exact_fit(self):
        self.assertEqual(admit_guests(16384,4096,[4096]*3),([True]*3,0))

    def test_14_vm_reject_continue(self):
        self.assertEqual(admit_guests(100,20,[90,50,30,1]),
                         ([False,True,True,False],0))

    def test_15_vm_empty_and_reserve(self):
        self.assertEqual(admit_guests(10,10,[]),([],0))
        self.assertEqual(admit_guests(10,10,[1]),([False],0))

    def test_16_vm_invalid(self):
        for args in [(0,0,[]),(10,11,[]),(10,-1,[]),(10,0,[0]),
                     (10,0,[True]),(10,0,[1.0])]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                admit_guests(*args)

    def test_17_half_all(self):
        expected = [(0,0),(1,0),(1,0),(0,1)]
        self.assertEqual([half_adder(*p) for p in product((0,1),repeat=2)], expected)

    def test_18_full_all(self):
        for a,b,c in product((0,1),repeat=3):
            s, carry = full_adder(a,b,c)
            self.assertEqual(2*carry+s,a+b+c)
            self.assertIn(s,(0,1)); self.assertIn(carry,(0,1))

    def test_19_adder_invalid(self):
        for args in [(2,0),(-1,0),(True,1),(0,"1")]:
            with self.assertRaises(ValueError):
                half_adder(*args)
        with self.assertRaises(ValueError):
            full_adder(1,0,2)

    def test_20_truth_order(self):
        self.assertEqual(truth_rows(lambda a,b:a & b,2),
            [((0,0),0),((0,1),0),((1,0),0),((1,1),1)])
        self.assertEqual(len(truth_rows(lambda a,b,c,d:a,4)),16)

    def test_21_equivalence(self):
        self.assertTrue(equivalent(lambda a,b:1-(a|b),lambda a,b:(1-a)&(1-b),2))
        self.assertTrue(equivalent(lambda a,b,c:(a&b)|(a&(1-b))|(b&c),
                                   lambda a,b,c:a|(b&c),3))
        self.assertFalse(equivalent(lambda a,b:a^b,lambda a,b:a|b,2))

    def test_22_truth_invalid(self):
        for n in (0,5,True,2.0):
            with self.assertRaises(ValueError):
                truth_rows(lambda *args:0,n)
        with self.assertRaises(ValueError):
            truth_rows(lambda a:2,1)

    def test_23_kmap_placement(self):
        self.assertEqual(kmap3([1,3,4,5,6,7]),[[0,1,1,0],[1,1,1,1]])
        self.assertEqual(kmap3([0,2]),[[1,0,0,1],[0,0,0,0]])

    def test_24_kmap_boundaries(self):
        self.assertEqual(kmap3([]),[[0]*4,[0]*4])
        self.assertEqual(kmap3(range(8)),[[1]*4,[1]*4])
        for terms in [[8],[-1],[1,1],[True],[1.0]]:
            with self.assertRaises(ValueError):
                kmap3(terms)

    def test_25_sr_valid_rows(self):
        for q in (0,1):
            self.assertEqual(sr_next(q,0,0),q)
            self.assertEqual(sr_next(q,1,0),1)
            self.assertEqual(sr_next(q,0,1),0)

    def test_26_sr_inactive_and_invalid(self):
        self.assertEqual(sr_next(1,1,1,False),1)
        for args in [(0,1,1),(2,0,0),(0,0,True),(0,0,0,1)]:
            with self.assertRaises(ValueError):
                sr_next(*args)

    def test_27_jk_all(self):
        for q in (0,1):
            self.assertEqual([jk_next(q,j,k) for j,k in product((0,1),repeat=2)],
                             [q,0,1,1-q])
            for j,k in product((0,1),repeat=2):
                self.assertEqual(jk_next(q,j,k,False),q)

    def test_28_jk_trace_and_invalid(self):
        q=0; trace=[]
        for _ in range(3):
            q=jk_next(q,1,1); trace.append(q)
        self.assertEqual(trace,[1,0,1])
        for args in [(0,2,0),(True,0,0),(0,0,0,1)]:
            with self.assertRaises(ValueError):
                jk_next(*args)

if __name__ == "__main__":
    unittest.main()
