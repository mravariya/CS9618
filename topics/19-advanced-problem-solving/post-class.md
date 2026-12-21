# After class — transfer (30–40 minutes)
Attempt independently, then use feedback and record a correction. Original questions, not a copied paper.

1. Trace binary search for 16 in [2,6,10,14,18,22] until failure, inclusive bounds.
2. Compare early-exit bubble and insertion on [1,2,4,3,5], with pass/prefix states and key comparisons. Explain copy space.
3. Capacity-3 circular queue: enqueue X,Y,Z; dequeue twice; enqueue W,V. Give physical/logical order,front,count.
4. Capacity-4 list: insert 4,8,12; delete 12; insert 20. Give values,links,head,free.
5. Insert 5,10,15,20 into a BST. Explain why binary does not mean logarithmic; improve the insertion order.
6. Does a list-backed dictionary guarantee O(1) lookup? Give a graph scenario needing direction AND weight, without code.
7. Write/trace an index-based recursive sum on [2,3], identifying pending work and return destinations.
8. Choose recursion or iteration for a million-item flat list. Explain why the choice may differ for a modest-depth tree.

## Feedback
1. (low,high,mid,value): (0,5,2,10),(3,5,4,18),(3,3,3,14); then low=4,high=3 -> -1 without another access.
2. Bubble: first pass [1,2,3,4,5], second unchanged and stops, comparisons 4+3=7. Insertion whole states after keys 2,4,3,5: [1,2,4,3,5],same,[1,2,3,4,5],same; counts 1+1+2+1=5. Copied wrappers O(n) storage; in-place cores O(1) auxiliary.
3. Removed X,Y. Physical [W,V,Z],front=2,count=3; logical Z,W,V.
4. values=[4,8,20,None],links=[-1,0,1,-1],head=2,free=3. Freed slot 2 was reused; live order 20,8,4.
5. A right-only chain, height 3 edges; worst O(n). Order 10,5,15,20 gives height 2 (equivalent justified orders accepted).
6. No: pair scanning O(n); the ADT contract does not specify representation cost. Directed weighted road edges represent one-way travel and travel time.
7. sum(0) waits for 2+sum(1); sum(1) waits for 3+sum(2); base returns 0, then returns 3,5. Each frame preserves index and continuation; O(n) recursive stack versus iterative O(1) auxiliary.
8. Iteration avoids excessive depth/frame overhead on a long flat sequence. Recursion can mirror subtrees clearly, but still requires depth/memory analysis; Python has finite recursion depth.

Record secure / needs tracing / needs implementation for each strand. Redo one missed question with changed data, not a copied answer. Use quiz.md before the original assessment; public answers are not secure examination material.
