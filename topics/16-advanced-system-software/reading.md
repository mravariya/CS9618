# Topic 16 — Student reading

Original explanations for Cambridge 9618 §§16.1–16.2, 2027–2029 version 3, printed p.35. Topic 16 supports Paper 3 Advanced Theory. Python models develop understanding; they do not redefine Paper 4 Practical scope.

## How to study
Read in order, sketch the state/address/stack representation, attempt each check before consulting feedback, then run the matching practical. State assumptions in every trace.

## 1. 16.1 • Resources are shared, not created

An OS coordinates processor time, memory, storage and peripheral devices so useful work can proceed safely. Maximising use is not the same as keeping every device busy regardless of cost.

**Worked example.** A print job waits for its device while another process uses the CPU. Buffering allows a producer and a device to work at different speeds.

**Self-check.** Why is high CPU use not enough evidence of good performance?

**Feedback.** The CPU could be repeatedly handling page faults rather than completing useful work. Measure response, throughput and wasted work.

## 2. 16.1 • Hide mechanisms behind operations

A user requests an operation such as opening a named file. The interface and system services hide block locations, controller commands and low-level input/output.

**Worked example.** User → file-open request → OS file service → device driver → storage hardware. The user receives a handle or an error, not a disk-sector plan.

**Self-check.** Does hiding complexity remove the need for permissions?

**Feedback.** No. The abstraction must still check access and report failures. Simplicity is not unrestricted access.

## 3. 16.1 • Program versus process

A program is stored instructions; a process is an executing instance with state, registers and allocated resources. Two executions of one program need separate contexts.

**Worked example.** Two editor windows may execute the same code but have different document data and saved instruction positions.

**Self-check.** On one CPU core, are two ready processes executing simultaneously?

**Feedback.** No. Multitasking interleaves execution; multiple cores can allow genuine parallel execution.

## 4. 16.1 • Three-state model

Running means using the CPU. Ready means able to run but awaiting CPU allocation. Blocked means waiting for an event such as completion of input/output.

**Worked example.** Ready --dispatch→ Running --I/O request→ Blocked --I/O completion→ Ready. Running --time slice expires→ Ready.

**Self-check.** Does input completion normally make a blocked process immediately running?

**Feedback.** It becomes ready. Scheduling decides when it runs; higher-priority work may retain the CPU.

## 5. 16.1 • Preserve context

A context switch saves enough information to resume the old process and restores the selected process. Typical saved state includes PC, general registers and process status.

**Worked example.** P pauses at PC 240 with register R1=8. Q must not inherit that state as its own; each has a saved context in OS-managed process records.

**Self-check.** Why not switch after every instruction?

**Feedback.** Saving/restoring and scheduling consume time. Very frequent switching can reduce useful throughput.

## 6. 16.1 • Kernel and interrupts

The kernel handles low-level interrupts. A timer interrupt can regain control from a running process; a device interrupt can make a blocked process ready.

**Worked example.** Timer → save context → identify interrupt → update accounting/queues → choose ready process → restore context → resume. A switch need not always choose a different process.

**Self-check.** What would happen if a CPU-bound process never yielded and there were no timer pre-emption?

**Feedback.** Other ready processes could wait indefinitely under cooperative assumptions. Timer-driven scheduling limits this control problem.

## 7. 16.1 • State scheduling assumptions

A scheduling result depends on arrivals, CPU bursts, pre-emption, priorities, tie rules and overhead assumptions. Declare them before drawing a trace.

**Worked example.** Use A( arrival 0, burst 5 ), B(1,2), C(2,1). In our models ties use arrival order then input order; overhead is zero.

**Self-check.** What is turnaround time?

**Feedback.** Completion minus arrival. Waiting in the ready queue equals turnaround minus CPU burst for these one-burst, no-I/O models.

## 8. 16.1 • First come first served

FCFS runs ready jobs by arrival order and is non-pre-emptive in this pack. A new arrival cannot displace the running job.

**Worked example.** A:0–5, B:5–7, C:7–8. Waiting times: A=0, B=4, C=5. Mean waiting=3 time units.

**Self-check.** Why can short jobs experience a long delay?

**Feedback.** They may queue behind a long CPU burst: the convoy effect. FCFS is simple but not necessarily responsive.

## 9. 16.1 • Shortest job first

Non-pre-emptive SJF chooses the shortest predicted CPU burst among jobs ready when the CPU becomes free. Future jobs are not eligible yet.

