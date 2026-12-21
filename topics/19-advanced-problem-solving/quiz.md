# Twenty formative checks — original questions
One point per check for diagnostic use, not an official grade. Attempt before feedback. §19.1: 1–15; §19.2: 16–20.

1. Linear search [6,2,6] for 6: first-match index?
2. Give two preconditions behind ordinary O(log n) array binary search.
3. Why set low=mid+1, not low=mid, with inclusive bounds?
4. Maximum middle probes for 31 and 63 items?
5. First left-to-right bubble pass on [8,3,6,1]?
6. Why does a no-swap pass justify stopping?
7. After inserting the third item of [8,3,6,1], give the entire array.
8. Best/worst time of early-exit bubble and insertion, with input orders?
9. Is our copied sort interface O(1) extra space? Explain.
10. Next-free top=2: which index does the next pop read?
11. Queue capacity 4,front=3,count=2: enqueue index? Full or not?
12. head=2,links=[-1,0,1]: index traversal order?
13. Which link bypasses an interior deleted node? Why recycle its slot?
14. Must a dictionary hash? Give an alternative and lookup cost.
15. Contrast binary tree/BST; must BST search be logarithmic? Give one graph use too.
16. State two essentials beyond merely writing a self-call.
17. Trace factorial(2), calls AND returned values.
18. What state must distinct active recursive calls preserve?
19. Compare iterative/no-slice recursive binary auxiliary space.
20. Give a beneficial recursion use and one Python limitation.

## Feedback and reteaching
1. 0; first match, not every match.
2. Ascending order with compatible comparisons, and constant-time indexed access for the standard time bound. Duplicates are allowed with any-match policy.
3. Excludes the tested midpoint and guarantees progress; retaining it can loop on a small interval.
4. 5 and 6 probes. Separate equality/order tests are not the same counting unit.
5. [3,6,1,8]; largest active value reaches the end.
6. All active adjacent pairs are ordered; the suffix was already fixed.
7. [3,6,8,1]; untouched suffix is not sorted yet.
8. Both best O(n) sorted, worst O(n²) reverse for THESE variants; early-exit qualification matters.
9. No: full copy O(n). In-place cores use O(1) auxiliary storage.
10. Decrement to 1, then read data[1]. Do not mix pointer conventions.
11. (3+2) MOD 4=1; not full, count<capacity.
12. 2,1,0. Follow links, not physical order.
13. links[previous]=links[current]; returning current to the free chain allows later allocation.
14. No. Unique-key/value pair list gives O(n) lookup. ADT behaviour does not promise a representation cost.
15. BST adds a subtree ordering invariant; skew shape can give O(n). A directed weighted road graph models one-way/time costs, no graph code required.
16. Reachable base case and progress toward it on valid inputs; domain restrictions matter too.
17. Calls f(2),f(1),f(0); returns 1,1,2.
18. Own parameters/locals, return continuation/address and necessary saved state, normally activation records on a runtime stack.
19. Iterative O(1); recursive O(log n) worst stack depth with bounds, not copied slices.
20. Tree traversal mirrors subtrees; finite depth/frame memory/overhead can favour iteration. Recursion is not always faster.

Use checks across lessons, not only at the end. Change data for transfer after a correct answer; redraw bounds/pointers/frames with the teacher after repeated errors. Public feedback is not secure assessment.
