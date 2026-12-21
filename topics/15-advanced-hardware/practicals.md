# Topic 15 — Five original Python model labs

Python 3.10+, standard library only. Work in a separate copy of this folder. Start with [starter](starter.py); reference answers are in [solutions](solutions.py) and public [tests](test_solutions.py). To exercise student code, save completed functions as solutions.py in the working copy alongside the tests; do not overwrite the repository's reference. Run:

~~~text
python -m unittest discover -s topics/15-advanced-hardware -p 'test_*.py' -v
python tools/validate.py
~~~

From inside the copied topic folder: python -m unittest -v test_solutions. A first run of the starter should fail; that is expected. Test methods do not grade written explanations or diagrams. State a hand prediction, implement, compare, then explain any correction. All models are serial and in memory: no VMs, operating system changes, multiprocessing, wiring, timing measurements or unsafe work.

## Lab 1 — Pipeline reasoning and instruction/data streams (30–40 minutes)
Purpose: relate regular stages to throughput, not claim a real RISC speed-up. Implement pipeline_cycles(n,k): n is an exact nonnegative integer, k exact positive integer; n=0 returns0, otherwise n+k−1. Reject bool, floats, strings and out-of-range integers with ValueError. Implement pipeline_grid: instruction rows, cycles columns, stage numbers1..k and idle0. For a bounded display, reject n>100 or k>20. Empty n gives [].

Hand trace: n=2,k=3 → [[1,2,3,0],[0,1,2,3]], total4 cycles. n=4,k=3 →6 cycles rather than12 serial stage-cycles. Explain why per-instruction latency remains three stages. Implement flynn(i,d) with exact positive stream counts; one versus more-than-one selects SISD/SIMD/MISD/MIMD. Do not infer counts from the number of chips.

Evidence: a grid for four instructions, four classified scenarios with stated counts, and one invalid-input test. Challenge: annotate where a dependency would stall a hand timeline; do not silently apply the ideal formula. Reflection: equal stage duration, independence and no conflicts are assumptions. This code runs no machine instructions through real hardware stages.

## Lab 2 — Partition, process and combine (25–35 minutes)
Purpose: expose decomposition and coordination for massively parallel work. Implement chunk_sums(values,workers) using round-robin slices: worker i receives values[i::workers]. workers is an exact integer1..100; each value must be an exact integer, including negatives. Reject bool/non-integer data and invalid worker counts. Return one partial sum per worker; empty chunks contribute0.

Hand trace: [3,7,2,8], workers2 → chunks [3,2] and [7,8], partials[5,15], combined20. Compare a contiguous partition, which has different partial sums but the same total. Empty input and more workers than items must still give the requested number of partials.

Evidence: trace ownership of each item, partials and combined result; compare sum(partials) with sum(values). Challenge: design an intentionally duplicated or omitted item and explain the wrong result. On paper extend to a grid with boundary exchanges and barriers; list serial work, communication, synchronisation and imbalance as scaling costs. The function is serial Python, not a parallel benchmark. Test coverage cannot establish a real speed-up or a complete distributed protocol.

## Lab 3 — Admit virtual guests without overcommit (25–35 minutes)
Purpose: model one limited resource, not deploy a VM. Implement admit_guests(host_mib,reserve_mib,requests_mib). Host must be exact int≥1, reserve exact int0..host, requests exact positive ints. Validate the complete request list first. Start with host−reserve free; examine each request in order, accept if it fits (including exact fit), subtract accepted amounts only, then continue after rejection. Return (Boolean decision list, remaining MiB). Reject invalid values with ValueError.

Predictions: (16384,4096,[4096,4096,4096,4096]) → ([True,True,True,False],0). (100,20,[90,50,30,1]) → ([False,True,True,False],0). Why must the rejected90 not consume memory or stop the process?

Evidence: allocation table and tests for exact fit, empty list, all reserved, invalid reserve and invalid request. Challenge: identify two workloads with equal RAM requests but different CPU/device needs; explain why this model cannot decide performance. Discuss host/guest/hypervisor and consolidation, snapshots and separate backups. No real hypervisor is used; vCPU allocation does not create physical cores, and isolation is not absolute.

## Lab 4 — Adders, equivalence and K-map placement (45–60 minutes)
Purpose: connect drawn logic to finite Boolean evidence. Use exact integer bits0/1; reject bool, non-integer and out-of-range values. half_adder(a,b) returns (sum,carry). full_adder(a,b,c) combines two half adders and ORs carries. Draw the circuit independently, then enumerate all eight full-adder rows and verify the arithmetic invariant 2×carry+sum=a+b+c.

Implement truth_rows(function,inputs) for input counts1..4 using binary order from itertools.product. Each callable output must be an exact bit. Return [(input_tuple,output),...]. equivalent compares the complete row lists. Use callables, never eval or input expression strings. Show that ¬(A+B)=¬A¬B and AB+A¬B+BC=A+BC for every row. Supply a counterexample to XOR=OR.

Implement kmap3(minterms): unique exact integers0..7; duplicate, invalid and non-integer minterms raise ValueError. Return two rows A=0,1, columns BC=00,01,11,10. [1,3,4,5,6,7] → [[0,1,1,0],[1,1,1,1]]. The function places cells but does not find groups or minimise automatically. On paper group to A+C, justify eliminated variables and draw a single OR. Challenge: draw a four-variable Gray map with corner minterms0,2,8,10 and simplify to ¬B¬D; verify all16 rows using truth_rows with a handwritten callable. Explain why diagonal adjacency or groups including zeros fail.

Evidence: original/simplified drawings, full tables, annotated groups and named algebra rules. Passing finite truth-table enumeration establishes function equivalence for these inputs, not physical hazard freedom or gate delay.

## Lab 5 — SR/JK state updates (30–40 minutes)
Purpose: use current and next state, with explicit polarity and sampling rules. sr_next(q,s,r,active=True) uses active-high SR controls. All q/s/r are exact bits; active must be a Python bool. If inactive, hold q. If active,00 holds,10 sets,01 resets,11 raises ValueError. This abstraction rejects the forbidden command rather than resolving an analogue release. Draw the cross-coupled NOR latch with Q=¬(R+Qbar), Qbar=¬(S+Q), then derive the present-state table.

jk_next(q,j,k,edge=True) uses exact bits and Boolean edge. No edge means hold; at an edge00 holds,01 resets,10 sets,11 toggles. Start q=0 and apply11 on three edges: [1,0,1]. Include a no-edge event to demonstrate hold. Use Qnext=J¬Q+¬KQ as an independent check of all eight present-state cases.

Evidence: two labelled state tables, traces and a clocked JK block-level drawing using the reading's master–slave organisation (including opposite enable phases and slave-output feedback). Challenge: explain why a level-sensitive JK feedback loop could race, whereas the ideal edge model changes once per event. Connect one element to one stored bit and several to a word/counter. Do not claim Python simulates electrical propagation, metastability, real edge detection or clock timing.

## Submission and feedback
Submit code, hand predictions, tables/diagrams, test output and a limitations paragraph for each lab. The reference has28 test methods, including all input combinations for small adder/state models and selected invalid/boundary cases. More tests can strengthen contracts, not prove all possible software inputs or replace written theory. All questions/code are original and support section15 understanding; Cambridge notation and theory drawing still matter for Paper3.
