# Topic 5 — Five safe Python labs and challenges

Sections 5.1–5.2, Cambridge 9618, 2027–2029 version 3. These original models illustrate ideas, not production system software. Python 3.10+, standard library only. Work offline after downloading and extracting the repository ZIP. Never format a real device, disable protection, load unknown DLLs or obtain malware for these lessons.

## Workflow and evidence
Copy starter.py into a private working folder. Make a table of inputs, predicted result, actual result and explanation before each run. Implement each contract, test ordinary/boundary/invalid inputs and explain the model's limits. Teacher reference files are public: do not open solutions.py or test_solutions.py until the first independent attempt is recorded. They are not part of a closed student assessment.

From this topic directory, reference verification is:

~~~text
python -m unittest -v test_solutions.py
~~~

For student verification in a private workspace, copy the reference tests and change only their import from solutions to starter. A NotImplementedError before implementation is expected. Supply your own tests as well; passing a finite suite is not a proof of correctness.

## Lab 1 — Account for RAM requests (5.1, 25 minutes)
**Purpose:** connect recorded allocations to memory management, not disk capacity.
**Contract:** allocate(total, reserved, requests) accepts non-negative integer units, with reserved <= total. Each non-negative request is accepted only if it fits remaining space. Return (list of Boolean decisions, remaining units); rejection consumes nothing. Zero requests are allowed. Reject invalid units with ValueError, including Boolean and fractional values.
**Predict:** allocate(24, 6, [10,4,5]) -> ([True,True,False],4). An exact-fit request leaves zero. A rejected request must not prevent a later smaller request succeeding.
**Steps:** validate inputs; calculate free space; visit requests in order; record each decision; update free space only on acceptance; compare predictions with runs.
**Evidence:** trace showing free=18,8,4,4; one exact-fit test; one rejection-followed-by-acceptance test; invalid-input test.
**Challenge:** design a release operation with allocation IDs. State how you prevent double release. Do not change the required reference API for this extension.
**Limitation:** this count-only model has no layout, protection enforcement, fragmentation, virtual memory or real RAM control. Explain why free total alone may be insufficient in more realistic systems.

## Lab 2 — Interleaved process progress (5.1, 25 minutes)
**Contract:** round_robin(jobs), with unique nonempty string names and positive integer durations. All jobs are ready at time zero. Give one tick to each unfinished job per turn, preserving input order. Return a list of job names in tick order. Do not mutate the input. Invalid names, duplicate names and nonpositive/noninteger durations raise ValueError.
**Predict:** [('A',3),('B',2)] -> ['A','B','A','B','A']; completion ticks are B=4, A=5. Empty input gives [].
**Steps:** store remaining work separately; cycle through unfinished jobs; decrement one unit; append one trace entry; stop when no work remains.
**Evidence:** predicted trace, completion ticks, unchanged original input and an explanation of how state permits resumption.
**Challenge:** add a separate simulation with a waiting-for-input state; let another ready job progress. Record exactly when the waiting job becomes ready again.
**Limitation:** no OS processes are created. No priorities, arrival times, switching costs or realistic scheduler are modelled. This is an analogy, not a claim that AS requires this scheduling algorithm.

## Lab 3 — Reuse a lossless compression library (5.1, 25 minutes)
**Contracts:** archive(bytes) -> compressed bytes, using zlib; unpack(compressed bytes) -> original bytes. Wrong types raise TypeError; invalid streams raise zlib.error. Do not catch errors and silently return an empty file.
**Predict:** repeated b'A'*1000 should shrink; empty bytes still have a nonempty encoded representation; varied bytes need not shrink. Never promise that every input compresses.
**Steps:** import the documented library; encode, decode and compare; record original and encoded lengths; calculate a ratio only when original length is nonzero.
**Evidence:** round-trip equality for repeated, empty and bytes(range(256)) input; lengths; one invalid-stream test. Cite the library interface used, not copied implementation code.
**Challenge:** compare several harmless generated patterns and explain overhead. Do not describe this as an encryption or malware-detection utility.
**Limitation:** this is real in-memory lossless compression but not a backup, secure erasure or a file-integrity guarantee.

## Lab 4 — Recover a snapshot; model a library dependency (5.1, 25 minutes)
**Contracts:** snapshot(files) copies a mapping with string names and immutable bytes values; wrong key/value types raise TypeError. restore_file(backup,name) returns saved bytes or raises KeyError. library_call(library,name,*args) calls the named function in a dictionary; missing name raises KeyError.
**Steps:** begin with {'report':b'old'}; make a snapshot; replace the live entry with b'new' then delete it; recover b'old'. Use a library {'double': lambda x: 2*x}; call double on 4 and predict 8. Remove the routine and observe the dependency failure. Do not dynamically load downloaded code.
**Evidence:** before/after table, missing-file test, wrong-type test, routine contract and missing-routine diagnostic.
**Challenge:** use a separately named versioned interface in an extension and explain how a caller would reject an incompatible version.
**Limitation:** a dictionary copy in the same running program is not a durable or off-device backup; dictionary dispatch is not Windows DLL loading. Immutable byte values make a shallow dictionary copy sufficient here, not for arbitrary nested mutable objects.

## Lab 5 — Translation timing and debugger evidence (5.2, 40 minutes)
**Cost contract:** costs(build,native,interpreted,runs) returns total costs for one ahead-of-time build followed by repeated runs versus repeated interpreted execution. Costs must be finite non-negative numbers, runs a non-negative integer; invalid inputs raise ValueError. Zero runs -> (0,0), because no build is performed. For (12,2,5,4), predict (20,20); for five runs, (22,25).
**Toy language:** SET integer, ADD integer, PRINT. Initial value 0. Operands may have a sign; whitespace separates tokens. Blank or malformed statements are errors. run_toy(lines,mode) returns (output list, diagnostic or None). Mode interpret parses/executes statements as reached; build parses all statements first and only executes if all are valid. Diagnostics name a one-based line number. Unknown mode raises ValueError.
**Predict:** SET 4; PRINT; WRONG produces [4] then a line-3 error in interpret mode, but no output and the same error in build mode. SET 4; ADD 3; PRINT gives [7] in either mode.
**Debug task:** independently enter price=7, quantity=3, total=price+quantity. Required total is 21. Break before assignment; inspect the variables; single-step; watch price*quantity; record actual10 versus expected21; fix the expression and rerun quantity3 and quantity0. Record any diagnostics/report output.
**Challenge:** add a multiplication statement to an extension with at least ordinary, negative and malformed tests. Explain why adding syntax still does not make a general compiler.
**Limitation:** Python executes both models; build mode creates pre-parsed tuples, not native code. The cost calculation is not a measured language benchmark. Real interpreters may parse or compile internally; Java commonly combines bytecode and runtime execution techniques.

## Submission checklist
Five prediction/evidence tables; functions and independent tests; one mechanism and one limitation per lab; debugger before/after evidence; library citation. Use the instructor rubric for formative feedback, not a Cambridge grade prediction.

[Official scope 5.1–5.2](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf)
