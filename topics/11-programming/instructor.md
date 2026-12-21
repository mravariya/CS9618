# Topic 11 — Instructor manual
Original six-lesson sequence, 60 minutes each. AS Paper 2, 2027–2029 version 3; teach 11.1 before 11.2 before 11.3. This is a local plan, not Cambridge's scheme of work. Use [reading](reading.md), [slides](slides.html) and [practicals](practicals.md) together. Paper 3 is Advanced Theory; Paper 4 is the programming Practical.

## Preparation and safeguarding
Download/extract the full repository and open ../../index.html, then Topic 11. GitHub previews source. Python 3.10+ standard library is sufficient; no pip, network, personal data or files needed. Use synthetic visitor counts and simulated input streams. Check one machine can run the command below. Pair a driver with a tracer and swap roles halfway. Print pseudocode as well as code: passing Python tests is not a Paper 2 notation assessment.

Public answers cannot be hidden. Remove solutions.py, test_solutions.py, mark-scheme.md, the quiz answer section, slide reveals/teacher notes, and feedback sections from closed-assessment handouts. Supply student copies separately; do not promise secrecy through a collapsed disclosure.

## Lessons
### 1 — 11.1 Design translation and state (slides 1–6)
0–6: retrieve types and assignment from Topic 10; ask whether declaring Total supplies a value. 6–16: model the negative-units flowchart, narrating each arrow and branch label. 16–26: pairs translate the visitor-charge structured English; insist that declaration, input, calculation and output remain distinct. 26–41: Lab 1; tracer predicts cost for 3 adults/2 children before driver runs code. 41–53: compare independent translations and test zero/negative counts. 53–60: quiz 1–4 and exit explanation of old/new state in X ← X+2.

Pedagogy: use a labelled storage box, physically replacing its card only after evaluating the right side. Misconceptions: equality is assignment; declaration initialises a value; Python's uppercase constants are enforced. Intervention: contrast three separate operations and show the language distinction. Support: supply a partially ordered statement bank. Stretch: translate the flowchart's invalid branch without performing the charge calculation.

### 2 — 11.1 Expressions and supplied routines (slides 7–12)
0–6: recall assignment trace. 6–17: model DIV/MOD, compound ranges, precedence and divisor guard. 17–27: read a supplied routine interface before calculating its result; demonstrate one-based MID versus exclusive Python slices. 27–45: Lab 2, with ASCII contract and leading-zero discussion. 45–54: peer review normal/invalid tests, then explain the RAND interval example without requiring an unpredictable output. 54–60: quiz 5–8 and a new supplied-function exit calculation.

Misconceptions: OR means "between"; int(input()) guarantees valid input; every pseudocode function uses Python indexing. Use age 10 and the expression (Age>=12) OR (Age<=17) as a counterexample. String routines are supplied in examinations; do not drill an unsupported recall list. Support: colour start/count and start/stop separately. Stretch: explain why converting an identifier to INTEGER can destroy display information.

### 3 — 11.2 Selection (slides 13–18)
0–7: retrieve a Boolean range. 7–18: trace nested weight bands at 2 and 5. 18–29: contrast a CASE menu with conditions on separate variables. 29–45: Lab 3; role-swap after implementing nested selection. 45–54: inspect failure-provoking values just above each boundary and an unsupported menu choice. 54–60: quiz 9–11 and justify CASE versus IF in a new example.

Misconceptions: two independent IFs necessarily mean exclusive alternatives; ELSE always belongs to the visually nearest test regardless of block endings. Annotate matching ENDIFs and use an overwrite trace. Support: provide a decision tree with gaps. Stretch: restructure without changing equality cases or express surcharge.

### 4 — 11.2 Iteration (slides 19–24)
0–7: predict how many times a body runs. 7–20: model FOR totals and WHILE sentinel priming read. 20–30: reverse the mistaken UNTIL condition; compare zero versus at-least-one execution. 30–47: Lab 4's three small functions, deliberately including first-sentinel and invalid-attempt streams. 47–55: explain finite simulation exhaustion and review nested-loop reset placement. 55–60: quiz 12–15 and a loop-choice justification.

Misconceptions: inclusive pseudocode bounds equal Python range stop; sentinel belongs in sum; UNTIL repeats while true; every loop must run once. Trace -1 first and 4,0,6,-1 side by side. Never demonstrate an actual unbounded keyboard loop without a stop plan. Support: provide a trace table with Input/Total/Count/next action. Stretch: rewrite REPEAT as an initial body plus WHILE NOT condition, preserving invalid retries.

