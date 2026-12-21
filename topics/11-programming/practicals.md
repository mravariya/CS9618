# Topic 11 — Five Python laboratories and challenges
Original synthetic tasks, Python 3.10+, standard library only. No accounts, network calls, personal data or persistent files. Work in a copy of [starter.py](starter.py). Predict results on paper first; complete matching Paper 2 pseudocode as specified below. [Reference code](solutions.py) and [tests](test_solutions.py) are teacher answers, not student starting points.

From root run: python -m unittest discover -s topics/11-programming -p 'test_*.py'. This tests the reference. To test students, change the test import to import starter as s in a separate working copy. There are 28 named test methods, not 28 exhaustive input domains. A passing suite cannot mark explanations or prove every possible input.

## Lab 1 — Translate a visitor-charge design (20 minutes; 11.1)
Design in structured English: accept adult and child counts; charge 7 units per adult and 4 per child; return their total. Both counts must be non-negative whole integers; reject negatives, fractions and Booleans with ValueError. Currency is integer units with no rounding or external payment. Implement ticket_cost(adults, children). Use named constants in your written pseudocode even if your first Python draft uses literals.

Write a flowchart for a separate validation branch: an invalid count leads to an error message, not a charge. Label both decision exits, translate the valid design to pseudocode and justify INTEGER. Trace 3,2→29; 0,0→0; -1,2→error. Tests 1–4 cover the reference contract. Challenge: extend a private copy with a declared group discount rule of your own, then document changed tests; do not silently add it to the original specification. Teacher checkpoint: distinguish input validation from the arithmetic itself and ask what Python input() returns.

## Lab 2 — Use supplied string interfaces (20 minutes; 11.1)
Implement code_label(text). Non-string input raises ValueError. Normalise by removing surrounding whitespace and converting to uppercase. A valid result consists of exactly two ASCII letters A–Z followed by two ASCII digits 0–9. Return (letters, integer suffix) for valid codes and None otherwise. Examples: " ab07 "→('AB',7); "A12"→None; "1A12"→None. Do not mistake a two-byte or Unicode numeric character for the explicit ASCII contract.

Supplied Python interfaces: text.strip() removes surrounding whitespace; text.upper() gives uppercase text; len(text) counts characters; text[a:b] selects zero-based positions a through b-1; int(digit_string) parses decimal digits. For pseudocode use the supplied contract MID(S,Start,Count), with one-based Start, and LENGTH(S); string routines are provided in examinations, not an extra recall burden. Explain why MID("qr58",2,2) is "r5" and Python equivalent s[1:3]. Tests 5–9. Challenge: retain a formatted two-digit suffix as an additional value in a private extension and explain why integer7 alone cannot retain "07". Teacher checkpoint: a function call has a contract and indexing convention, not merely a familiar name.

## Lab 3 — Select exactly one action (25 minutes; 11.2)
Implement dispatch(weight, express): finite positive int/float mass, Boolean express only. Reject invalid values with ValueError. At most2 costs5, above2 through5 costs9, above5 costs14; express adds3 to the selected base. Write nested IF pseudocode and trace 2/2.01/5/5.01 with express both false and true. Then implement menu_action(code): 'A'→'add', 'V'→'view', 'Q'→'quit'; anything else→'invalid'. The model returns a label and takes no real action. Write a CASE equivalent with OTHERWISE. Tests 10–15.

Challenge: explain why a two-variable pricing rule is clearer as nested IF than as one CASE selector, and supply a counterexample to an incorrect pair of independent weight IFs that overwrites the first base. Teacher checkpoint: equality at each limit must belong to exactly one band. Do not award a bare list of test inputs without expected outcomes.

## Lab 4 — Three reasons for repetition (30 minutes; 11.2)
A. count_total(n) returns 1+...+n using a loop, not the arithmetic series formula. Non-negative whole n only; reject invalid with ValueError. n=0 returns0. Translate FOR I←1 TO N inclusively into range(1,n+1). Tests 16–18.

B. sentinel_total(values) consumes a supplied sequence of non-negative whole integers up to -1. Return (sum,count), exclude the sentinel and ignore later entries. A missing sentinel or invalid earlier item raises ValueError. Do not mutate the sequence. [4,0,6,-1]→(10,3), [-1]→(0,0), [3,-1,-8]→(3,1). Write console pseudocode with a priming INPUT, WHILE and an advancing read. Explain why the simulation has a finite-stream guard. Tests 19–23.

C. first_valid_attempt(attempts) models a prompt that must happen before validation. Entries are candidate strings; accept exactly "1" through "5" and return (accepted integer, attempts consumed). Exhaustion without success raises ValueError. ["bad","0","3"]→(3,3). Implement using while True with an exit after the valid attempt; write matching REPEAT...UNTIL pseudocode, assuming integer INPUT there. Tests 24–25.

Challenge: justify each loop choice using known count, possible zero entries, or mandatory initial prompt. Show a trace that distinguishes WHILE C from REPEAT UNTIL C. Nested-loop extension: print a2-by3 grid of coordinates and predict six body executions; reset a per-row total at the correct level. Teacher checkpoint: do not run an uncontrolled live-input test; use simulation data to guarantee return or an explicit error.

## Lab 5 — Compose an explicit interface (30 minutes; 11.3)
Implement mean(total,count), add_to_box(box,amount) and session_report(values). For mean, total and count are non-negative whole integers, and count0 returns None (undefined mean); otherwise return total/count. Do not silently treat an empty mean as zero. add_to_box expects a one-item list containing a non-negative whole integer, plus a non-negative whole integer amount. Validate before mutation, add to box[0], return None. Wrong list shape or invalid values raise ValueError without altering the prior stored value. The list deliberately models shared caller storage; Python does not have a selectable integer BYREF mode.

session_report calls sentinel_total and mean and returns a dictionary with keys total, count, mean; it must not modify values. [4,6,-1]→{'total':10,'count':2,'mean':5.0}; [-1]→{'total':0,'count':0,'mean':None}. Tests 26–28 also check one mutation and unchanged input. Write a zero-parameter heading procedure, a returned-value charge function, and a BYREF/BYVAL credit procedure on paper. Label headers, formal parameters, actual arguments and returned values. Python dictionaries here are a convenient reporting container, not an added AS type declaration requirement.

Challenge: combine total/count collection in one traversal, then explain why moving an unchanging calculation out of a loop reduces repeated work without changing outputs. Offer a returned-balance alternative to mutation. Teacher checkpoint: OUTPUT is not RETURN; reassignment to a local Python integer parameter does not rebind the caller's variable. Test success does not replace a correct reference-passing trace.

## Submission and feedback
Submit predictions, original pseudocode, implementation, a test table with normal/boundary/invalid inputs and one failed prediction explained. Mark behaviour against contracts, then separately mark translation, termination, terminology and justification. Reference answers are original models, not official Cambridge marking schemes.
