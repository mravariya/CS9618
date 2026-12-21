# Original marking guidance — Topic 19 (40 marks)
Independent suggested classroom guidance, NOT an official Cambridge mark scheme. Accept equivalent correct code and consistent conventions. No negative marking; avoid penalising one carried-forward error repeatedly when later mechanics are sound. Require working when asked. Public guidance is not a secure examination.

## Q1 [4]
(a) Linear [1], works directly on unsorted input without preprocessing/sorting cost [1]. (b) Sorted order justifies discarding a half [1]; constant-time indexed/middle access underlies the ordinary time bound [1].

## Q2 [6]
(a) Rows (0,5,2,10),(3,5,4,18),(3,3,3,14): first row [1], remaining two [1]; final low=4,high=3,result=-1 with no further indexing [1]. (b) Initialise low=0,high=n-1 with low<=high loop and midpoint [1]; equality returns mid, branches update low=mid+1 or high=mid-1 correctly [1]; failure returns -1 outside loop [1]. Accept an equivalent consistently implemented half-open scheme for code, with valid termination.

## Q3 [6]
(a) [2,7,5,1], [2,5,7,1], [1,2,5,7], one per correct insertion [3]. (b) Best O(n) sorted with no-swap early exit [1]; worst O(n²), e.g. reverse [1]. (c) Complete copied wrapper needs O(n) extra storage unlike O(1) auxiliary in-place core [1]; output-accounting conventions must be explicit.

## Q4 [6]
(a) Full check top==capacity before mutation [1]; push writes data[top] then increments [1]; pop checks top==0, decrements then returns data[top], with defined error handling [1]. (b) Removed A and logical B,C,D [1]; physical [D,B,C],front=1,count=3 [1]; next free rear=(front+count) MOD capacity using pre-enqueue state [1]. Accept alternative consistent pointer models if correctly related to requested state.

## Q5 [6]
(a) Values 7,2,9 [1], index path 2,1,0 [1]. (b) links=[-1,3,0,-1],head=2,free=1 [1]; bypass links[2]=0 then attach released node 1 before old free node 3 [1]. (c) Check free==-1, save node=free and advance free=links[node] [1]; store value, link node to OLD head, update head [1]. Do not accept losing the old live/free chain.

## Q6 [4]
(a) Root 24; left 11 with children 6/17; right 38 with left 31 [1]; search path 24,38,31 [1]. (b) Increasing insertions create a one-sided chain, height n-1, worst O(n) comparisons [1]. (c) List of unique-key/value pairs scanned in O(n), or a correctly described tree dictionary with qualified height-dependent lookup [1]. Not 'dictionary always O(1)'.

## Q7 [4]
(a) Calls 3,2,1,0 with pending multiplications [1]; return values 1,1,2,6 on unwinding [1]. (b) Runtime stack holds a distinct activation record per active call, preserving return continuation and parameters/locals as needed [1]. (c) O(n) recursive stack versus O(1) auxiliary iterative accumulator in a unit-size arithmetic classroom model [1]. No claim Python guarantees tail-call elimination or compiler evaluates the calls at compile time.

## Q8 [4]
(a) Directed edges for one-way permission and weights for travel time [1]; vertices/edges encode arbitrary connectivity/alternative routes unlike a flat sequence [1]. (b) Complete valid function, e.g. sum(a,i=0): if i==len(a) return 0; else return a[i]+sum(a,i+1), reachable base/progress and no slices [1]; recursion mirrors subtrees BUT may exhaust depth/use stack memory (benefit AND limitation) [1]. No graph code required.

## Practical follow-up and feedback
Collect independent work before revealing answers. Use five lab interfaces and the 28 public reference test methods, then add learner-generated tests and an oral changed-input trace. Tests do not prove stability or every pointer invariant. Remediation: Q2 bounds boxes; Q3 pass states; Q4 physical/logical queue; Q5 separate live/free colours and text labels; Q7 activation-record cards. Record strand gaps as well as totals; grade boundaries are local decisions, not invented Cambridge predictions.