**Worked example.** A runs 0–5; C then runs 5–6; B runs 6–8. Waiting: A=0, B=5, C=3; mean=8/3.

**Self-check.** Why does SJF not choose C at time 0?

**Feedback.** C has not arrived. The scheduler cannot select a job that is not ready. Burst estimates are also imperfect in real systems.

## 10. 16.1 • Shortest remaining time

SRT is the pre-emptive counterpart: reconsider when a new job arrives and choose the smallest remaining CPU time. Here ties keep the earlier arrival.

**Worked example.** A:0–1, B:1–3, C:3–4, A:4–8. At time 2 B and C each need 1; B retains CPU by our tie rule. Waiting: A=3, B=0, C=1.

**Self-check.** What cost did the trace omit?

**Feedback.** Interrupt handling, queue work and context switching. An ideal trace is not a prediction of real elapsed time.

## 11. 16.1 • Round robin

Round robin rotates a FIFO ready queue using a time quantum. Unfinished jobs return to its tail; completed jobs leave.

**Worked example.** Quantum 2: A:0–2, B:2–4, C:4–5, A:5–7, A:7–8. Arrivals at a boundary enter before the expired job is requeued in our model.

**Self-check.** What changes with an extremely large quantum?

**Feedback.** With these finite bursts it approaches FCFS. A tiny quantum improves sharing granularity but increases switching overhead.

## 12. 16.1 • Choose using workload evidence

FCFS is simple; SJF/SRT favour short bursts but require estimates and risk starvation; round robin supports interactive sharing but requires a quantum trade-off.

**Worked example.** For a terminal service, bounded opportunities to run may matter more than the minimum average wait in a small batch.

**Self-check.** Is round robin guaranteed to finish every job before a deadline?

**Feedback.** No. Fair opportunities do not guarantee deadlines. Workload and overload still matter.

## 13. 16.1 • Logical and physical memory

A process uses logical addresses. The OS and memory-management hardware map them to physical memory and enforce protection. Virtual memory permits some address-space contents to reside on secondary storage.

**Worked example.** A process can refer to more logical memory than its currently resident physical allocation, but disk access is much slower than RAM.

**Self-check.** Is virtual memory extra fast RAM?

**Feedback.** No. It is an abstraction backed partly by storage; transfers can be expensive.

## 14. 16.1 • Paging splits fixed-size units

A virtual address divides into page number and offset. A page table maps a resident page to a frame of equal size; the offset does not change.

**Worked example.** Page size 256 bytes, address 900: page=3, offset=132. If page 3 is in frame 7, physical address=7×256+132=1924.

**Self-check.** Can a page occupy half of one frame and half of another in this model?

**Feedback.** No. Page and frame sizes match. A final partially used page can cause internal fragmentation.

## 15. 16.1 • Page fault is a control event

A reference to a non-resident valid page causes a page fault. The OS finds its contents on backing storage, obtains a frame and updates mappings before restarting the instruction.

**Worked example.** If no free frame exists, choose a victim. A modified victim may need writing back; an unchanged backed copy may not.

**Self-check.** Is every page fault an invalid address error?

**Feedback.** No. A valid but non-resident page is different from an illegal reference, which protection checks reject.

## 16. 16.1 • Replacement needs a policy

FIFO replaces the page loaded earliest; hits do not refresh its age. LRU replaces the least recently used page; hits do refresh recency. Neither predicts every future reference.

**Worked example.** Three frames, references 1,2,3,1,4: FIFO evicts 1; LRU evicts 2. Both have four faults in this prefix, but resident sets differ.

**Self-check.** Why can counting faults alone conceal a policy difference?

**Feedback.** Two traces can have equal totals but different victims and later behaviour. Record each resident set too.

## 17. 16.1 • Segmentation follows logical units

Segmentation divides an address space into variable-sized meaningful parts such as code, stack and data. A segment table records base and limit for each part.

**Worked example.** Segment 2 has base 4000, length 600. Offset 140 maps to 4140; offset 600 is invalid because valid offsets are 0–599.

**Self-check.** How does this differ from paging?

**Feedback.** Segments reflect logical units and vary in size; pages are fixed-size implementation units. Segmentation can suffer external fragmentation.

## 18. 16.1 • Thrashing

When active working sets exceed available frames, frequently needed pages can repeatedly evict one another. The system spends much of its time transferring pages instead of executing useful work.

