# Topic 15 — Instructor manual

Cambridge 9618, examinations 2027–2029 version 3; sections 15.1 then 15.2. **Paper 3 Advanced Theory**, not Paper 4. Six suggested 60-minute lessons, not official guided hours. Original explanations and assessment materials; not endorsed by Cambridge. Read [reading](reading.md) and [resource notes](resources.md) before delivery. Open [slides](slides.html) from the extracted ZIP via [launcher](../../index.html). No server or network assets are needed.

## Preparation and classroom safety
Prerequisites: Topic 3 gates/truth tables, Topic 4 registers/interrupts, binary addition and Python functions. Bring paper cards for pipeline stages and two colours for state/current output. Python 3.10+ standard library only. No actual VMs, hardware circuits, network activity, installation or parallel execution is required. Resource video viewing is optional and needs internet. Public reveals, teacher notes, tests and solutions are visible to learners: strip these and the quiz answer section from closed assessments.

Before class run the unchanged repository validator and the Topic 15 tests. A passing test suite checks finite software contracts, not the quality of written arguments, hardware timing, security isolation or actual performance. The reference uses integer bits, not Python truthiness. Give the starter and practical specification first; keep the reference separate.

## Six-lesson sequence
### Lesson 1 — RISC, CISC, registers and pipelines (slides 1–7)
0–6: retrieval from pre-class questions 1–3; distinguish an instruction from Python source. 6–16: compare load/add/store with a complex memory operation, marking each comparison as a tendency rather than a universal rule. 16–30: three desk pipeline role-play; four cards need six ideal cycles. 30–42: students draw the timing table and calculate latency/throughput; deliberately offer the wrong claim “every instruction now takes one cycle”. 42–53: Lab 1 pipeline functions and tests, or hand-trace equivalent. 53–60: quiz checks 1–4 and exit explanation of a data hazard.
Pedagogy: concrete overlap before algebra. Support: pre-labelled F/D/E grid. Stretch: unequal stages or dependencies, explaining why the formula no longer predicts reality. Misconceptions: RISC is always faster; CISC cannot pipeline; one clock per completion means one-clock latency. Correct using one counterexample and the stated model assumptions.

### Lesson 2 — Interrupts and parallel organisations (slides 8–14)
0–7: retrieve latency versus throughput. 7–19: interrupted accumulator trace; mark return location, flags and changed registers that must survive. Compare architecture-dependent entry mechanisms, including banked registers versus hardware/microcoded entry work; do not teach guaranteed RISC latency superiority. 19–31: classify four card scenarios by instruction/data streams before naming SISD/SIMD/MISD/MIMD. 31–44: Lab 2 round-robin partition and combine, comparing with contiguous partition. 44–54: simulate a grid exchange and discuss coordination/imbalance. 54–60: quiz 5–8 and a one-sentence limitation of the Python model.
Support: a two-axis classification table. Stretch: same program on independent workers can be MIMD; mixed systems need a stated boundary. MISD is uncommon; a conceptual example requires one shared data stream and diverse instruction streams. Massively parallel does not mean “no communication” or a guaranteed linear speed-up.

### Lesson 3 — Virtual machines and justified recommendations (slides 15–18)
0–8: draw host/guest boundaries from memory. 8–20: teacher models a hypervisor sharing real resources; contrast system VM, language VM and virtual memory. 20–35: Lab 3 capacity admission; use exact fit and rejection followed by a smaller request. 35–47: pairs recommend a reversible guest OS trial for a school, linking isolation/snapshots to limitations and backups. 47–55: mini-debate on physical equipment for device/timing tests. 55–60: quiz 9–10 and exit “virtual CPUs do not create cores”.
Support: layer diagram and MiB accounting grid. Stretch: explain why a no-overcommit RAM rule is insufficient for real deployment. Correct “snapshot is an independent backup”, “VMs cannot affect each other” and “allocation equals guaranteed physical capacity”. No one changes their own computer's VM settings.

