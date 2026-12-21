# Before class — retrieval and prediction (20–25 minutes)
Original tasks, not official examination questions. Read reading.md through search, then the matching subsection before each later lesson. Attempt without running code.

1. Give the indices for [4,9,15,22]; predict linear searches for 15 and absent 10.
2. Why can binary search fail on unordered input? Give a concrete counterexample.
3. First bubble pass on [6,2,5,1]: give the resulting array and pass invariant.
4. Predict push A,push B,pop and enqueue A,enqueue B,dequeue.
5. Slots 0,1,2 store P,Q,R; choose head/links for logical order R,P,Q.
6. For f(0)=1,f(n)=n*f(n-1), trace f(3), including unfinished calls.
7. Bring one uncertainty about ADTs, sentinels or recursive calls. No video, login or account needed.

## Feedback after attempting
1. Indices 0..3. 15 returns 2; 10 returns -1 after four probes.
2. In [8,1,3], searching 8 using middle 1 wrongly discards the left half. Ordering justifies the elimination.
3. [2,5,1,6]; largest active value is fixed at the right edge.
4. Stack returns B (LIFO); queue A (FIFO).
5. head=2; links[2]=0,links[0]=1,links[1]=-1. Links identify locations, not payload labels.
6. Calls f(3),f(2),f(1),f(0); pending 3*,2*,1*. Returns 1,1,2,6 while unwinding.
7. Teacher sorts uncertainties into a short retrieval intervention. Uncertainty is diagnostic evidence, not failure.
