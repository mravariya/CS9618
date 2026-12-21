# Topic 16 — Instructor manual

**Scope:** Cambridge 9618 2027–2029 version 3, §§16.1–16.2, printed p.35. Six 60-minute lessons in official order. This is original classroom material, not Cambridge-endorsed assessment. Topic 16 belongs to Paper 3 Advanced Theory; programming here is an explanatory model. Paper 4 is the programming Practical.

## Preparation and access
Download and extract the repository ZIP, open the root index.html launcher in a browser and select Topic 16. GitHub shows HTML source instead of executing it. No internet, server, fonts or external slide library is required for the deck. Use Python 3.10+ for the standard-library-only labs. Print the reading/trace tables for learners without a device. Give verbal descriptions of every diagram and write stack order explicitly. All notes, solutions, tests and answers are public: use a separately controlled assessment copy when needed.

Read [student reading](reading.md), [pre-class](pre-class.md), [practicals](practicals.md), [assessment](assessment.md) and [mark guidance](mark-scheme.md) before delivery. Models never create processes, change memory mappings, access disks or execute arbitrary source. Do not demonstrate thrashing by exhausting a learner's machine. Use bounded reference strings instead. Keep real credentials and personal data out of examples.

## Prerequisite diagnosis
Expect AS knowledge of OS services, CPU/registers/interrupts, arrays/queues/stacks, integer division/remainder and basic language translators. Pre-class feedback identifies gaps. If learners equate a program with a process, model two executions with separate data before scheduling. If they confuse a stack with a queue, physically trace 8 3 - before introducing larger RPN expressions. Use the stated toy grammar, not familiar Python identifiers, during BNF tasks.

## Lesson 1 — OS purpose and processes (slides 1–6)
- 0–5 min: independent retrieval from pre-class Q1–2; separate a resource from a service.
- 5–13: model a file-open operation through UI, OS service, driver and hardware. Learners explain what is hidden and what can still fail.
- 13–23: role-play two instances of one editor; assign separate PC/register/data cards. Explain multitasking versus multicore parallelism.
- 23–35: draw ready/running/blocked with cause-labelled arrows. Give timer expiry, I/O request and I/O completion event cards; pairs position each card.
- 35–48: narrate the kernel's interrupt-handling path, saving/restoring context and choosing ready work. Distinguish a timer interrupt from a device completion interrupt.
- 48–56: quiz 1–5; insist on an event and a resulting state, not a memorised state list.
- 56–60: exit ticket: explain why a completed I/O wait leads to ready, not necessarily running.
**Misconceptions:** ready does not mean using the CPU; a blocked process cannot be selected simply because its priority is high; a context switch is not a function call. **Support:** supply partially labelled diagrams. **Stretch:** explain when handling an interrupt need not select a different process.

## Lesson 2 — Four scheduling routines (slides 7–12)
- 0–6: retrieve process states; make explicit that today's jobs have one CPU burst and no I/O.
- 6–13: define arrival, burst, completion, turnaround, waiting and first response. State zero overhead and tie conventions.
- 13–25: groups draw FCFS then non-pre-emptive SJF for A(0,5), B(1,2), C(2,1). Compare with slides 8–9.
- 25–35: introduce SRT; stop at every arrival. At time 2, B and C tie; use earlier arrival. Ask why future arrivals cannot run early.
- 35–43: enact round robin with quantum 2 and a visible FIFO queue. Arrivals at slice boundaries join before the expired job is requeued.
- 43–55: practical 1; check traces before code. Compare a metric and a limitation, not just which total is smaller.
- 55–60: quiz 6–9; select a policy for a stated workload and justify its trade-off.
**Misconceptions:** SJF is not automatically pre-emptive; SRT compares remaining rather than original burst; RR is not a deadline guarantee. **Support:** provide ready-queue snapshots. **Stretch:** add a stated switching cost and explain why the ideal ranking may change, without pretending the reference function models it.

## Lesson 3 — Memory management (slides 13–20)
- 0–7: retrieve quotient/remainder and explain logical versus physical address.
- 7–17: complete the 900-byte address example using 256-byte pages. Check first/last offsets.
- 17–27: narrate a page fault and possible dirty-victim write, table update and instruction restart. Connect blocking and completion interrupts to lesson 1.
- 27–37: compare segmentation base/limit with paging fixed sizes. Use an offset equal to length as a rejected boundary case.
- 37–48: practicals 2–3: trace FIFO and LRU before invoking the functions. Make hit handling explicit.
- 48–56: analyse alternating pages with one frame; recommend fewer concurrent working sets or suitable extra memory using evidence.
- 56–60: quiz 10–13; exit ticket explains why a shorter quantum does not cure thrashing.
**Misconceptions:** virtual memory is not fast additional RAM; page fault is not always an illegal address; more processes can reduce throughput; LRU does not always beat FIFO on every finite string. **Support:** page/frame cards and a base/offset ruler. **Stretch:** distinguish physical-frame placement from the policy-order list in the lab.