**Worked example.** One frame alternates references 1,2,1,2,1,2: six faults in six references. Reducing multiprogramming can give remaining processes more resident working space.

**Self-check.** Why might adding more processes reduce throughput?

**Feedback.** They compete for frames; fault and I/O rates can rise enough to dominate useful work.

## 19. 16.1 • Integrate process and memory events

A process can move from running to blocked while a page is fetched, freeing CPU time for ready work. After I/O completion it returns to ready.

**Worked example.** Trace: P running → page fault → P blocked, Q dispatched → completion interrupt → P ready. Dispatch order depends on the scheduling policy.

**Self-check.** Name one CPU policy and one memory policy in this trace.

**Feedback.** Round robin could select Q; FIFO could choose a victim page. They solve different allocation problems.

## 20. 16.1 • Checkpoint: recommend a change

A shared lab reports slow response, many page transfers and little completed work. The aim is useful throughput and acceptable response, not simply more running tasks.

**Worked example.** First collect fault rate, resident working-set needs and queue timings. Consider fewer concurrent jobs or more suitable memory capacity before merely shrinking the time slice.

**Self-check.** What evidence would distinguish CPU contention from thrashing?

**Feedback.** CPU queue/burst and utilisation information versus page-fault/storage-transfer rates and resident-set pressure.

## 21. 16.2 • Interpreter execution

An interpreter analyses and carries out source operations without first saving a separate translated executable for that whole program. It can report an error when execution reaches a problematic statement.

**Worked example.** A small expression interpreter may parse tokens into a structure, then evaluate it using current variable values. Internal representations do not make it a saved native executable.

**Self-check.** Must interpreters literally read one source line and execute it immediately?

**Feedback.** No. Implementations may parse larger units or use bytecode internally. Do not confuse the teaching distinction with a universal implementation rule.

## 22. 16.2 • Compiler pipeline

A compiler transforms source into a target form through stages. Our course model is lexical analysis → syntax analysis → code generation → optimisation, with checks and intermediate forms often interleaved in real implementations.

**Worked example.** Source x := 7 + 2 → tokens → parse structure → target operations. Optimisation may fold the constant expression to 9.

**Self-check.** Does successful compilation prove the algorithm solves the intended task?

**Feedback.** No. A logically wrong program may be syntactically valid and compile successfully.

## 23. 16.2 • Lexical analysis

A lexical analyser groups characters into tokens such as identifiers, literals and operators. It usually discards insignificant whitespace/comments and records identifier information.

**Worked example.** total := count + 12 → IDENT(total), ASSIGN(:=), IDENT(count), PLUS(+), INTEGER(12). Recognise := as one token, not two.

**Self-check.** Is an identifier spelled score7 necessarily an error?

**Feedback.** Not if it matches the language token rules. A later stage may reject its use if it is undeclared.

## 24. 16.2 • Syntax analysis

A parser checks whether token sequences follow the grammar and constructs a structural representation. It can reject an unmatched bracket or missing operand.

**Worked example.** Tokens for (7 + 2) * 3 form a multiplication whose left child is an addition. Tokens for 7 + * 2 cannot fit the expression grammar.

**Self-check.** Can a parser alone know that a variable contains the correct answer?

**Feedback.** No. Grammar describes valid form, not intended meaning or every semantic constraint.

## 25. 16.2 • Code generation

Code generation chooses target instructions and arranges evaluation, storage and control flow from a valid representation. The target may be machine code, assembly or an intermediate form.

**Worked example.** For x := a + 2, one illustrative target is LOAD a; PUSH 2; ADD; STORE x. The notation here is a toy stack target, not a particular CPU.

**Self-check.** Why does target choice matter?

**Feedback.** Available instructions, registers, data representation and calling conventions influence the generated operations.

## 26. 16.2 • Optimisation preserves behaviour

Optimisation aims to improve an agreed cost such as execution time or code size without changing observable behaviour under the language rules.

**Worked example.** Replace 4 * 5 by 20 when the rules permit constant folding. Removing x := input() merely because x is unused could wrongly remove an input side effect.

**Self-check.** Can arithmetic identities always be applied to floating point?

**Feedback.** No. Rounding, overflow and exceptional values can invalidate algebraic transformations. State assumptions.

## 27. 16.2 • Grammar notation

BNF names non-terminals using angle brackets, separates alternatives with | and uses ::= for a production. Terminals are the actual language symbols.