### Lesson 4 — Adders and storage (slides 19–27)
0–6: gates retrieval, including multi-input gates. 6–18: half adder rows and labelled XOR/AND drawing. 18–30: full adder from two half adders plus OR; derive all eight rows and check 2×carry+sum. 30–42: NOR SR feedback equations, hold/set/reset/forbidden inputs; current versus next state. 42–53: JK table and a labelled master–slave block diagram, distinguishing the chosen clock edge from level-sensitive behaviour. 53–60: quiz 11–15; give remaining Lab 4/5 implementation as post-class work.
Support: partially completed truth tables and colour feedback wires. Stretch: derive JK next-state equation and explain why bare transparent feedback is not a complete edge-triggered design. Distinguish active-high NOR SR from active-low NAND SR; require labels rather than one unlabeled “flip-flop table”. Forbidden SR release is indeterminate, not a safe toggle.

### Lesson 5 — Boolean reasoning and K-maps (slides 28–34)
0–8: diagnose incorrect De Morgan statements using a counterexample. 8–20: factor AB+A¬B+BC to A+BC, naming laws and drawing the resulting circuit. 20–34: place a three-variable truth table on Gray-ordered coordinates; group all ones, explaining each eliminated variable. 34–46: four-variable corner group, wrapping on both axes. 46–55: Lab 4 equivalence/K-map tasks; peer-check all original rows. 55–60: quiz 16–20.
Support: printed Gray-order template. Stretch: alternative equivalent covers; compare cost only under an explicit gate model. Common errors: binary-order coordinates, diagonal groups, groups of three, including a zero, missing an isolated one, banning legitimate overlap. Test each proposed group before accepting its product term. Do not invent don't-cares.

### Lesson 6 — Evidence, assessment and response (slides 35–36)
0–5: anonymous retrieval of two lingering errors. 5–15: Lab 5 state trace and manual peer checks; compare ideal software models with real hardware. 15–50: [40-mark assessment](assessment.md), suggested 35 minutes with access arrangements set by the teacher. 50–57: selected feedback from [marking guidance](mark-scheme.md); collect misconceptions by mechanism rather than just total score. 57–60: personal correction target and assigned [post-class](post-class.md) item. If more time is needed, use a separate supervised assessment session rather than rushing drawing/reasoning.
Support: accessible enlarged grids and extra time according to centre practice, without supplying answers. Stretch: ask for explicit limits to an otherwise correct conclusion. Mark written reasoning separately from program output.

## Component and evidence map
| Scope | Main teaching | Practice | Summative evidence |
|---|---|---|---|
| 15.1 RISC/CISC, registers and pipelining | Slides 1–7; reading 1–2 | Lab 1; quiz 1–4 | Q1a–b |
| 15.1 interrupt handling | Slides 8–9; reading 3 | pre/post; quiz 5 | Q1c |
| 15.1 Flynn classes and massive parallelism | Slides 10–14; reading 4 | Lab 1/2; quiz 6–8 | Q2a–b |
| 15.1 VM concept, roles, benefits/limits | Slides 15–18; reading 5 | Lab 3; quiz 9–10 | Q2c |
| 15.2 truth tables, multi-input gates, half/full adders | Slides 19–22; reading 6 | Lab 4; quiz 11–12 | Q3 |
| 15.2 SR/JK circuits, tables, storage | Slides 23–27; reading 7–8 | Lab 5; quiz 13–15 | Q4 |
| 15.2 Boolean identities, De Morgan, simplification | Slides 28–30; reading 9 | Lab 4; quiz 16–17 | Q5a–b |
| 15.2 K-map benefits and solutions | Slides 31–34; reading 10 | Lab 4; quiz 18–20 | Q5c |

## Feedback and next steps
Use formative answers diagnostically, not as a prediction of Cambridge grades. Re-teach one mechanism: e.g. highlight what a pipeline overlaps, label an SR polarity, or trace a false K-map grouping back to a zero cell. Require students to correct the reason, not copy an answer. Tests cover the documented discrete model, with 28 methods including exhaustive finite adder/state cases and input boundaries. They do not automatically grade diagrams, algebra justifications, recommendations or massively parallel performance claims. Keep all scope claims linked to [official syllabus section 15](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf); link, never copy official examination material.