## Lesson 4 — Translation stages (slides 21–26)
- 0–6: contrast source, tokens and executable target; recall the AS translator distinction.
- 6–15: compare an interpreter executing a representation with a compiler producing a target artefact. Avoid a universal one-line-at-a-time claim.
- 15–27: tokenise total := count + 12; distinguish lexeme, token class and symbol information. Identify an invalid character in the toy language.
- 27–38: parse grouping in (7+2)*3, then reject 7+*2 despite its valid individual tokens.
- 38–48: show illustrative stack-target generation and constant folding; discuss a side-effect example that must not be removed.
- 48–56: practical 4 token activity and quiz 14–16.
- 56–60: exit ticket assigns an example problem to lexical, syntactic, semantic or logical reasoning.
**Misconceptions:** compilation does not prove a program's intended result; a symbol table is not executable; real implementations may interleave stages or use intermediate forms. **Support:** coloured token cards. **Stretch:** explain why floating-point rewrites need language-specific assumptions.

## Lesson 5 — BNF and syntax diagrams (slides 27–31)
- 0–7: distinguish terminals/non-terminals/alternatives and a production arrow.
- 7–18: derive 201 in the tiny number grammar, labelling every replacement; reject empty input and 203 using the stated alphabet.
- 18–30: develop the name grammar with mandatory initial A/B and tail A/B/0/1. Check A, AB10, 0A and A_1.
- 30–42: draw the equivalent entry–LETTER–junction diagram with a tail loop and exit. Learners narrate routes for B01.
- 42–53: practical 4 grammar activity; pairs exchange a near-miss string and justify admission/rejection. The recogniser is evidence for examples, not a substitute for a derivation.
- 53–60: quiz 17–18; exit ticket explains how an entry-to-exit bypass changes the language.
**Misconceptions:** angle-bracketed category names are not literal source text; a loop cannot be traversed against its arrows; the empty string is not implicitly allowed. **Support:** partially completed derivations. **Stretch:** prove that the recursive BNF and diagram have the same first-character and repetition rules.

## Lesson 6 — RPN and synthesis (slides 32–36)
- 0–7: retrieve stack order and distinguish subtraction's left and right operands.
- 7–18: compare RPN for (7+2)*3 and 7+(2*3), then trace 8 3 - 2 *.
- 18–28: diagnose underflow, extra operands, unknown tokens and zero division. Keep error kinds distinct.
- 28–42: practical 5; learners write tests before implementation and review operand order.
- 42–51: synthesis: follow result := (8-3)*2 through tokenisation, grammar, target/RPN and OS execution; identify which layer manages process states.
- 51–57: quiz 19–20 and a short policy/address/grammar retrieval circuit.
- 57–60: set post-class tasks and explain assessment conditions and feedback plan.
**Misconceptions:** RPN is not evaluated by normal infix precedence; non-empty final stack is not sufficient; public answers are not a secure closed test. **Support:** two-colour operand cards and a stack column. **Stretch:** compare exact integer operations with floating-point division limits.

## Component-to-evidence map
| Official component (paraphrased) | Teaching | Practice/check | Assessment |
|---|---|---|---|
|16.1 resource use and UI abstraction|slides 1–2, reading 1–2|pre 1–2, quiz 1–2|Q1(a,b)|
|Processes, multitasking, states|3–5|pre 3, quiz 3–4, post 1|Q1(c)|
|Kernel, interrupts and low-level scheduling|6,19|quiz 5, post 1|Q1(d)|
|FCFS, SJF, SRT, RR and trade-offs|7–12|lab 1, quiz 6–9, post 2|Q2 plus formative traces for SJF/RR|
|Virtual memory and paging|13–15|lab 2, quiz 10–11|Q3(a)|
|Segmentation and comparison|17|lab 2, quiz 12|Q3(b,c)|
|Replacement and thrashing|16,18–20|lab 3, quiz 13, post 3|Q3(d,e)|
|Interpreter and compiler stages|21–26|lab 4, quiz 14–16, post 4|Q4|
|BNF and syntax diagrams|27–31|lab 4, quiz 17–18, post 5|Q5|
|RPN evaluation|32–34|lab 5, quiz 19–20, post 6|Q6|
|Connected explanation and model limits|35–36|all lab reflections, post 7|reasoning throughout|

## Assessment and follow-up
Use the original [40-mark assessment](assessment.md) after lesson 6, suggested 65 minutes without a calculator. Record marks by component rather than claiming Cambridge grade boundaries. Use [separate marking guidance](mark-scheme.md), accept technically equivalent explanations consistent with declared assumptions, and do not award a policy name alone for a justified recommendation. Return one specific correction and one new transfer example per learner. Re-teach using the map above, then give a fresh trace rather than the same memorised numbers. An assessment sample does not test every detail: SJF/RR practical and formative evidence must also be retained.

## Validation and limitations
From repository root run python -m unittest discover -s topics/16-advanced-system-software -p 'test_*.py' -v, then python tools/validate.py. The read-only workflow also compiles Python. The reference has 28 test methods including bounded exhaustive cases; these do not prove all possible workloads correct. No model is a real kernel, compiler, paging device or unrestricted language interpreter. External resources require internet and their availability may change. Use [resources](resources.md) for official scope and primary extensions.
