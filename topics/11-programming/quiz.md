# Topic 11 — Twenty formative checks
Original checks. Use 1–4 after lesson1,5–8 after lesson2,9–11 after lesson3,12–15 after lesson4,16–18 after lesson5,19–20 after lesson6. Ask for a reason or trace, not only a letter. Answers below are teacher-only for handouts.

## Questions
1. A flowchart decision N<0 sends Yes to an error output and No to R←4*N. Where does the multiplication belong in pseudocode?
2. Structured English says read two counts, calculate a charge, display it. Name the four distinct kinds of statements needed, including preparation of names.
3. With X=6, trace X←X+3 then X←X*2.
4. Explain why CONSTANT Rate=4 is preferable to repeating4 without a name. Does uppercase enforce a constant in Python?
5. Evaluate 17 DIV 6,17 MOD 6 and17/6 (a fraction is acceptable).
6. Does (Age>=12) OR (Age<=17) select only12..17? Give a counterexample and repair it.
7. Supplied Clip(N,L,H) returns the nearest endpoint if N lies outside L..H and N otherwise. Find Clip(14,2,9)+1.
8. Supplied MID(S,P,N) selects N characters starting at one-based P. Find MID("uv39",2,2) and its Python slice.
9. Weights<=2 cost5; above2 through5 cost9; above5 cost14. What do2 and5 cost before extras?
10. Why can two independent overlapping IF statements produce a different result from nested IF/ELSE?
11. For a menu keyed by one character, justify CASE and identify the role of OTHERWISE.
12. FOR I←1 TO4 adds I to Total initially0. Give each new Total and the final value.
13. A sentinel loop receives -1 first. How many body executions should a pre-condition design have, and what is its initial total?
14. To accept integer choices1..5, should REPEAT stop on (Choice>=1) AND (Choice<=5), or its negation? Explain.
15. Choose a loop for exactly eight measurements and a loop for an unknown-length sentinel stream. Give different reasons.
16. A routine prints a heading; another calculates a charge used in an expression. Which is a procedure, which a function, and why?
17. In Charge(3,2), formal parameters are Adults and Children. Identify one parameter and one argument; what happens if argument order is reversed?
18. Credit=8, Extra=3. A procedure adds BYVAL Amount to BYREF Balance and then sets Amount to0. After CALL AddCredit(Credit,Extra), give both caller values.
19. A function uses OUTPUT Result but never RETURN. Why can the caller not safely use its printed text as the function's numeric result? Relate header to interface.
20. An algorithm traverses the same readings once to sum and again to count. Propose a clearer efficient alternative and its empty-input guard.

## Teacher answers and diagnostic follow-up
1. In ELSE/non-negative branch only; do not execute it for the invalid branch. Ask the learner to follow the labelled No arrow.
2. Declarations, INPUT, assignment/calculation and OUTPUT. Declaration is not input or initialisation by itself.
3.9 then18. A final answer12 suggests reuse of the original state; use a storage-box trace.
4. It communicates meaning and centralises change; no, Python uppercase is only a naming convention.
5.2,5,17/6. Remainder5 is not a fractional quotient.
6. No: Age20 satisfies the first alternative, Age10 the second. Use AND to enforce both bounds.
7.10. The routine result is9; the enclosing addition is separate.
8."v3", s[1:3]. Start/count and start/exclusive-stop are different interfaces.
9.5 and9. Ask for values just above each limit to check inclusivity.
10. Both tests can execute and the later assignment can overwrite the earlier; IF/ELSE chooses one branch. Require a concrete trace.
11. It communicates alternatives for one selector; OTHERWISE handles unrecognised values. CASE alone is not a repetition construct.
12.1,3,6,10; final10. Python's corresponding range stop must be5.
13. Zero body executions; total0. A REPEAT body that accumulates before testing would incorrectly include the sentinel.
14. Stop on the valid conjunction; UNTIL true terminates. WHILE would repeat on the invalid condition.
15. FOR for a known fixed count; WHILE for checking the sentinel before processing, permitting zero entries. "Both repeat" is insufficient justification.
16. Heading: procedure performing a task. Charge: function supplying a value in an expression. Printing is an effect, not a returned numeric value.
17. Adults is a parameter,3 is an argument. Order determines which value becomes adult/child count; reversed arguments can change the result.
18. Credit11, Extra3. Balance accesses caller storage; Amount is a separate value.
19. OUTPUT displays; RETURN transfers a result to the call expression. A header states name/parameters/result type; interface also documents their meaning, valid inputs and effects.
20. Accumulate total and count in one pass before the sentinel, then divide only for positive count. For zero count report no readings/undefined mean; do not divide by zero.

Remediate one misconception with a fresh value, then ask for an independent reattempt. This quiz is diagnostic, not an official examination paper.
