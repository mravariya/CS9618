# Topic 16 — 20 formative checks

Original retrieval/application checks. Attempt before reading the feedback. Record secure/partial/not-yet by component; do not convert this into predicted Cambridge grades.

## Questions
1. Give two ways an OS can improve useful use of resources without making hardware physically faster.
2. Explain one hardware detail hidden when a user opens a file, and one failure that remains possible.
3. Distinguish a stored program from a process and multitasking from multicore parallelism.
4. A process's input completes. Which state follows blocked in the three-state model, and why not automatically running?
5. Explain how a timer interrupt gives the kernel an opportunity to perform low-level scheduling.
6. For A(0,5), B(1,2), C(2,1), trace FCFS with zero overhead. State B's waiting time.
7. Trace non-pre-emptive SJF for those jobs. Why does it not run C at time 0?
8. Trace SRT for those jobs, ties by earlier arrival. State what happens at time 2.
9. Trace RR quantum 2, endpoint arrivals joining before requeue. Explain one cost of shrinking the quantum.
10. Split address 900 into page/offset at 256 bytes per page; translate if that page maps to frame 7.
11. Explain why a valid non-resident page and an illegal address require different handling.
12. A segment has base 4000 and length 600. Translate offset 140 and decide whether offset 600 is valid. Contrast its units with paging.
13. Three frames see 1,2,3,1,4. Which page does FIFO evict and which does LRU evict? Explain a mechanism of disk thrashing.
14. Compare interpreter execution with production of a separately translated target program. Is one-source-line-at-a-time a universal requirement?
15. Tokenise total := count + 12. Give an example with valid individual tokens but invalid expression syntax.
16. Distinguish code generation from optimisation; give a safe constant-folding example and one side-effect caution.
17. With <digit> ::= 0 | 1 | 2 and <number> ::= <digit> | <digit><number>, derive 20 and reject empty input.
18. Describe a syntax diagram equivalent to the name grammar on slide 29. Why must there be no entry-to-exit bypass?
19. Evaluate 8 3 - 2 * and show the stack after each token. Which operand is popped first?
20. Diagnose 2 +, 2 3 and 9 0 /. Why is a non-empty final stack not sufficient?

## Feedback
1. Overlap a process's CPU work with another's device wait; buffer/queue requests or allocate frames to active needs. Explain the useful work rather than simply claiming “faster”.
2. Device-sector/controller details are hidden by services/drivers. Access denial, a missing file or hardware failure can remain.
3. Stored instructions versus an executing instance with context/resources. Multitasking can interleave on one core; multiple cores can execute in parallel.
4. Ready: the required event occurred, but CPU allocation is still a scheduling decision.
5. The timer transfers control to kernel handling; it can save state, update queues/accounting, select eligible work and restore context. The same process may resume.
6. A0–5 B5–7 C7–8; B waiting=5−1=4.
7. A0–5 C5–6 B6–8. C has not arrived at time 0; SJF cannot select future work.
8. A0–1 B1–3 C3–4 A4–8. At time 2 B and C each need one unit; earlier-arrived B retains the CPU under this tie rule.
9. A0–2 B2–4 C4–5 A5–7 A7–8. More frequent dispatch/context handling can reduce useful work; fairness of turns is not a deadline guarantee.
10. Page3, offset132; frame7×256+132=1924.
11. A non-resident valid page may be loaded, mappings updated and the instruction restarted; an illegal reference violates address/protection rules and is rejected rather than arbitrarily mapped.
12. 4140; 600 invalid because offsets stop at599. Segments are variable-size logical units; pages are fixed-size mapping units.
13. FIFO evicts1; LRU evicts2. Under resident working-set pressure, repeated evictions/faults can cause storage transfer to dominate useful execution.
14. An interpreter carries out source operations without first saving a separate translated whole-program executable. Implementations may parse larger units/use bytecode; literal one-line execution is not universal.
15. total, :=, count, +, 12, with identifier/assignment/identifier/operator/integer classes. 7 + * 2 is a syntax failure despite recognisable tokens.
16. Generation selects target operations; optimisation changes a valid representation for cost while preserving behaviour. 4*5→20 can be constant folded under the rules; removing an unused input() call can remove an observable input action.
17. <number>⇒<digit><number>⇒2<number>⇒2<digit>⇒20. Every production emits at least one digit, so empty input cannot be derived.
18. Mandatory initial A/B LETTER then a junction offering exit or a loop through A/B/0/1. A direct bypass would wrongly admit an empty name.
19. [8], [8,3], [5], [5,2], [10]. Pop right=3 before left=8 for subtraction.
20. Underflow, extra operands, division by zero respectively. A valid completion needs exactly one result and no invalid operation/token.

## Follow-up
If checks 4–9 are weak, redo the state model and lab1 with changed arrivals. If 10–13 are weak, annotate every offset/victim. If 15–18 are weak, separate lexeme recognition from grammar paths. If 19–20 are weak, use two-colour operand cards before coding. Reattempt fresh numbers after two days, not just the same answers.
