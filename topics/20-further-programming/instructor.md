# Topic 20 — Six-lesson instructor manual

Independent original plan: six lessons of 60 minutes, not Cambridge-mandated hours. Teach §20.1 before §20.2. Official [version 3 syllabus, printed p.38](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) checked directly on 21 December 2026. [Component guidance](../../curriculum/assessment.md): Paper 3 Advanced Theory; Paper 4 Practical excludes low-level and declarative programming. Do not turn toy notation or a Python join into claims of actual assembly/Prolog execution.

## Readiness and classroom setup

Prerequisites: Topics 10–12 records, subprograms, text files and testing; Topic 13 file organisation; Topic 19 algorithm contracts, traces and data structures. Check the pre-class diagnostic before assigning groups. Learners who cannot trace parameters need a short supported procedural example before inheritance. Use an extracted repository ZIP and open index.html, then the Topic 20 deck; GitHub displays HTML source. Python 3.10+ and the standard library suffice. Give each learner a disposable directory; never demonstrate w/wb over existing personal files. No accounts, internet, packages or live personal data are needed for labs.

Bring mini-whiteboards, a grid of address/content cards, separate class/instance cards and fixed-width paper record strips. Offer text explanations of every diagram and allow written rather than spoken responses. Learners can increase browser zoom and scroll long slides. Keyboard navigation ignores focused controls, avoiding interference with select menus and feedback summaries. Actual assistive-technology/printing suitability should be checked for the class rather than assumed from markup. Answers/tests are public: distribute only selected student files during assessment.

## Scope-to-evidence map

| Scope, in order | Slides / reading | Practice and checks | Assessment | Components |
|---|---|---|---|---|
| 20.1 low-level + all five addressing modes | 1–7; low-level reading | Lab 1; quiz 1–5; tests 1–6 | Q1 / 8 | P3 only |
| 20.1 procedural variables, constructs, subprograms | 8–9; procedural reading | Lab 1; quiz 6–7; test 7 | Q2 / 4 | P3/P4 |
| 20.1 class design, instances, state, methods | 10–12; OOP reading | Lab 2; quiz 8–10; tests 8–9,12 | Q3(a,b) / 5 | P3/P4 |
| 20.1 inheritance, polymorphism, aggregation | 13–16 | Lab 2; quiz 11–12; tests 10–11 | Q3(c,d) / 5 | P3/P4 |
| 20.1 declarative facts, rules, goals | 17–20; declarative reading | Lab 3; quiz 13–14; tests 13–15 (model only) | Q4 / 6 | P3 only |
| 20.2 modes, records, serial/sequential processing | 21–26 | Lab 4; quiz 15–17; tests 16–23 | Q5(a,b) / 4 | P3/P4 |
| 20.2 random files, record offsets/updates | 27–29 | Lab 5; quiz 18; tests 25–28 | Q5(c,d) / 4 | P3/P4 |
| 20.2 exceptions, appropriate handling/cleanup | 30–36 | Labs 4–5; quiz 19–20; tests 20,24,27–28 | Q6 / 4 | P3/P4 |

Question marks total 40 (8+4+10+6+8+4). The blend is local practice, not a miniature official paper with official weightings.

## Lesson 1 — Address is not contents (slides 1–7)

0–6: pre-class retrieval, no notes. 6–14: compare four representations of a loan decision; explain paradigm versus language. 14–27: teacher models immediate/direct/indirect using address-content cards. 27–38: pairs model indexed and relative addresses, including a negative displacement; state next-PC and word units. 38–52: Lab 1 part A, predict then execute operand resolver; extensions write three-instruction toy sequences. 52–60: quiz 1–5, explain one correction and collect exit traces.

Pedagogy: alternate fully worked examples with a nearly completed trace, then an independent one. Require a table of operand field, effective address and value before a final number. Typical errors: dereference a literal; stop indirection one level early; use current rather than next PC; allow negative Python indices. Hinge: on slide 7 at least four of five operands correct plus an explanation of why the last two match. If not, revisit cards before coding. Stretch: relocate relative code and discuss byte versus word units without asserting a universal ISA syntax.

## Lesson 2 — Structured procedures and object contracts (slides 8–12)

0–5: recall one addressing mode. 5–15: trace total_nonnegative and articulate the prefix-sum invariant. 15–24: extract validate/calculate/save responsibilities from a monolithic procedure. 24–37: model class versus two instances and an alias. 37–51: Lab 1 B then Lab 2 constructor/getter/setter; tests for invalid state and independent instances. 51–60: quiz 6–10, short paired explanation of encapsulation.

Pedagogy: live code only after pupils predict the state. Show a deliberately broken setter that assigns before checking, then repair it. Misconceptions: class means object; every name creates a new object; underscore is enforced privacy; getters/setters make any class good. Hinge: a failed update must preserve the last valid value. Support: give method signatures and state tables, not finished code. Stretch: compare validated explicit setters with a property interface while keeping the required public contracts.

## Lesson 3 — Inheritance, dispatch and aggregation (slides 13–16)

