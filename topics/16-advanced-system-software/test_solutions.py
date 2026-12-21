"""Original Topic 16 reference tests. Run locally without network access."""
import unittest
from itertools import product
from solutions import schedule, metrics, page_address, segment_address, replace_pages, tokens, valid_name, rpn

class SoftwareTests(unittest.TestCase):
    jobs = [('A', 0, 5), ('B', 1, 2), ('C', 2, 1)]

    def test_01_fcfs(self):
        self.assertEqual(schedule(self.jobs), [('A',0,5),('B',5,7),('C',7,8)])
    def test_02_sjf(self):
        self.assertEqual(schedule(self.jobs,'SJF'), [('A',0,5),('C',5,6),('B',6,8)])
    def test_03_srt(self):
        self.assertEqual(schedule(self.jobs,'SRT'), [('A',0,1),('B',1,3),('C',3,4),('A',4,8)])
    def test_04_round_robin(self):
        self.assertEqual(schedule(self.jobs,'RR',2), [('A',0,2),('B',2,4),('C',4,5),('A',5,7),('A',7,8)])
    def test_05_idle(self):
        self.assertEqual(schedule([('X',3,1)]), [('IDLE',0,3),('X',3,4)])
    def test_06_ties(self):
        for p in ('FCFS','SJF','SRT','RR'):
            self.assertEqual(schedule([('Z',0,1),('A',0,1)],p), [('Z',0,1),('A',1,2)])
    def test_07_metrics(self):
        self.assertEqual(metrics(self.jobs,schedule(self.jobs))['B'], {'completion':7,'turnaround':6,'waiting':4})
    def test_08_empty(self):
        self.assertEqual(schedule([]), [])
        self.assertEqual(metrics([],[]), {})
    def test_09_reject_jobs(self):
        for js in ([('A',-1,2)],[('A',0,0)],[('A',0,1),('A',1,2)],[('IDLE',0,1)]):
            with self.assertRaises(ValueError): schedule(js)
    def test_10_policy_quantum(self):
        with self.assertRaises(ValueError): schedule(self.jobs,'BAD')
        with self.assertRaises(ValueError): schedule(self.jobs,'RR',0)
    def test_11_conservation(self):
        for bursts in product(range(1,4),repeat=3):
            js = [(str(i),i,b) for i,b in enumerate(bursts)]
            for p in ('FCFS','SJF','SRT','RR'):
                trace = schedule(js,p)
                for name,arrival,burst in js:
                    self.assertEqual(sum(end-start for n,start,end in trace if n==name), burst)
                    self.assertTrue(all(start>=arrival for n,start,end in trace if n==name))
                self.assertTrue(all(trace[i][2]==trace[i+1][1] for i in range(len(trace)-1)))
    def test_12_page_mapping(self):
        self.assertEqual(page_address(900,256,{3:7}),1924)
    def test_13_page_edges(self):
        self.assertEqual(page_address(0,256,{0:4}),1024)
        self.assertEqual(page_address(255,256,{0:4}),1279)
    def test_14_fault(self):
        with self.assertRaises(LookupError): page_address(256,256,{1:None})
    def test_15_bad_page(self):
        for a,size,tab in [(-1,256,{}),(1,0,{}),(512,256,{0:1}),(0,256,{0:-1})]:
            with self.assertRaises(ValueError): page_address(a,size,tab)
    def test_16_segment(self):
        self.assertEqual(segment_address(2,140,{2:(4000,600)}),4140)
        self.assertEqual(segment_address(2,599,{2:(4000,600)}),4599)
    def test_17_segment_bounds(self):
        for seg,off in [(2,600),(2,-1),(3,0)]:
            with self.assertRaises(ValueError): segment_address(seg,off,{2:(4000,600)})
    def test_18_fifo(self):
        faults,log=replace_pages([1,2,3,1,4],3)
        self.assertEqual(faults,4)
        self.assertEqual(log[-1],(4,False,(2,3,4)))
    def test_19_lru(self):
        faults,log=replace_pages([1,2,3,1,4],3,'LRU')
        self.assertEqual((faults,log[-1]),(4,(4,False,(3,1,4))))
    def test_20_hits_and_thrashing(self):
        self.assertEqual(replace_pages([1,1,1],1)[0],1)
        self.assertEqual(replace_pages([1,2,1,2,1,2],1)[0],6)
        self.assertEqual(replace_pages([],2),(0,[]))
    def test_21_bad_replacement(self):
        for refs,frames,p in [([],0,'FIFO'),([],2,'BAD'),([-1],2,'LRU')]:
            with self.assertRaises(ValueError): replace_pages(refs,frames,p)
    def test_22_lexemes(self):
        self.assertEqual(tokens('total := count + 12'),['total',':=','count','+','12'])
        self.assertEqual(tokens(' (8-3)*2 '),['(','8','-','3',')','*','2'])
    def test_23_lexical_not_syntax(self):
        self.assertEqual(tokens('7 + * 2'),['7','+','*','2'])
        with self.assertRaises(ValueError): tokens('A @ 2')
    def test_24_grammar(self):
        for length in range(5):
            for chars in product('AB01_',repeat=length):
                name=''.join(chars)
                expected=bool(name) and name[0] in 'AB' and all(c in 'AB01' for c in name)
                self.assertEqual(valid_name(name),expected)
    def test_25_rpn_arithmetic(self):
        for expression,value in [('7 2 + 3 *',27),('7 2 3 * +',13),('8 3 - 2 *',10),('-2 3 *',-6)]:
            self.assertEqual(rpn(expression),value)
    def test_26_operand_order(self):
        self.assertEqual(rpn('9 3 /'),3)
        self.assertEqual(rpn('3 9 -'),-6)
    def test_27_rpn_malformed(self):
        for expression in ('','2 +','2 3','cat','2 3 ^'):
            with self.assertRaises(ValueError): rpn(expression)
    def test_28_zero_division(self):
        with self.assertRaises(ZeroDivisionError): rpn('9 0 /')

if __name__ == '__main__':
    unittest.main()
  
