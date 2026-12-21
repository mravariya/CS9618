# Topic 11 — After class (35 minutes)
Attempt before consulting feedback. Use Paper 2 pseudocode for written algorithms; Python may be used to check an independent prediction.

## Student tasks
1. (5 min) Rewrite the negative-units flowchart from pre-class as declared pseudocode. State the input precondition and test both branches.
2. (6 min) A library routine Band(N,Low,High) returns TRUE exactly when Low<=N<=High. Use it in a REPEAT input loop accepting 2..6. Then replace the supplied routine with a Boolean expression without changing behaviour.
3. (7 min) Total non-negative values until -1. Write a WHILE version, including a priming input, and trace -1 first. Explain why a FOR loop is less natural when the number of entries is unknown.
4. (5 min) A CASE menu accepts 'P','R','Q'. Write its skeleton and an OTHERWISE message. Does CASE alone repeat the menu? Explain.
5. (7 min) Trace Credit=8, Extra=3 through AddCredit from reading. Identify header, parameter, argument, caller-visible change and the effect of assigning zero to Amount.
6. (5 min) Review session_report. Explain why the empty result has no numeric mean. Propose one efficiency improvement over separately summing the list and then counting it with a second traversal, preserving sentinel behaviour.

## Teacher feedback — remove for independent work
1. Declare N,R INTEGER; INPUT N; IF N<0 THEN OUTPUT "invalid" ELSE R←4*N; OUTPUT R; ENDIF. Input is an integer; negative values are handled. Tests -2→invalid and3→12 (also0→0). Do not multiply before an invalid branch if the design excludes that operation.
2. REPEAT INPUT N UNTIL Band(N,2,6). Substitute (N>=2) AND (N<=6). Assume integer input for this pseudocode. Stop on true, not false; the body occurs at least once.
3. Set Total←0; INPUT Value; WHILE Value<>-1: Total←Total+Value; INPUT Value; ENDWHILE; OUTPUT Total. For -1 first, zero body executions and total0. A fixed iteration count is not supplied, so WHILE directly expresses termination without a made-up limit.
4. CASE OF Choice with separate 'P','R','Q' alternatives, OTHERWISE OUTPUT "invalid", ENDCASE. Actions may be labelled placeholders in a skeleton. A separate iteration is needed for repeated prompting.
5. Credit becomes11; Extra remains3. Balance and Amount are formal parameters; Credit and Extra are arguments. The PROCEDURE line is the header. BYREF links Balance to Credit's storage; BYVAL Amount is separate from Extra. Rebinding Amount changes only the local value.
6. Count0 would divide by zero; None expresses that the model has no mean. Accumulate total and count in the same loop before the sentinel, then divide only for positive count. Do not include entries after -1, and do not count -1 itself.

Reflection: choose one failed prediction, explain the incorrect mental model, and produce a new counterexample. Teachers should ask for a reattempt of the underlying concept rather than a copied corrected answer.
