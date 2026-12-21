# Topic 12 — Six-lesson instructor manual

Independent original teaching for 9618 2027–2029 version 3. Checked 21 December 2026 against official printed pp.30–31, with the [pseudocode guide and official sources](resources.md). Teach **12.1 Program Development Life Cycle → 12.2 Program Design → 12.3 Program Testing and Maintenance**. AS Paper 2 requires pseudocode; Paper 3 is Advanced Theory and Paper 4 is the Practical. Do not relabel this Python modelling work as a Paper 3 practical.

## Preparation and pedagogy
Download/extract the repository ZIP and open ../../index.html locally. GitHub displays HTML source, not running slides. No server or packages are needed for the deck. Reference Python uses only the standard library, Python 3.10-compatible syntax on a supported Python installation. Synthetic bookings do not take payments or identify real people. Keep the agreed contracts visible throughout. Give students starter.py, not solutions.py; students may import their renamed work as solutions in a separate working copy. Never overwrite the teacher reference just to collect student work.

Use predict → explain → test → revise, not code-copying. Require a written expected result before execution. Give quiet individual thinking time before paired review so confident programmers do not dominate design discussion. Provide printed diagram/table alternatives and keyboard navigation; colour never carries the sole meaning. Full slide answers and teacher notes are in public HTML source. A closed assessment requires a separate handout without reveals, notes, reference code/tests, feedback or marking guidance. The 40-mark assessment is a separate 60-minute session, not hidden inside a 60-minute lesson.

## Component evidence map
| Scope strand | Lesson/slides | Student evidence | Formative checks | Summative |
|---|---|---|---|---|
| 12.1 purpose/stages and evidence | L1, 1–2 | R1/R2 and stage artefact chain | Q1–2 | 1(a) |
| 12.1 waterfall/iterative/RAD, principles, benefits/drawbacks and context | L1, 3–6 | comparative decision with downside/control | Q3–5 | 1(b) |
| 12.2 structure-chart purpose, construction, decomposition, parameters and equivalent pseudocode | L2, 7–12 | annotated hierarchy, contracts, coordinator, traces; labs 1–2 | Q6–8 | 2(a–b) |
| 12.2 state-transition purpose and interpretation | L3, 13–18 | diagram/table/history; lab 3 | Q9–10 | 3 |
| 12.3 avoiding faults; locate, identify and correct syntax/logic/run-time faults | L4, 19–21 | fault report and failing/retest pairs; lab 4 | Q11–12 | 4(a–b) |
| 12.3 dry run, walkthrough, black-/white-box, stub | L4, 22–24 | trace/review record; stub argument/call evidence | Q13–14 | 4(c), 5(a–b) |
| 12.3 integration, alpha, beta, acceptance | L5, 25–26 | real-module integration and release-test proposals | Q15–16 | 5(c–d) |
| 12.3 strategy/plan/normal, abnormal and extreme/boundary data | L5, 27–30 | independent oracles, complete cases, defect/retest log | Q17–18 | 6 |
| 12.3 continuing corrective/adaptive/perfective maintenance; analyse/amend/enhance | L6, 31–36 | R3 change analysis, lab 5 and regression evidence | Q19–20 | 7 |

## Lesson 1 — Organise development (60 minutes; slides 1–6)
0–6 retrieve pre-class answers individually. 6–16 model converting a vague workshop request into R1/R2 and measurable rejection rules. 16–26 sort analysis/design/coding/testing/maintenance evidence cards, explaining feedback between activities. 26–41 three groups each defend waterfall, iterative or RAD against a different scenario, then exchange one drawback. 41–53 individuals choose for the uncertain workshop display and write a reason plus mitigation. 53–60 use quiz Q1–5 and exit: identify the missing evidence in “the code runs”.

Teacher moves: ask what stable requirements would change in the chosen model; contrast prototype feedback with a production release. Misconceptions: iterative means repeating tests only; RAD means no planning; waterfall forbids any return; coding is the whole life cycle. Respond by asking which artefact changes after new user evidence. Support: supply stage names but not their outputs. Extend: impose absent users or formal sign-off and demand a revised argument. Success: a contextual comparison, not three definitions.

## Lesson 2 — Decompose and connect (60 minutes; slides 7–12)
0–5 retrieve R1/R2. 5–15 model a hierarchical structure chart and its arrow legend. 15–25 pairs specify input/return types and identify a pounds/minor-units mismatch. 25–37 individuals write equivalent coordinator pseudocode; trace Count=4 and Count=0. 37–52 begin labs 1–2: implement tariff, then test coordinator using the supplied stub contract. 52–60 peer-check chart/call correspondence and Q6–8. Complete lab 2 for post-class practice if needed.