### 5 — 11.3 Interfaces and storage (slides 25–30)
0–7: retrieve loop contracts. 7–20: compare ShowHeading procedure with Charge function, placing a returned value directly in an expression. 20–33: act out BYVAL copy versus BYREF caller storage with separate parameter/argument cards. 33–48: Lab 5's mean and add_to_box; explicitly distinguish Python's object-sharing semantics. 48–55: label header/interface/parameter/argument/result in peer explanations. 55–60: quiz 16–18 and explain Credit/Extra output.

Misconceptions: OUTPUT equals RETURN; formal parameters are fixed caller names; Python integer arguments can be switched to BYREF by a keyword; every function can print instead of return. Support: provide an interface template with input domain, result, side effects. Stretch: choose a pure returned-balance function instead of mutation and justify its testability.

### 6 — 11.3 Composition, efficiency and transfer (slides 31–36)
0–7: retrieve BYREF trace. 7–17: model report composition and guard the empty mean. 17–27: critique two-pass versus single-pass processing; count traversals rather than claim all short code is fast. 27–42: complete Lab 5 integrated report and challenge, run tests, examine one deliberately broken loop. 42–52: quiz 19–20, peer moderation against the criterion "preserves behaviour and reduces unnecessary work". 52–60: assessment briefing and reflection. Set the 50-minute [assessment](assessment.md) as a separate supervised period; it is not squeezed into eight minutes.

Support: compose supplied routine headers first, then fill bodies. Stretch: create a new valid input stream that exposes a plausible faulty solution. Feedback should distinguish specification errors from syntax and avoid awarding code-test success for an unattempted written explanation.

## Component evidence map
| Section requirement | Slides / reading | Practice / checks | Summative evidence |
|---|---|---|---|
| 11.1 flowchart/structured English translation | 1–3; design translation | pre-class 2; Lab 1; quiz 1–2 | Q1a,b |
| 11.1 constants, variables, assignment, arithmetic/logical I/O | 4–9; state/expressions | Labs 1–2; quiz 3–6 | Q1b,c; Q2a |
| 11.1 supplied/built-in/library routines | 10–12; interfaces and strings | Lab 2; quiz 7–8 | Q2b,c |
| 11.2 IF/ELSE/nested IF/CASE | 13–18; selection | Lab 3; quiz 9–11 | Q3a,b |
| 11.2 count-, pre- and post-condition loops; justify choice | 19–24; iteration | Lab 4; quiz 12–15 | Q4a,b,c |
| 11.3 procedures incl. zero/multiple parameters | 25–27; decomposition | Lab 5; quiz 16 | Q5a,b |
| 11.3 parameters by value/reference | 28–30; storage trace | Lab 5; quiz 17–18 | Q5a,b |
| 11.3 functions in expressions and terminology | 26–27,31–32 | Lab 5; quiz 16,19 | Q5c; Q6a |
| 11.3 efficient pseudocode | 33–36; efficiency | Lab 5 challenge; quiz 20 | Q6b |

## Assessment and feedback protocol
Use [marking guidance](mark-scheme.md) for the original 40 marks; accept equivalent correct algorithms, not exact wording. First mark independently, then moderate a boundary script. Record misconception categories: translation, state, Boolean boundary, termination, interface. Return one actionable target and one short reattempt, e.g. re-trace -1 first rather than "revise loops". Suggested local intervention thresholds (not Cambridge grade boundaries): under 20 revisit modelled traces, 20–29 targeted reattempts, 30+ transfer/challenge with explanation. Do not infer an official grade from this test.

## Read-only checks
From repository root: python tools/validate.py. It checks local links, required candidate files, offline slide assets and runs each topic's tests separately. To focus here: python -m unittest discover -s topics/11-programming -p 'test_*.py'. There are 28 named reference test methods; some contain multiple cases. These do not exhaust all inputs or mark prose. For students, change import solutions as s to import starter as s in a separate working copy after implementation. Do not change the repository workflow to make a candidate pass.

## Sources and scope
Official version 3 PDF pp.29–30 and 2027–2029 pseudocode guide were read on 21 December 2026. See [resources](resources.md) for official links and checked free teaching extensions. All local questions and guidance are original. No official paper is mirrored. Scope excludes later recursion/OOP demands; optional lab robustness is clearly a model contract, not a newly asserted exam requirement.
