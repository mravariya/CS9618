# Topic 16 — After class and retrieval feedback

Allow 45–60 minutes. Work without notes first, then use the feedback to correct reasoning. Save traces and small synthetic test cases, not screenshots of personal system activity.

## Tasks
1. Draw the three-state process model. Label dispatch, time-slice expiry, I/O request and I/O completion. Add what the kernel saves during an interrupt-driven context switch.
2. Trace FCFS, non-pre-emptive SJF, SRT and RR quantum 2 for A(0,4), B(1,1), C(2,2). Ties use arrival then input order. Endpoint arrivals join RR before the expired job. Assume one CPU, one burst, zero overhead, no I/O. Compute B's ready waiting time for each.
3. With two frames and references 1,2,1,3,2, trace FIFO and LRU. Explain why their hit rules differ. Explain how frequent faults can reduce useful throughput in a larger concurrent workload.
4. Give one lexical error, one syntax error and one logically wrong but compilable program fragment. Explain why constant folding may be safe while deleting unused input may be unsafe.
5. Using <name> ::= <letter> | <name><tail>, <letter> ::= A | B, <tail> ::= <letter> | 0 | 1, derive B10. Draw an equivalent syntax diagram. Reject an empty name and 0B with reasons.
6. Write RPN for (20-6)/2 and for 20-(6/2). Evaluate both using full stack traces. Give two different malformed RPN strings and explain the failures.
7. Reflection: identify one assumption made by each of the five labs. For each, say what additional state/check would be needed to remove that assumption.

## Feedback
1. Ready→running on dispatch; running→ready on pre-emption; running→blocked on an I/O wait; blocked→ready on completion. These are four cause-labelled arrows in this simplified three-state model. Do not invent a blocked→running arrow. Save/restore PC, relevant registers and process status; select eligible ready work.
2. FCFS: A0–4 B4–5 C5–7; SJF: A0–4 B4–5 C5–7; SRT: A0–1 B1–2 C2–4 A4–7; RR2: A0–2 B2–3 C3–5 A5–7. B waits 3,3,0,1 respectively. SJF cannot select a job before it arrives. Same trace on one dataset does not make FCFS and SJF identical policies.
3. FIFO: [1], [1,2], [1,2], [2,3], [2,3], three faults. LRU: [1], [1,2], [2,1], [1,3], [3,2], four faults. FIFO ages by load time, not hits; LRU ages by use. Transfers can dominate CPU progress when working sets do not fit, and blocked processes may repeatedly fault after resumption.
4. Toy lexical: @; syntax: 7 + * 2; logical: charging quantity+unit_price instead of quantity*unit_price under the intended specification. Compile-time evaluation of a permitted constant expression preserves behaviour; removing input can remove an externally visible action even if the stored result is unused. Python's lexical rules differ from the toy language.
5. <name> ⇒ <name><tail> ⇒ <name><tail><tail> ⇒ <letter><tail><tail> ⇒ B<tail><tail> ⇒ B1<tail> ⇒ B10. Diagram: mandatory LETTER then a junction offering exit or a LETTER/0/1 loop back to that junction. No entry bypass, no initial-digit route.
6. 20 6 - 2 / gives [20], [20,6], [14], [14,2], [7]. 20 6 2 / - gives [20], [20,6], [20,6,2], [20,3], [17]. 5 + underflows; 5 6 leaves two results. Other correctly explained failures accepted.
7. Examples: scheduler omits I/O→add blocked/completion events; address mapper omits protection→add access rights; replacement omits dirty pages→track dirty status and writeback; lexer/name recogniser is not general grammar parsing→add grammar-specific structure validation; numeric RPN omits variables→supply an explicit controlled environment rather than eval.

## Spaced retrieval
After two days: redraw the state model and trace 18 7 4 - /. After one week: change one arrival time and one replacement reference, predict the new traces before running code, then explain any disagreement. Corrections should name the broken assumption, not merely copy the reference output. Use the quiz for component diagnosis, not grade prediction.