Misconceptions: chart layout is execution order; every line needs a box; return and displayed output are identical; a valid flag is a seat count. Ask students to point to the caller that establishes Charge's precondition. Support: give the four leaf names and blank labelled arrows. Extend: design repeated entry without embedding loop arrows into a hierarchy. Success: inputs/outputs agree across chart, headers, calls and trace; invalid count cannot reach Charge. Dependency injection in Python is a convenient test seam, not required Paper 2 notation.

## Lesson 3 — Document state-dependent behaviour (60 minutes; slides 13–18)
0–6 distinguish module versus state. 6–17 model the initial AVAILABLE state and event-labelled arrows. 17–29 pairs construct all twelve known state/event entries; exchange and challenge one unshown event. 29–42 implement lab 3 transition and history functions. 42–52 compare happy-path and pay-before-hold histories, including the initial state. 52–60 Q9–10 and a brief explanation of why both charts are useful.

Misconceptions: pay always confirms; state is a function name; an absent arrow means terminate; final result alone establishes the path. Require an explicit policy: known disallowed event retains state, unknown names raise ValueError. Support: provide state names and ask only for arrow labels first. Extend: add a new cancellation policy on paper, identify affected tests before coding. Success: a complete diagram/table agreement and history length events+1. The model has no real payment, timing service or refund rule; do not imply it does.

## Lesson 4 — Expose, locate and repair (60 minutes; slides 19–24)
0–7 classify three short faults. 7–18 model reproducing the wrong addition tariff and empty-mean failure, distinguishing symptom and underlying cause. 18–30 lab 4: dry-run [2,4,9], [], [0], then correct the supplied defective expression. 30–40 paired walkthrough of a peer algorithm; reviewer records one assumption. 40–51 derive black-box partitions and white-box branches, then discuss the stub test from lab 2. 51–60 Q11–14 and retest evidence.

Misconceptions: no exception means no fault; exception handling automatically repairs the rule; a walkthrough is just running code; branch coverage proves all values. Have learners predict before execution and keep the failing observation. Support: provide trace column headings. Extend: identify an input that exposes len(waits)-1 as logic and one that causes run-time failure. Success: category, location, amendment and independent expected result are all present. Never mark a changed expected value as a repair of incorrect code.

## Lesson 5 — Build a defensible test plan (60 minutes; slides 25–30)
0–5 retrieve isolation versus integration. 5–16 use real quote+charge to expose the interface seam. 16–27 role cards distinguish developer alpha, external beta and customer acceptance without pretending they are data types. 27–42 groups draft strategy then six concrete cases for counts, including wrong type and both boundaries. 42–53 swap plans; challenge expected results using faulty strict inequalities and record one simulated failure/retest. 53–60 Q15–18 and exit: one untested risk.

Misconceptions: beta means final acceptance; a strategy is only a table of values; 13 is a valid upper extreme for 1–12; “pass” can be filled before execution. Support: give case fields and one normal example. Extend: test every state/event pair while explaining why event sequences still matter. Success: cases identify requirement, reason, input and expected outcome; actual remains blank until observed. State clearly that this model does not test storage durability, concurrent bookings or actual payments.

## Lesson 6 — Maintain responsibly (60 minutes; slides 31–36)
0–7 retrieve purpose-based maintenance categories. 7–18 classify the faulty upper limit, changed platform format and newly requested membership rate, justifying each. 18–35 lab 5: analyse existing code, add R3, preserve default caller behaviour, run regression. 35–46 peers inspect the change note: requirements, design, interface, code, test and documentation impact. 46–54 produce a requirement-to-evidence chain. 54–60 Q19–20 and identify the most revealing unresolved test. Schedule assessment separately.

Misconceptions: every post-release change is corrective; new requirements can silently replace old tests; adding a discount permits weaker validation. Support: supply baseline/non-member examples before the new branch. Extend: test all twelve valid counts under each membership setting and justify what this still does not prove. Success: member price is new, non-member behaviour is retained, invalid data are rejected, documents and tests reflect both. Classify by motivation, accepting a reasoned primary category when a change has several effects.

## Checking and feedback
Run from repository root: `python -m unittest discover -s topics/12-software-development -p 'test_*.py' -v`; repository-wide read-only checks: `python tools/validate.py`. The 28 methods check selected reference contracts, all old non-member counts for one regression property, and representative paths. They do not execute student written pseudocode, grade diagrams or prove every input/sequence. Use the component map for manual review. Reteach when a learner cannot explain why an input is revealing, even if their code passes. Use quiz feedback diagnostically; do not invent Cambridge grade boundaries for the original 40-mark assessment.
