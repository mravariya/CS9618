# Topic 19 — Algorithms, ADTs and recursion
Original independent reading for Cambridge 9618, 2027–2029 version 3: §19.1 then §19.2, printed p.37. Paper 3 is Advanced Theory; Paper 4 the programming Practical. Use [slides](slides.html), [five labs](practicals.md) and [resources](resources.md). All indices start at zero. -1 is the absent/null sentinel; Python node references use None.

## 19.1 — Searching: state the contract
A search takes a collection and target and reports a match or failure. Linear search examines successive items without requiring order. Our implementation returns the FIRST matching index. On [14,5,21,5], target 5 returns 1; target 8 returns -1. Empty input also returns -1. Best time O(1), worst O(n), auxiliary space O(1).

Binary search retains an inclusive candidate interval low..high on an ascending sequence. With constant-time indexed access, repeatedly halving this interval gives logarithmic worst time. Start low=0,high=n-1. While low<=high, compute mid=(low+high)//2. Equality returns mid; if middle value is too small use low=mid+1, otherwise high=mid-1. Return -1 when the interval is empty. Duplicates are allowed under our ANY-match policy; finding the first duplicate is a different contract. Unsorted input violates a precondition: the algorithm can discard a half containing the target. On [8,1,3], target 8 is lost by incorrectly trusting the middle comparison.

Example on [3,7,12,18,25,31,44]: target 18 returns index 3 immediately. For absent 20:

|low|high|mid|value|Update|
|---|---|---|---|---|
|0|6|3|18|low=4|
|4|6|5|31|high=4|
|4|4|4|25|high=3|
|4|3|none|none|return -1 without indexing|

Each update excludes the tested midpoint, ensuring progress. On nonempty n-item arrays the maximum number of middle probes is floor(log2 n)+1. For n=7,15,31,63 this gives 3,4,5,6. Counting equality and ordering operations separately changes constants, not growth. Binary search best O(1), worst O(log n), iterative auxiliary space O(1). A linked list lacks constant-time middle access, so logarithmic probe count does not automatically imply logarithmic running time. Sorting first has a cost; for one lookup on unsorted data, a direct linear scan may be the better whole-workload choice.

## Elementary sorts: variants and invariants
Bubble sort compares neighbours left-to-right and swaps when left>right. Each pass places the largest remaining value at the end of the active region; the fixed suffix need not be revisited. Our version shortens the active end and stops after a no-swap pass. For [9,3,7,1], whole-array pass results are [3,7,1,9], [3,1,7,9], [1,3,7,9], with 3+2+1=6 key comparisons. Sorted length-4 input takes 3 comparisons then stops. Best O(n), average/worst O(n²). A variant with no early exit may still make quadratic comparisons on sorted input: name the variant before evaluating it.

Insertion sort maintains a sorted prefix. Save the next key before shifting larger prefix items right, then place the key in the gap. For [9,3,7,1], inserting 3 yields [3,9,7,1]; inserting 7 yields [3,7,9,1]; inserting 1 yields [1,3,7,9]. Only the prefix is sorted during the process. Our comparison count includes executed comparisons between a prefix value and key, including the failed comparison that ends shifting, but not the index guard. The example takes 1+2+3=6. Sorted input needs one failed key comparison per insertion, so best O(n); average/worst O(n²). Nearly sorted data often needs relatively few shifts.

Strict > movement keeps equal-key records in their original relative order, making these variants stable. Using >= can lose stability. Use tagged equal-key records to test this: identical numbers alone cannot reveal reordered identities. The in-place sorting cores need O(1) auxiliary storage, but our reference FUNCTIONS copy the input to preserve it. The complete copied interface therefore uses O(n) extra storage. State whether output/copy storage is included; never silently call the whole wrapper constant-space.