**Worked example.** <digit> ::= 0 | 1 | 2 ; <number> ::= <digit> | <digit><number>. This tiny language admits non-empty strings over 0,1,2, including 201.

**Self-check.** Does <digit> appear literally in a program?

**Feedback.** No. It is a grammatical category. The character 2 is a terminal in this example.

## 28. 16.2 • Derive and reject

A derivation repeatedly replaces a non-terminal by one allowed production. A string is admitted if a complete derivation produces exactly that string.

**Worked example.** <number> ⇒ <digit><number> ⇒ 2<number> ⇒ 2<digit><number> ⇒ 20<number> ⇒ 20<digit> ⇒ 201.

**Self-check.** Why is the empty string rejected by this grammar?

**Feedback.** Every alternative introduces at least one digit and there is no empty production.

## 29. 16.2 • Write a constrained identifier grammar

Make the first-character restriction explicit rather than hoping a prose rule will apply. Recursion supplies repetition.

**Worked example.** <letter> ::= A | B ; <digit> ::= 0 | 1 ; <tail> ::= <letter> | <digit> ; <name> ::= <letter> | <name><tail>. A, AB10 and B0 are admitted; 0A is not.

**Self-check.** Does this grammar admit A_1?

**Feedback.** No. Underscore is not among the tail terminals. Do not import Python rules into this toy grammar.

## 30. 16.2 • Read syntax diagrams

A syntax diagram represents valid paths from entry to exit. A choice branches and rejoins; a loop permits repetition; labelled terminal nodes consume symbols.

**Worked example.** Name diagram: entry → LETTER → junction → exit; junction → LETTER-or-DIGIT → junction. Only A,B are LETTER and 0,1 are DIGIT here.

**Self-check.** May the loop be skipped?

**Feedback.** Yes, after the mandatory first LETTER. That gives a one-character name, but never an empty name.

## 31. 16.2 • Translate between representations

The BNF and diagram should admit the same set of strings. Mandatory elements, optional bypasses and loop direction all matter.

**Worked example.** For AB10, traverse initial LETTER(A), then loop B,1,0, then exit. A route beginning DIGIT would incorrectly admit 0A.

**Self-check.** What change would admit empty names?

**Feedback.** A bypass directly from entry to exit. That is a language change, not a harmless drawing preference.

## 32. 16.2 • RPN removes grouping ambiguity

Reverse Polish notation places an operator after its operands. Binary operators consume the two most recent operand results; no precedence table or brackets is needed for a valid RPN sequence.

**Worked example.** (7 + 2) * 3 becomes 7 2 + 3 *. In contrast 7 + (2 * 3) becomes 7 2 3 * +.

**Self-check.** What stores unfinished operand results?

**Feedback.** A stack: last in, first out. Push operands and replace operands by operation results.

## 33. 16.2 • Evaluate a stack trace

Read left to right. For a binary operator pop right operand first, then left, compute left operator right and push the result.

**Worked example.** 8 3 - 2 * : [] → [8] → [8,3] → [5] → [5,2] → [10]. Stack shown bottom to top left to right.

**Self-check.** What would reversing the subtraction operands produce?

**Feedback.** 3−8=−5, then −10 after multiplication: a different value.

## 34. 16.2 • Validate RPN, not just calculate

A binary operator requires two values. After all tokens there must be exactly one result. Unknown tokens and division by zero also need explicit handling.

**Worked example.** 2 + underflows; 2 3 leaves two values; 9 0 / divides by zero; a numeric evaluator rejects an undefined token.

**Self-check.** Is a non-empty final stack sufficient?

**Feedback.** No. It must contain exactly one result and every operation must have been valid.

## 35. Synthesis • Trace a whole software path

A source expression is tokenised, checked against grammar, represented structurally and either interpreted or translated. OS services allocate execution resources.

**Worked example.** For result := (8 − 3) * 2, identify tokens, sketch a parse, write 8 3 - 2 *, evaluate 10, then name a scheduling event during execution.

**Self-check.** Which layer decides whether a process is ready?

**Feedback.** The OS process-management layer, not the expression grammar or RPN evaluator.

## 36. Review • Explain and test assumptions

Use precise states, declared tie rules, checked addresses and grammar derivations. Algorithms in this pack are bounded classroom models, not a kernel or production compiler.

**Worked example.** Exit ticket: justify a scheduler; translate one address; explain a page fault; reject one malformed expression; evaluate non-commutative RPN.

**Self-check.** What belongs to Paper 3 and what role do these Python labs play?

