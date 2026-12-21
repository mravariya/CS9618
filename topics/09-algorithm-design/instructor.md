# Instructor manual — Topic 9

Six suggested 60-minute lessons for sections9.1 then9.2; this is a local sequence, not an official scheme of work. Paper2 uses pseudocode: Python labs are feedback models, not replacement examination notation. Paper3 is Advanced Theory; Paper4 is the programming Practical. Refer to [assessment alignment](../../curriculum/assessment.md). Official version3 section9 and the 2027–2029 pseudocode guide were read on21 December2026. All examples/questions/rubrics here are original.

## Prepare and protect independent work
Read [reading](reading.md), [practicals](practicals.md) and [resources](resources.md). Download full repository ZIP, extract and open ../../index.html; GitHub shows HTML source, not running slides. Deck has no network assets. Test Previous/Next, arrows/Home/End, selector, answer details, notes and show-all on the classroom display. Provide reading and textual flowchart node/edge specification for learners who cannot use the diagram. Flowchart exits are labelled and meaning never relies on colour. Give keyboard users control focus; arrows are intentionally ignored inside controls. Use show-all/print for a continuous version.

Use Python3.10+ with no packages. All cases are fictional: neither delivery tariff nor club rule should make real decisions. Public teacher answers are visible in quiz feedback, pre/post feedback, notes, solutions and marking guidance. Do not distribute the complete public repo as a closed assessment handout. Public tests import reference solutions; use a private import change to test learner starter work. No live accounts, files or networks are part of these practicals.

## Component map
| Section / evidence focus | Slides | Reading / task evidence | Checks |
|---|---|---|---|
| 9.1 purpose/benefits and production of abstract models |1–4|Purpose-dependent model; Lab1|Quiz1–3; assessment1a–b|
| 9.1 decomposition into subproblems/modules |5–6|Hierarchy and interface; Lab2|Quiz4–5; assessment1c|
| 9.2 definite algorithm steps, identifiers/table, input/process/output |7–12|Tariff table and pseudocode; Lab2|Quiz6–9; assessment2|
| 9.2 sequence/selection and logic statements |11–18|Selection, grouped logic/truth table; Lab3|Quiz10–12; assessment3|
| 9.2 structured English/flowchart/pseudocode and translation both ways |19–24|Node/edge specification, original drawn flowchart, Lab2/3/5 representations|Quiz13–15; assessment4|
| 9.2 iteration |25–30|FOR/WHILE/REPEAT, sentinel trace; Lab4|Quiz16–18; assessment5a–b|
| 9.2 stepwise refinement to programmable detail |31–36|Batch levels/algorithm/progress; Lab5|Quiz19–20; assessment5c–d|

## Lesson1 — Model before coding (slides1–6)
0–6: pre-class retrieval: what does colour affect? 6–15: compare a full decorative request and the Boxes/Express pricing model. 15–25: change the purpose to label printing and identify changed relevance. 25–40: Lab1 predictions and implementation/trace. 40–51: decompose a quote, label inputs/outputs between modules. 51–57: distinguish decomposition from abstraction using two wrong examples. 57–60: exit quiz2 and4.

Hinge: omitting Express is not harmless simplification; it changes a result. If learners cannot justify retained details, return to two orders with identical box counts and different express flags. Support: a retain/omit/reason table. Stretch: a new fragile-item rule and a revised model without changing the existing test contract.

## Lesson2 — Make steps precise (slides7–12)
0–5: retrieve model and hierarchy. 5–15: contrast 'calculate a suitable charge' with definite steps. 15–26: build identifier table, distinguish input declarations, constants and assignments. 26–40: Lab2 structured English and pseudocode, teacher models only the first refinement. 40–52: compare zero/normal/upper box cases, then implement reference contract privately. 52–60: quiz6–9 and peer explanation of why Fee must be assigned before addition.

Misconception: pseudocode is Python with uppercase keywords. Require DECLARE/type, INPUT/OUTPUT and assignment arrow in written work; Python equality/assignment syntax differs. Do not over-penalise harmless formatting, but insist on semantics. Constants in the guide take literals, not expressions involving runtime input. Support: identifier-table frame. Stretch: module interface change when a discount is introduced.

