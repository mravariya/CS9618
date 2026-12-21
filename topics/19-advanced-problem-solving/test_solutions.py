"""28 original reference test methods; public feedback, not exhaustive proof."""
import unittest
from solutions import (linear_search,binary_search,bubble_sort,insertion_sort,
    Stack,Queue,LinkedList,PairMap,BinaryTree,factorial,recursive_sum,recursive_binary)
class AlgorithmTests(unittest.TestCase):
    def test_01_linear_empty(self):
        self.assertEqual(linear_search([],4),-1)
    def test_02_linear_first(self):
        self.assertEqual(linear_search([8,3,8],8),0)
    def test_03_linear_absent(self):
        self.assertEqual(linear_search([8,3,1],7),-1)
    def test_04_binary_empty(self):
        self.assertEqual(binary_search([],1),-1)
    def test_05_binary_edges(self):
        for v,i in [(2,0),(17,4),(8,2)]:
            self.assertEqual(binary_search([2,5,8,12,17],v),i)
    def test_06_binary_absent_duplicates(self):
        self.assertEqual(binary_search([1,3,3,7],4),-1)
        self.assertIn(binary_search([1,3,3,7],3),[1,2])
    def test_07_bubble_empty_single(self):
        self.assertEqual(bubble_sort([]),([],0))
        self.assertEqual(bubble_sort([2]),([2],0))
    def test_08_bubble_reverse(self):
        self.assertEqual(bubble_sort([4,3,2,1]),([1,2,3,4],6))
    def test_09_bubble_sorted_copy(self):
        a=[1,2,2,4]; self.assertEqual(bubble_sort(a),([1,2,2,4],3))
        self.assertEqual(a,[1,2,2,4])
    def test_10_insertion_empty_single(self):
        self.assertEqual(insertion_sort([]),([],0))
        self.assertEqual(insertion_sort([2]),([2],0))
    def test_11_insertion_reverse(self):
        self.assertEqual(insertion_sort([4,3,2,1]),([1,2,3,4],6))
    def test_12_insertion_sorted_copy(self):
        a=[1,2,2,4]; self.assertEqual(insertion_sort(a),([1,2,2,4],3))
        self.assertEqual(a,[1,2,2,4])
    def test_13_sorts_mixed(self):
        for a in [[7,-2,7,0],[9,1,8,3,2],[0]*5]:
            for f in (bubble_sort,insertion_sort): self.assertEqual(f(a)[0],sorted(a))
    def test_14_capacities(self):
        for cls in (Stack,Queue,LinkedList):
            for n in (0,-1,1.5,True):
                with self.assertRaises(ValueError): cls(n)
    def test_15_stack_lifo(self):
        s=Stack(2); s.push(6); s.push(9)
        self.assertEqual([s.pop(),s.pop()],[9,6]); self.assertEqual(s.top,0)
    def test_16_stack_errors(self):
        s=Stack(1)
        with self.assertRaises(IndexError): s.pop()
        s.push(None)
        with self.assertRaises(OverflowError): s.push(2)
        self.assertIsNone(s.pop())
    def test_17_queue_wrap(self):
        q=Queue(3)
        for v in [4,5,6]: q.enqueue(v)
        self.assertEqual(q.dequeue(),4); q.enqueue(7)
        self.assertEqual(q.data,[7,5,6])
        self.assertEqual([q.dequeue(),q.dequeue(),q.dequeue()],[5,6,7])
    def test_18_queue_errors_reuse(self):
        q=Queue(1)
        with self.assertRaises(IndexError): q.dequeue()
        q.enqueue(None)
        with self.assertRaises(OverflowError): q.enqueue(1)
        self.assertIsNone(q.dequeue()); q.enqueue(8); self.assertEqual(q.dequeue(),8)
    def test_19_list_find(self):
        a=LinkedList(4)
        for v in [9,2,7]: a.insert(v)
        self.assertEqual(a.to_list(),[7,2,9]); self.assertEqual(a.find(2),1)
        self.assertEqual(a.find(99),-1)
    def test_20_list_delete(self):
        a=LinkedList(4)
        for v in [1,2,3]: a.insert(v)
        self.assertTrue(a.delete(2)); self.assertEqual(a.to_list(),[3,1])
        self.assertTrue(a.delete(3)); self.assertTrue(a.delete(1))
        self.assertEqual(a.head,-1); self.assertFalse(a.delete(9))
    def test_21_list_recycle(self):
        a=LinkedList(2); a.insert(6); a.insert(6)
        with self.assertRaises(OverflowError): a.insert(1)
        old=a.head; self.assertTrue(a.delete(6)); a.insert(8)
        self.assertEqual(a.head,old); self.assertEqual(a.to_list(),[8,6])
    def test_22_pairmap(self):
        d=PairMap(); d.put('R',3); d.put('S',4); d.put('R',7)
        self.assertEqual(d.get('R'),7); self.assertEqual(len(d.pairs),2)
        with self.assertRaises(KeyError): d.get('T')
    def test_23_tree_empty_duplicate(self):
        b=BinaryTree(); self.assertFalse(b.contains(4)); self.assertEqual(b.inorder(),[])
        self.assertTrue(b.insert(4)); self.assertFalse(b.insert(4))
        self.assertEqual(b.inorder(),[4])
    def test_24_tree_shape(self):
        b=BinaryTree()
        for v in [24,11,38,6,17,31]: b.insert(v)
        self.assertEqual(b.root.left.right.key,17); self.assertTrue(b.contains(31))
        self.assertFalse(b.contains(30)); self.assertEqual(b.inorder(),[6,11,17,24,31,38])
    def test_25_factorial(self):
        self.assertEqual([factorial(n) for n in range(6)],[1,1,2,6,24,120])
    def test_26_factorial_invalid(self):
        for n in (-1,1.5,True):
            with self.assertRaises(ValueError): factorial(n)
    def test_27_recursive_sum(self):
        self.assertEqual(recursive_sum([]),0); self.assertEqual(recursive_sum([5,-2,4]),7)
        self.assertEqual(recursive_sum([5,-2,4],1),2)
        with self.assertRaises(ValueError): recursive_sum([1],2)
    def test_28_recursive_binary(self):
        for a in ([],[2],[1,3,5,8,12]):
            for target in range(14):
                i=recursive_binary(a,target); self.assertEqual(i==-1,target not in a)
                if i!=-1: self.assertEqual(a[i],target)
if __name__=='__main__': unittest.main()
