# Six-lesson instructor manual — Topic 10

Original local teaching sequence for 9618, examinations2027–2029 version3. **10.1 Data Types and Records →10.2 Arrays →10.3 Files →10.4 Introduction to ADTs.** AS Paper2; Paper3 is Advanced Theory and Paper4 the programming Practical. This is not an official Cambridge scheme of work. Official syllabus pp28–29 and the matching pseudocode guide were rechecked on21 December2026; links are in [resources](resources.md).

## Prepare, include and protect
Download the full repository ZIP and extract; open ../../index.html locally. GitHub previews HTML source, not a running lesson. Start with [reading](reading.md); inspect the 36 slides on the actual display. Controls include previous/next, selector, arrows/Home/End outside form controls, answer reveals, teacher notes and show-all/print. Use show-all/reading as an accessible continuous alternative; diagrams include labelled textual state tables and do not rely only on colour. Avoid claiming a ZIP extraction or media playback test unless actually performed.

Use Python3.10+, standard library only. Labs1–5 include [starter](starter.py), [reference](solutions.py) and28 [test methods](test_solutions.py). Tests import solutions, not starter: change the import only in a private learner-test copy. All file experiments use TemporaryDirectory and invented data. No network, accounts, real loan records or existing personal files are needed. Public solutions/tests, marking guidance, slide notes/reveals and feedback are visible to everyone: remove them from any closed assessment handout. Students must attempt before reveal.

Six60-minute lessons cannot contain five full35-minute practicals AND a50-minute assessment plus all explanations. Timings below deliberately assign some implementation/extensions after class. Administer the complete assessment in a separate50-minute sitting. ADT code is optional explanatory enrichment; AS10.4 does **not** require writing stack/queue/linked-list pseudocode. Required evidence includes explaining array representations and add/edit/delete traces.

## Component/evidence map
| Section and focus | Slides | Reading and practical evidence | Formative/summative evidence |
|---|---|---|---|
|10.1 scalar choice and contextual reasons|1–3|Type table; Lab1|Quiz1–2; assessment1a–b|
|10.1 record purpose, definition, instance, field storage/read/update|4–6|LoanRecord pseudocode, immutable Python distinction; Lab1|Quiz3–4; assessment1b–c|
|10.2 terminology, inclusive bounds, 1D/2D choice/declarations/processing|7–12|Grid loops/row totals; Lab2|Quiz5–8; assessment2a–b|
|10.2 linear search and bubble sort pseudocode/tracing|13–20|Complete algorithms and pass trace; Lab3|Quiz9–13; assessment2c–d; full sort pseudocode in practical|
|10.3 why files, modes, line processing, empty/blank/EOF/closure|21–26|Original READ/WRITE/APPEND algorithms; Lab4|Quiz14–16; assessment3|
|10.4 ADT definition/justification; stack and queue operations/array models|27–31|LIFO/FIFO, pointer conventions; Lab5A/B|Quiz17–19; assessment4a–c|
|10.4 linked list operations/array active+free chains; compare structures|32–36|Labelled slot table and original relinking example; Lab5C|Quiz20; assessment4d; post-class6|

## Lesson1 — Meaning before representation (slides1–6)
0–7: diagnose pre-class scalar choices; ask why code004Q is not a quantity. 7–17: contrast INTEGER/REAL/CHAR/STRING/BOOLEAN/DATE with examples and operations. 17–27: one record type, two instances; annotate mixed fields versus a uniform array. 27–40: guided LoanRecord definition, typed date input and field assignment/output; students write their own variant. 40–53: begin Lab1 validation and update-copy comparison in pairs. 53–60: quiz1–4 and an independent field-read/update exit ticket. Finish Lab1 implementation after class (about20 minutes).

Misconceptions: numeric-looking text must be INTEGER; DATE is any string; BOOLEAN is the word "False"; defining a type creates a populated record; every field changes on one update. Re-teach by asking which values/operations are permitted. Python annotations do not enforce the domain; explicit validation does. Support: field/type/reason template and predeclared skeleton. Stretch: array of a record type, not new definitions for every item.

## Lesson2 — Two indices, one clear meaning (slides7–12)
0–6: retrieve instance versus type. 6–16: label ARRAY[3:7], count inclusively, then choose 1D/2D for daily totals versus shelf/day. 16–28: declare/fill a2x3 grid; connect coordinates to physical table. 28–43: Lab2 rectangular access and row totals; predict first/last and invalid0 before execution. 43–53: write nested pseudocode loops with reset once per row. 53–60: quiz5–8, explain last-cell coordinates. Complete the Lab2 column-total challenge later only if ready.

Misconceptions: upper bound equals length; row/column can be silently reversed; Python negative indices prove negative indices are allowed in declared pseudocode arrays; repeated list rows are independent. Draw all cells and update one aliased row in a safe small demonstration. Support: loop scaffold and coordinate cards. Stretch: nonzero lower bounds and why upper-lower+1 works.