**Feedback.** Topic 16 is Advanced Theory in Paper 3. Labs model and test ideas; Paper 4 is the programming Practical.

## Deeper worked comparison: response and waiting are different
For A(0,5), B(1,2), C(2,1), round robin with quantum 2 and endpoint arrivals queued before the expired job gives A 0–2, B 2–4, C 4–5, A 5–7, A 7–8. Completion times are 8,4,5. Turnaround times are 8,3,3; waiting times are 3,1,2. First-response delays are 0,1,2. These are distinct measures: A receives an immediate first response but waits later. Average waiting is 2, while FCFS gives 3 and SRT gives 4/3 under our tie rule. This one dataset does not establish a universal ranking. Burst estimates, arrival patterns, pre-emption costs and fairness goals matter.

A scheduler cannot run a process during a blocked I/O wait simply because that process has a short remaining CPU burst. Our Python scheduler omits blocking, so extending it requires explicit I/O events and state transitions, not just changing an arrival number. The process may return to a queue more than once during a realistic execution.

## Deeper memory trace
Use three empty frames and the reference sequence 1,2,3,1,4,2. FIFO resident order is [1], [1,2], [1,2,3], [1,2,3], [2,3,4], [2,3,4]: four faults. LRU order is [1], [1,2], [1,2,3], [2,3,1], [3,1,4], [1,4,2]: five faults. LRU is not guaranteed to beat FIFO on every finite sequence. Its aim is to exploit locality, not foretell references. Keep the distinction between the ordering used to choose a victim and any actual physical frame numbers: our list models policy order only.

For a 256-byte page, page 3 covers logical addresses 768–1023. If resident frame 7 begins at physical address 1792, logical address 900 is 132 bytes into that page and maps to 1924. A missing resident mapping is not permission to choose an arbitrary frame: a real OS must manage free frames, backing contents, possible dirty writes, the page table and a restart. None of those disk transfers happens in the lab.

Paging avoids the need to find one contiguous physical region for an entire process, but leaves possible unused space within a final page. With segmentation, each variable-size segment requires an appropriate region in a simple contiguous model; holes between allocations can become external fragmentation. Protection and sharing can attach to logical segments. Virtual memory is a broader concept than either a specific page size or a particular replacement policy.

## Deeper grammar and diagram task
The tiny name grammar uses only A,B,0,1, starts with a letter, and allows any finite number of tail characters. Derive B01 using <name> ⇒ <name><tail> ⇒ <name><tail><tail> ⇒ <letter><tail><tail> ⇒ B<tail><tail> ⇒ B0<tail> ⇒ B01. The slide diagram starts with a mandatory LETTER node, then offers either exit or a loop through LETTER-or-DIGIT back to the same junction. Both representations reject the empty string and 0B. A diagram loop that returns before the initial LETTER would describe a different language.

The toy lexer deliberately does not check grammar: 7 + * 2 tokenises, although it is not a valid arithmetic expression. Conversely @ fails at the lexical stage. A syntactically valid expression may still have a semantic problem, such as an undeclared name, or a run-time problem, such as division by zero. A correct parse does not show that a payroll formula is the one its users intended.

## Deeper RPN trace
For 20 6 2 / -, stacks after each token are [20], [20,6], [20,6,2], [20,3], [17]. At /, the right operand is 2 and left is 6. At -, the right operand is 3 and left is 20. Writing infix 20 − 6 ÷ 2 gives this same grouping under conventional precedence; (20 − 6) ÷ 2 would instead be 20 6 - 2 / and yield 7. No parentheses are needed inside either RPN string because the operation order is in the token order. The lab accepts signed integer tokens but uses Python /, so division may return an approximate floating-point value; this is not arbitrary-precision rational arithmetic.

## Review without answers in view
1. Explain how a device interrupt can increase useful CPU utilisation without speeding up the device.
2. Draw all four transitions in the three-state model and name their causes.
3. Recompute all four schedules for A(0,4), B(1,1), C(2,2), declaring the RR boundary convention.
4. Explain why a smaller time slice does not repair insufficient resident working-set space.
5. Produce a lexical, a syntax and a logical-error example and explain why they differ.
6. Write an RPN expression whose result changes if the popped operands are reversed.

Use [post-class feedback](post-class.md), [practicals](practicals.md), [quiz](quiz.md) and [primary references](resources.md). [Official syllabus §16](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) is authoritative; this reading is original teaching prose, not copied syllabus text.
