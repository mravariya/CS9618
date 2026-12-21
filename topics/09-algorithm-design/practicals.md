# Five practicals and challenges — Topic 9

Python 3.10+, standard library only; no external packages, files, network or real decisions. These fictional fixtures support 9.1/9.2. Produce pseudocode/flowchart evidence BEFORE code: a correct Python result alone does not demonstrate Paper2 representation skills.

## Working arrangement
Extract a full repository ZIP. Open the launcher locally and this folder in a text editor. Implement starter.py in a private copy. Public test_solutions.py imports solutions; in a PRIVATE test copy change that import to starter to test the learner implementation. Unchanged public tests test the reference, not the starter. Run python -m unittest discover -s . -p 'test_*.py' -v from this folder; python solutions.py demonstrates sample outputs. Never weaken assertions to get green. Keep teacher solutions/tests/notes outside a closed assessment handout.

## Lab1 — Abstraction changes with the purpose (25 min, 9.1)
Input dictionary includes boxes, express and optional colour/label. Implement abstract_request(raw): return tuple (boxes,express), ignoring presentation details without modifying the input. Boxes must be an exact integer0..20 (bool is not accepted as a count); express must be an exact Boolean. Missing required fields, wrong type/range or a non-dictionary raise ValueError.

Predict {'boxes':4,'express':True,'colour':'blue'}→(4,True). Make two requests differing only in colour and show equal abstract output. Then explain why dropping express would lose relevant pricing information. Challenge: change the PURPOSE to label printing and specify a new model in prose; do not silently change the tested contract. Evidence: retained/omitted features with reasons, input/output contract and no-mutation check.

## Lab2 — Decompose the quote (30 min, 9.1/9.2)
Implement delivery_quote(boxes,express): three integer credits per box, plus five express credits ONLY if boxes>0. Use Lab1 validation. Draw a module hierarchy: request acquisition, validation, base calculation, surcharge, output. Write an identifier table and structured English, then pseudocode with input/process/output. The function receives typed values rather than reading the keyboard.

Predictions: (4,False)→12; (4,True)→17; (0,True)→0; (20,True)→65. State why a constant charge is different from a variable Fee. Challenge: add a proposed discount as a separately specified module/interface on paper; identify which previous tests would no longer describe the requirements. Evidence: hierarchy, two refinement levels, exact outputs, and a pseudocode explanation independent of Python syntax.

## Lab3 — Turn logic into a selection (30 min, 9.2)
Implement club_eligible(age,member,guest_pass) using the fictional rule (age>=12) AND (member OR guest_pass). Age exact integer0..120, flags exact Booleans; invalid values raise ValueError. This is a reasoning exercise, not real access approval. Use only invented ages/flags.

Construct all eight truth-table rows using AgeOK as one Boolean, then Member and GuestPass. Explain why age11 with a pass is FALSE while age12 with a pass is TRUE. Write equivalent nested IF pseudocode and a decision flowchart; compare against the single expression. Challenge: find a counterexample to ((Age>=12) AND Member) OR GuestPass. Evidence: table, counterexample, boundary prediction and agreement of representations. Do not mistake Python and/or for guide AND/OR or Python = for assignment arrow.

## Lab4 — Iterate without eating the sentinel (35 min, 9.2)
Implement summarise_counts(values). A finite sequence models successive inputs: consume exact integers0..20 until first -1, stop there and ignore the unread tail. Return (total,count,mean); for immediate sentinel return (0,0,None). Invalid consumed values and a missing sentinel raise ValueError. None is a Python convention; pseudocode should output 'No data' when Count=0. Input values after the sentinel are not read and need not be validated.

Trace 4,0,6,-1: states after data values are (4,1),(4,2),(10,3); sentinel leaves state unchanged. Expected return(10,3,10/3). Trace [-1], [0,-1], [20,-1] and [2,-1,'unread']. Draw the pre-condition loop flowchart, including the first input and the update input. Separately write a count-controlled pseudocode loop for exactly three inputs. Explain why FOR1 TO3 is inclusive while Python range(1,3) has only two values. Challenge: design an equivalent REPEAT version without accidentally including -1. Evidence: trace table, two loop representations and a termination explanation.

## Lab5 — Refine, trace, repair (35 min, 9.2)
Implement pack_batches(total,capacity) by repeated subtraction. Total exact integer0..10000; capacity exact integer1..100; reject invalid values with ValueError. Return (full_batches,remainder). The bounded range keeps this teaching loop small; a production choice of method is a separate question.

Refine 'work out batches' through two levels to: initialise, compare remaining>=capacity, subtract capacity, increment full count, repeat, output. Predict(17,5)→(3,2), (15,5)→(3,0), (4,5)→(0,4), (0,5)→(0,0). Explain the state relation total=full*capacity+remaining and why remaining must decrease. A proposed version uses WHILE Remaining > Capacity: trace an exact multiple to reveal the defect, then repair the condition. Explain why capacity0 cannot be allowed. Challenge: convert the corrected pseudocode into a labelled flowchart and compare the Python result for a small grid of inputs, without claiming the grid is a mathematical proof.

## Feedback / assessment evidence
Reference [solutions](solutions.py) and [28 test methods](test_solutions.py) provide feedback after an independent attempt. Record prediction→observed result→rule→new check for every mismatch. Add a test for a negative age and a test for the upper total boundary in a private copy. The supplied tests cover abstraction/no mutation, quote boundaries, eight logical combinations, sentinel cases and batch invariants on sampled inputs. They do not prove all inputs/representations correct, real-world tariff validity or actual eligibility. Preserve written flowchart/pseudocode evidence separately; the Python test runner cannot mark it.
