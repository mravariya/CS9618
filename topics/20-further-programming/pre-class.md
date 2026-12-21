# Topic 20 — Pre-class preparation and diagnostic

20–25 minutes. Read the introductory and low-level portions of [reading](reading.md), then skim the object/file headings. No prior Prolog installation required. Use only invented data. This is ungraded readiness evidence, not an official Cambridge test. Do not open the feedback until making a prediction.

## Before Lesson 1 (12 diagnostic points)
1. Define parameter versus local variable using a fee function. [2]
2. Trace total=0 then add 3,0,4 in order; give total after each iteration. [1]
3. M[2]=6 and M[6]=19. Distinguish address 2 from contents M[2]. [1]
4. A literal operand is 2. Should a load of that literal retrieve M[2]? Explain. [1]
5. Predict what opening an existing scratch file with w does, and contrast a. [2]
6. State why input validation should happen before changing stored state. [1]
7. Give one normal, one boundary and one invalid test for positive integer days. [3]
8. Why can a wrong output occur without a runtime exception? [1]

Bring: predictions, one uncertainty and a disposable work directory. If tasks 1–2 are difficult, revisit Topic 11 subprograms/constructs; if 5 is difficult, revisit Topic 10 files before writing. Do not redo completed teaching packs.

## Feedback — use after attempting
1. A parameter receives a caller-supplied value; a local variable is created/used within the call, for example days parameter versus fee local result. One point each.
2. 3,3,7; final 7. One point for the correct trace.
3. 2 is a location; M[2] is the value 6 stored there. One point.
4. No: immediate/literal value is 2 itself. One point.
5. w truncates existing contents on opening; a adds at end without truncating. One each. Try only in scratch storage.
6. Rejection can leave the last valid state intact; assignment first may corrupt an invariant. One point.
7. Example: 5 (normal), 1 (boundary), 0 (invalid); one each with expected accept/accept/reject.
8. A logic error, such as the wrong arithmetic formula, can run legally and return a wrong value. One point.

Use responses to form flexible support pairs, not predicted grades. Before later lessons: review the corresponding reading section and write one new question, then check it against the formative quiz. Videos in resources.md are optional, not prerequisites or verified-caption substitutes for reading.