## ADT contracts versus representations
An Abstract Data Type specifies operations and their meaning rather than one physical storage layout. Stack means LIFO; queue means FIFO; dictionary means unique-key associations. Arrays, linked nodes or other ADTs can implement them. A Python list is not automatically a linked list. Pointer/reference/index values identify nodes; they are not the payloads stored in those nodes. Define full/empty behaviour and duplicate policies before coding.

### Stack from an array or linked head
Our bounded array stack uses top as the NEXT FREE index. Empty top=0; full top=capacity. Push checks room, writes data[top], then increments top. Pop checks nonempty, decrements top, then reads the last occupied slot. Push A,push B,pop returns B and leaves top=1. Another convention uses top=-1 for empty and top as last occupied; it is valid only with consistently different updates. Push/pop O(1), allocated array storage O(capacity). Linked-head insertion/removal provides an alternative O(1) implementation without a fixed array bound.

### Queue from a circular array or linked head/tail
Our queue stores front and count. The next free rear position is (front+count) MOD capacity. Empty count=0; full count=capacity. Enqueue checks full before writing, then increments count. Dequeue checks empty, saves data[front], advances front modulo capacity, decrements count and returns the saved item. Capacity 3: enqueue A,B,C gives [A,B,C],front=0,count=3. Dequeue returns A and leaves front=1,count=2. Enqueue D writes index 0: physical [D,B,C], but logical FIFO order B,C,D. No shifting is needed; operations O(1), storage O(capacity). Payload None is permitted; count, not payload, determines occupancy. A linked queue needs both head and tail for constant-time enqueue/dequeue; reset tail when removing its last node.

### Linked list and the free chain
Array-simulated nodes use parallel values[] and links[]. head identifies the first live slot; -1 ends a chain. free identifies the first unused slot; unused links form a second chain. Capacity 4 starts with links=[1,2,3,-1],head=-1,free=0. Insert 9,2,7 at the head: values=[9,2,7,None], links=[-1,0,1,-1],head=2,free=3. Logical order follows indices 2->1->0: values 7,2,9, not physical array order.

Find starts at head, compares values[current], then follows links until a match or -1. Do not index at -1 even though Python permits negative array indices. Insert at head: reject if free==-1; save node=free; advance free=links[node]; store new value; set links[node]=head; then head=node. Changing head too early can lose the old live chain. For insertion after a known predecessor, first link the new node to the old successor, then redirect the predecessor; searching for that predecessor adds cost.

Delete the first logical match while retaining previous and current. At the head use head=links[current]; otherwise bypass with links[previous]=links[current]. Recycle the slot with links[current]=free, then free=current (clearing payload is optional clarity). Deleting 2 in our example gives links=[-1,3,0,-1],head=2,free=1. Live values are 7,9; free indices 1,3. Missing deletion returns False and changes nothing. Test head/interior/tail/only-node, duplicates, full and reused-slot cases. Invariants: live and free chains are disjoint, contain no cycles, and together cover allocated slots. Head insertion/recycling O(1); find/delete-by-value O(n), including the search. Fixed arrays allocate O(capacity).

### Dictionary implemented from another ADT
A dictionary maps each key to one value. put('R',3),put('S',4),put('R',7) should leave [(R,7),(S,4)], not two R keys. PairMap implements the contract with a list of key/value pairs: scan to update an existing key, otherwise append; get scans or raises KeyError. Worst lookup/update O(n), storage O(n). A tree holding key/value records is another representation. The dictionary ADT does not guarantee hashing or O(1) operations. Python dict is a different implementation, with expected/amortised constant-time common operations under normal assumptions, not a universal worst-case promise.

### Binary trees and binary SEARCH trees
A binary tree gives a node at most two children. A binary search tree additionally orders ALL keys in the left subtree below the node and all in the right above it in our unique-key design. Insert 24,11,38,6,17,31: root 24 has children 11/38; 11 has children 6/17; 38 has left child 31. Search 31 follows 24,right to 38,left to 31. Insert 29 follows 24,38,31 and fills 31's empty left child. Failed search reaches an empty reference. Equal keys are rejected in our policy; alternatives may count duplicates or choose a consistent side.