## Lesson3 — State logic exactly (slides13–18)
0–7: retrieval of sequence and selection. 7–18: single/two-way IF and inclusive boundaries. 18–28: group (Age>=12) AND (Member OR GuestPass); test the wrong grouping using one counterexample. 28–43: Lab3 eight-row truth table and nested-IF equivalent. 43–53: compare expression, nested selection and a decision flowchart. 53–60: quiz10–12, exit explaining why pass alone cannot override age.

This is an invented rule, not actual eligibility advice. Comparisons produce Booleans; AND/OR operands must be Boolean. A condition such as Age>=12 AND <=18 is incomplete. Support: label AgeOK, then reason with three Boolean columns. Stretch: use NOT to express the rejected case and check against the truth table. Do not assume OR means exactly one true input.

## Lesson4 — Preserve the control flow (slides19–24)
0–5: retrieve one logic error. 5–15: symbol/edge conventions: terminal, I/O, process, decision. 15–25: turn tariff pseudocode into a flowchart; both decision exits must rejoin before OUTPUT. 25–38: reconstruct structured English and pseudocode from the original slide24 chart, without looking at the earlier code. 38–50: paired translation of a small two-way band decision. 50–57: peer trace both paths including zero boxes. 57–60: quiz13–15.

Assess directed edges and semantic equivalence, not artistic quality or a particular drawing package. A node placed below another is not enough without a connecting arrow. A diamond needs a condition and labelled exits; a merge is not another decision. Provide the reading node/edge table as an accessible alternative. Support: pre-drawn shapes with blank labels. Stretch: invert a decision condition and swap exits consistently.

## Lesson5 — Repeat without losing control (slides25–30)
0–6: trace one IF. 6–16: count-controlled inclusive range versus Python range. 16–26: pre-/post-condition differences and why loop inputs must change. 26–45: Lab4 sentinel trace before code, immediate sentinel/zero/upper boundary. 45–54: equivalent loop flowchart and no-data branch to avoid division by zero. 54–60: quiz16–18.

Hinges: zero is valid data, -1 is not added; total zero does not imply Count zero. REPEAT stops on TRUE; WHILE continues on TRUE. Infinite loops often arise because the tested state never changes. Support: columns for Value,Total,Count with one row per read. Stretch: equivalent REPEAT with sentinel excluded. Full input parsing and software testing doctrine are later-topic work; state assumptions honestly.

## Lesson6 — Refine until implementable (slides31–36)
0–5: retrieve sentinel progress rule. 5–15: refine 'pack batches' from goal to explicit state/loop. 15–32: Lab5 repeated subtraction, exact-multiple counterexample to >, corrected >=, positive-capacity precondition. 32–40: compare state relation and small grid results; passing tests is not general proof. 40–55: selected assessment practice (parts1 and3,16 marks) with short independent reasoning; administer complete40-mark/50-minute paper in a separate sitting. 55–60: error-log next action.

Do not pretend all five35-minute practicals plus a full assessment fit simultaneously without teacher planning: some coding/extensions can be completed after class. Preserve written modelling/representation evidence even if Python execution is demonstrated. Support: initialise/test/update/output scaffold. Stretch: explain why repeated subtraction is useful for seeing progress but not a universal implementation recommendation.

## Marking and feedback cycle
Use20 formative items without high-stakes grading. Students answer first, then compare feedback and explain a new example. Summative is40 marks (8+8+8+8+8), original paper and separate rubric. Classify errors as relevance, module interface, identifier/type, control logic, representation translation or refinement/progress. Re-teach that category, require a fresh response and retain the original mismatch. Public reference tests cannot assess drawn diagrams or guarantee examination readiness. No grade boundaries or Cambridge endorsement are implied.

## Gate evidence
Keep README SKELETON ONLY until all artefacts exist, candidate read-only workflow passes and committed slides render at phone/desktop widths. Commit slides last. Record actual source comparisons/workflow and rendering evidence in README, coverage and NEXT-RUN. Do not edit validator/workflow or previously completed packs to manufacture a pass. Video listings are supplementary; playback/captions and actual ZIP extraction require separate checks before being claimed.