0–7: reconstruct Item's invariant. 7–18: compare is-a and has-a using a Kit and Basket; reject Basket(Item). 18–29: trace inherited constructor and overridden fee; explain super() and polymorphic call. 29–48: complete Lab 2, adding a subclass and aggregate; predict alias effects. 48–55: peer review tests 8–12 against responsibilities. 55–60: quiz 11–12 exit explanation.

Pedagogy: use object boxes and reference arrows. Draw one Item with two incoming arrows to make shallow-copy sharing visible. Misconceptions: inheritance copies a complete parent object inside each subclass; polymorphism is merely having many objects; aggregation forces shared lifetimes. Hinge: calculate total 9, then 11 after a's change, without editing Basket. Support: hand out the trace table. Stretch: propose a new Item subtype without changing total_fee; require substitutable behaviour and retained days validation.

## Lesson 4 — Declarative reasoning (slides 17–20)

0–6: contrast a command with a relationship. 6–17: introduce atoms/variables/facts, supplied fictitious club data. 17–30: build a rule with a shared Club variable, then trace bindings. 30–43: Lab 3 paper facts/rules/goals and fixed Python relational model. 43–53: diagnose an unlinked-variable rule, add a second answer and a failing goal. 53–60: quiz 13–14 and write a two-binding explanation.

Pedagogy: draw a join between the two club columns; let pupils physically link identical values. Do not require a Prolog installation. Optional SWI-Prolog work may run only the explicitly written small example, not claim the Python helper is an interpreter. Misconceptions: uppercase identifier is a stored string; goal failure proves a universal negative; each goal has exactly one answer. Hinge: correct Club binding and two valid answers for Uma after adding easel. Support: provide a substitution table; stretch: reverse the goal and request P for drum. Reiterate exclusion from Paper 4, without deleting Paper 3 code practice.

## Lesson 5 — File contracts and ordered processing (slides 21–26)

0–7: inspect a scratch file; predict r/w/a effects. 7–18: distinguish logical record/CSV row/object and explain context-manager cleanup. 18–29: role-play arrival order versus key order, including a search that may/may not stop early. 29–47: Lab 4 roundtrip, append, malformed rows and sequential rejection. 47–55: design the merge-insert challenge on paper/new scratch output. 55–60: quiz 15–17 and a one-sentence mode safety pledge.

Pedagogy: one example, two organisations. Reject sorted assumptions when serial data arrives as 3,1,7. Require checking write targets aloud before opening w. Misconceptions: reading sequentially means the file is sequentially organised; append preserves key order; with makes output transactional. Hinge: for key 2 in 1,3,7, explain stopping at 3 and why the same stop rule fails in 3,1,7. Support: give an empty three-field CSV schema. Stretch: stream merge insertion with duplicate-key rejection, noting it is not already implemented in reference code.

## Lesson 6 — Fixed slots, failures and integration (slides 27–36)

0–6: retrieval of mode effects. 6–18: calculate offset and mark 16-byte strips; distinguish empty slot from zero quantity. 18–28: contrast syntax/runtime/logic errors and decide the recovery layer. 28–45: Lab 5 random update, missing/malformed load and neighbour-preservation tests. 45–53: classify else/finally/with and discuss partial-write risks. 53–60: quiz 18–20 plus exit map to assessment targets.

Pedagogy: update the middle paper strip without moving neighbours before writing seek code. Misconceptions: character count always equals byte count; append allows arbitrary overwrite; exception handling repairs logic errors; an empty list always means successful empty input. Hinge: offset 32 for key 3, r+b choice and a specific exception response plus cleanup. Support: supply struct format and expected size; stretch: test a corrupt stored key and propose a safe replacement strategy. Cap random files at 1000 slots to avoid accidental large allocations.

## Assessment, feedback and reteaching

Assign the original 40-mark assessment in a separate 75-minute session after the six lessons (suggested: 45 minutes theory/design, 30 minutes code/evidence). It is not fitted into the already timed Lesson 6. Low-level/declarative questions remain theory exercises. Use the separate mark-scheme.md, credit equivalent correct designs and do not award repeated statements twice. No grade boundaries or predicted Cambridge grades are implied.

Record strand-level weaknesses: addressing, contracts/OOP, declarative joins, organisation/offsets, failures. Use post-class tasks A–E for targeted retrieval after 48 hours and again after one week; these are suggested intervals, not fixed dates. Require one corrected trace and one new failing-then-passing test rather than simply copying the reference. If a learner passes tests by hard-coding fixture values, change invented data and ask for a verbal invariant. Tests sample behaviour, not universal correctness.

## Teacher verification and limits

Run python -m unittest discover -s topics/20-further-programming -p "test_*.py" -v from repository root and python tools/validate.py. The unchanged repository workflow compiles and validates all complete/candidate decks and tests. Deliberate starter stubs are not solutions. Use temporary storage for test runs. Free videos are optional enrichment; confirm captions, regional access and school policy before class. No playback, local ZIP extraction, actual printer or screen-reader certification is implied by a link or markup check. Gate and workflow evidence are recorded in the pack README, coverage ledger and NEXT-RUN.md.