## Lesson3 — Search first, then sort (slides13–20)
0–6: retrieve bounds. 6–17: linear-search contract first position/0; dry-run duplicate and absent cases, access only inside a bounded loop. 17–29: physically compare adjacent value cards; record each bubble-sort pass. 29–39: complete original pseudocode, Temp, I+1 bound, Swapped reset and shrinking active range. 39–52: Lab3 implement/predict sort copy and snapshots; retain the input to expose mutation. 52–60: quiz9–13 and explain one pass invariant. Assign remaining Lab3 tests/trace as post-class coding (about20 minutes).

Misconceptions: search requires sort; one pass fully sorts; Found should be final loop counter; swapping without preserving a value; an already sorted list needs zero checking passes. Use a counterexample before providing code. Support: trace columns I/pair/list/Swapped. Stretch: finite small-domain oracle comparison versus general correctness, duplicates and why stable equal comparisons need no swap. Do not introduce advanced complexity as a new AS10 requirement.

## Lesson4 — Files are persistent, modes matter (slides21–26)
0–7: compare a previous program's array with a saved text file. 7–17: READ/WRITE/APPEND card sort and predict truncation. 17–28: EOF-before-read pseudocode; distinguish blank/empty/missing. 28–48: Lab4 using TemporaryDirectory only, preserve spaces/blank lines, test append and replacement, ensure validation precedes opening. 48–55: translate Python iteration/with back to explicit pseudocode open/read/close. 55–60: quiz14–16, exit ticket with three-line count including blank. Finish any file-copy extension privately after class.

Misconceptions: .strip() preserves all meaningful spaces; blank line is EOF; WRITE merely permits changes without losing old text; persistent means safely backed up. Demonstrate only invented data in temporary storage. Support: file-state before/after table. Stretch: missing versus empty exception behaviour and final-newline append limitation. No binary/random access algorithms are added to Topic10.

## Lesson5 — Specify behaviour before storage (slides27–31)
0–6: name data plus permitted operations as ADT contract. 6–17: LIFO undo, push/pop/top correction with capacity2; label logical active range and rejected overflow. 17–29: FIFO print queue; linear-array wasted-prefix problem. 29–43: circular queue role play with front next-removal/rear next-insertion/count and modulo wrap. 43–54: Lab5A/B traces and optional inspection of reference code; editing top/front is an explicitly added correction operation, not arbitrary deletion. 54–60: quiz17–19 and justify a structure using the next required removal.

Misconceptions: arrays and ADTs are mutually exclusive; a stale physical value is still active; front=rear always means empty; LIFO/FIFO acronyms alone justify a choice; middle access is native stack/queue behaviour. Keep one pointer convention on the board; contrast one-based stack Top0 with Python count-1 only when labelled. Support: separate physical cells/logical order strips. Stretch: prove count remains within0..capacity under valid operations.

## Lesson6 — Follow links and account for free nodes (slides32–36)
0–7: retrieve queue physical versus logical order. 7–20: out-of-slot-order linked table; trace Head and -1 null. 20–34: add-front/edit-logical-position/delete-middle with active/free chains; ask which predecessor changes before moving any arrow. 34–46: Lab5C trace and inspect optional array model; reuse a deleted node. 46–54: selected post-class transfer tasks and structure comparisons; full assessment is a separate sitting. 54–60: quiz20, error log and independent reasoned exit response.

Misconceptions: next means slot+1; edit logical2 means physical2; linked means unlimited; deletion only blanks data; allocation can overwrite the old head before saving its link; free node belongs to both chains. Require disjoint, acyclic chains covering capacity, and draw head changes separately from predecessor changes. Support: colour plus explicit labels (never colour alone), movable arrows, textual chains. Stretch: locating a middle position still needs traversal even when relinking itself is simple.

## Assessment and feedback cycle
Use20 formative prompts, students first then separate feedback. The original40-mark/50-minute paper has Q1 records8, Q2 arrays12, Q3 files8, Q4 ADTs12; [separate guidance](mark-scheme.md) describes credit. Full bubble-sort pseudocode is explicitly checked in Lab3 as well as teaching, rather than falsely claimed as a full summative-code item. Record type/bounds/loop/mode/order/link errors, ask a new counterexample and require revision. Reference tests cannot assess diagrams or certify examination readiness.

## Completion/verification gate
Keep README skeleton-only until all13 artefacts are committed, the unchanged read-only validator workflow passes the complete candidate, and committed slide source renders on phone/desktop with working controls. Commit slides last; then update README/coverage/launcher/NEXT-RUN with actual evidence and limits. Do not modify earlier packs or validator/workflow to create a pass. Supplementary video listings are checked resources, not evidence of playback/caption testing.