Nodes can be objects/records with key,left,right references or arrays with child indices. Dynamic nodes allocate on demand; a fixed array needs a free-slot policy. Iterative find/insert takes O(h) time and O(1) auxiliary space for height h. A roughly balanced tree has O(log n) height; increasing-order insertion can create a chain of height n-1 and worst O(n) search. Binary does NOT imply balanced. Tree storage O(n). Binary-tree deletion is not part of this pack's required operation set; deletion for stack, queue and linked list IS.

### Graphs: features and justified use, not code
A graph ADT models vertices and edges. Edges may be directed/undirected, weighted/unweighted. For road routing, vertices can be junctions, directions one-way permissions, weights travel time. A general graph may contain cycles and multiple routes, unlike a tree. A list/dictionary of neighbours can represent adjacency lists, typically O(V+E) storage; a matrix uses O(V²) storage. Sparse/dense connectivity and required operations affect the choice. These are conceptual comparisons, NOT graph-code tasks: §19.1 does not require programming a graph structure. Do not reopen Topic 18 graph searches here.

## Compare algorithms fairly with Big O
Big O describes an asymptotic upper bound, not exact seconds. Give a tight usual growth category and identify best/worst case. O(1),O(log n),O(n),O(n log n),O(n²) describe different growth. At n=8,16,32, n² is 64,256,1024 while log2 n is 3,4,5. Constants, input order, language/runtime and hardware still matter for measured time. Keep task, data, result contract and counting rule constant; instrument operations before timing. One small timed run does not establish complexity. Compare auxiliary working memory, returned copies/output, allocated capacity, stability, preprocessing and repeated operations, not only a single algorithm label.

## 19.2 — Recursion: descent and unwinding
A recursive subprogram calls itself directly or indirectly. It needs a base case that returns without another self-call, and progress toward a reachable base for every valid input. For non-negative integers, f(0)=1,f(n)=n*f(n-1) defines factorial. Negative/non-integer inputs must be rejected; merely writing a base case does not guarantee they reach it.

Trace f(3): the n=3 frame waits for 3*f(2); n=2 waits for 2*f(1); n=1 waits for 1*f(0). The base returns 1. Unwinding then returns 1,2,6. Multiplications are completed on return, not all before the base call. Each active frame has its OWN parameter/local values and return continuation/address. A compiler typically generates code to create activation records on a runtime call stack, preserving enough state to resume each suspended caller. Returning pops a frame and resumes its caller. The compiler does not evaluate all student-data recursive calls at compile time.

In a classroom unit-cost arithmetic model factorial has O(n) calls/time and O(n) stack depth; an iterative accumulator can use O(1) auxiliary space. Large Python integers have nonconstant arithmetic cost, so this is not an exact huge-number performance claim. Python has a finite recursion depth and does not promise tail-call elimination.

Index-based recursive sum uses base i==len(a) returning zero and step a[i]+sum(a,i+1). For [5,-2,4], pending additions give 5+(-2+(4+0))=7; O(n) time/stack. Copying suffix slices at each call changes cost, so our reference uses indices. Recursive binary search passes smaller inclusive bounds, not slices: worst O(log n) time and O(log n) active stack, compared with iterative O(1) auxiliary space. Check the empty interval before indexing and exclude the old midpoint.

Recursive inorder traversal visits left subtree, outputs node, visits right subtree; an empty subtree immediately returns. Our tree yields 6,11,17,24,31,38. It visits n nodes in O(n) time with O(h) call stack; returning the values also needs O(n) output storage. Recursion naturally mirrors trees/nested structure and divide-and-conquer, but iteration may avoid frame overhead/depth failure. Never claim recursion is always faster or always better.

## Check learning
Close this file, then trace an absent binary search, wrap a queue, recycle a list slot and unwind factorial(3). Attempt the [20 checks](quiz.md) and original [40-mark assessment](assessment.md) without teacher files. Public answers/tests are feedback, not secure assessment.
