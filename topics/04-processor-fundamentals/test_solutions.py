"""Reference checks; run: python3 -m unittest discover -s . -v"""
import unittest
from solutions import fetch_trace, effective, assemble, run, shift, bit

class ProcessorTests(unittest.TestCase):
    def test_fetch(self):
        self.assertEqual(fetch_trace(9, {9: 77}), [('MAR',9),('MDR',77),('CIR',77),('PC',10)])
    def test_fetch_wrap(self):
        self.assertEqual(fetch_trace(255, {})[-1], ('PC',0))
    def test_fetch_invalid(self):
        with self.assertRaises(ValueError): fetch_trace(-1,{})
    def test_immediate_direct(self):
        self.assertEqual(effective('immediate',12,{}),12)
        self.assertEqual(effective('direct',12,{}),12)
    def test_indirect(self):
        self.assertEqual(effective('indirect',20,{20:90}),90)
    def test_index_relative(self):
        self.assertEqual(effective('indexed',20,{},ix=3),23)
        self.assertEqual(effective('relative',-3,{},next_pc=10),7)
    def test_invalid_address(self):
        with self.assertRaises(ValueError): effective('indexed',255,{},ix=1)
        with self.assertRaises(ValueError): effective('bad',0,{})
    def test_forward_labels(self):
        mem, symbols = assemble('LDD value\nEND\nvalue: 17')
        self.assertEqual(symbols, {'value':2})
        self.assertEqual(mem[0], ('LDD',2,False))
    def test_duplicate_label(self):
        with self.assertRaises(ValueError): assemble('x: END\nx: 0')
    def test_unknown_label(self):
        with self.assertRaises(ValueError): assemble('JMP missing')
    def test_operand_validation(self):
        for source in ('LDM 2', 'LDD #2', 'MOV ACC', 'INC 2', 'END #1', 'LDM #256', 'LDM IX'):
            with self.subTest(source=source):
                with self.assertRaises(ValueError): assemble(source)
    def test_loads(self):
        self.assertEqual(run('LDM #9\nEND')['ACC'],9)
        self.assertEqual(run('LDD x\nEND\nx: 12')['ACC'],12)
        self.assertEqual(run('LDI p\nEND\np: 3\nx: 19')['ACC'],19)
    def test_indexed(self):
        self.assertEqual(run('LDR #1\nLDX x\nEND\nx: 7\ny: 8')['ACC'],8)
    def test_move_inc_dec(self):
        result=run('LDM #4\nMOV IX\nINC IX\nDEC ACC\nEND')
        self.assertEqual((result['ACC'],result['IX']),(3,5))
    def test_store_arithmetic(self):
        result=run('LDM #250\nADD #9\nSTO x\nSUB #4\nEND\nx: 0')
        self.assertEqual(result['ACC'],255)
        self.assertEqual(result['memory'][5],3)
    def test_memory_arithmetic(self):
        self.assertEqual(run('LDM #10\nADD x\nSUB x\nEND\nx: 7')['ACC'],10)
    def test_compare_branch_equal(self):
        self.assertEqual(run('LDM #3\nCMP #3\nJPE yes\nLDM #9\nyes: END')['ACC'],3)
    def test_compare_branch_not_equal(self):
        self.assertEqual(run('LDM #3\nCMP #4\nJPN yes\nLDM #9\nyes: END')['ACC'],3)
    def test_compare_indirect(self):
        self.assertTrue(run('LDM #8\nCMI p\nEND\np: 4\nv: 8')['equal'])
        self.assertTrue(run('LDM #8\nCMP v\nEND\nv: 8')['equal'])
    def test_ascii(self):
        result=run('IN\nADD #1\nOUT\nEND','C')
        self.assertEqual(result['output'],'D')
        self.assertEqual(len(result['trace']),4)
    def test_safety(self):
        with self.assertRaises(RuntimeError): run('JMP 0',limit=4)
        with self.assertRaises(ValueError): run('IN\nEND')
        with self.assertRaises(ValueError): run('LDD 0\nEND')
    def test_bitwise_instructions(self):
        self.assertEqual(run('LDM B10101010\nAND &0F\nOR #64\nXOR #2\nEND')['ACC'],72)
        self.assertEqual(run('LDM #8\nLSL #2\nLSR #1\nEND')['ACC'],16)
        self.assertEqual(run('LDM #7\nAND m\nOR m\nXOR m\nEND\nm: 3')['ACC'],0)
    def test_logical_shifts(self):
        self.assertEqual(shift(0b10010110,1,'logical','left'),44)
        self.assertEqual(shift(0b10010110,1,'logical','right'),75)
        self.assertEqual(shift(255,8,'logical','right'),0)
    def test_arithmetic_shifts(self):
        self.assertEqual(shift(0b10010110,1,'arithmetic','right'),203)
        self.assertEqual(shift(0b10010110,1,'arithmetic','left'),44)
        self.assertEqual(shift(128,8,'arithmetic','right'),255)
    def test_cyclic_shifts(self):
        self.assertEqual(shift(0b10010110,1,'cyclic','left'),45)
        self.assertEqual(shift(0b10010110,1,'cyclic','right'),75)
        for value in range(256):
            self.assertEqual(shift(shift(value,3,'cyclic','left'),3,'cyclic','right'),value)
            self.assertEqual(shift(value,8,'cyclic','left'),value)
    def test_masks(self):
        self.assertTrue(bit(148,2,'test'))
        self.assertFalse(bit(148,1,'test'))
        self.assertEqual(bit(148,1,'set'),150)
        self.assertEqual(bit(148,2,'clear'),144)
        self.assertEqual(bit(148,7,'toggle'),20)
        for value in range(256):
            self.assertEqual(bit(bit(value,3,'set'),3,'clear'),bit(value,3,'clear'))
    def test_invalid_bits_shifts(self):
        for args in ((256,0,'test'),(0,8,'set'),(-1,1,'clear')):
            with self.assertRaises(ValueError): bit(*args)
        with self.assertRaises(ValueError): shift(5,-1,'logical','left')
        with self.assertRaises(ValueError): shift(5,1,'unknown','left')

if __name__ == '__main__': unittest.main()
  
