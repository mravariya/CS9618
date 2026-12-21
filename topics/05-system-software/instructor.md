# Topic 5 — Instructor manual

Independent six-lesson plan for 60-minute lessons, sections 5.1 then 5.2. Main examination alignment: Paper 1, Cambridge 9618 2027–2029 version 3. Python tasks are modelling practice, not a substitution for syllabus theory or Paper 2 pseudocode. Paper 3 is Advanced Theory; Paper 4 is the programming Practical.

## Preparation, safety and access
Download ZIP, extract, open root index.html, then launch Topic 5. GitHub's HTML preview shows source. Slides have no external assets; use arrows/Home/End, selector, reveals, notes and show-all/print. Supply offline Python 3.10+ and a debugger if available. With no debugger, use a paper trace and describe breakpoint/step/variables/watch/report evidence, then demonstrate actual controls when equipment is available. Do not install unknown tools or alter devices. No real formatting, repair commands, malware, account-policy changes or unknown DLL loading.

Do not distribute solutions.py, test_solutions.py or mark-scheme.md with a closed student assessment. All are visible in this public repository: use a fresh supervised variant for high-stakes assessment. Questions and marking here are original classroom practice, not official papers or grade predictions.

## Lesson sequence
### Lesson 1 — 5.1 foundations
Slides/reading 1–6; focus: Memory/process services.

**Timing (60 minutes):** 0–5: kiosk retrieval; 5–15: layered request diagram; 15–25: worked memory accounting; 25–45: Lab 1; 45–55: process job cards; 55–60: exit explanation.

**Misconceptions:** RAM is disk; concurrency always means parallel execution.

**Response/pedagogy:** Draw where temporary data lives; use a one-core turn trace.

**Collect:** Allocation trace and two OS mechanisms.

**Support:** give a partially labelled diagram or trace and a short vocabulary bank. **Stretch:** change one assumption, predict the consequence and state the model's limit. Require mechanisms before terminology-only answers.

### Lesson 2 — 5.1 files, hardware and utilities
Slides/reading 7–13; focus: Files, permissions, drivers, maintenance.

**Timing (60 minutes):** 0–5: retrieval; 5–15: file/permission scenario; 15–25: driver and buffer diagram; 25–40: Lab 2 trace; 40–53: utility symptom cards; 53–60: justify one safe selection.

**Misconceptions:** Authentication permits every operation; formatting is a harmless cleanup; defrag compresses files.

**Response/pedagogy:** Use a read-only worksheet account and physical block cards, never live drive changes.

**Collect:** Labelled print path and symptom-to-tool reasoning.

**Support:** give a partially labelled diagram or trace and a short vocabulary bank. **Stretch:** change one assumption, predict the consequence and state the model's limit. Require mechanisms before terminology-only answers.

### Lesson 3 — 5.1 recovery and libraries
Slides/reading 14–19; focus: Analysis/repair/compression/backup/DLLs.

**Timing (60 minutes):** 0–8: classify analysis vs repair; 8–18: backup/restore demonstration; 18–33: Lab 3; 33–48: Lab 4; 48–55: DLL dependency discussion; 55–60: OS synthesis exit.

**Misconceptions:** One compressed copy is a backup; all inputs shrink; library reuse removes testing.

**Response/pedagogy:** Test round trips and deletion recovery; deliberately remove a dictionary routine.

**Collect:** Lengths plus equality, recovery record and dependency limitation.

**Support:** give a partially labelled diagram or trace and a short vocabulary bank. **Stretch:** change one assumption, predict the consequence and state the model's limit. Require mechanisms before terminology-only answers.

### Lesson 4 — 5.2 translators
Slides/reading 20–25; focus: Assembler, compiler and interpreter.

**Timing (60 minutes):** 0–5: Topic 4 connection; 5–17: compare translation paths; 17–28: error classifications; 28–48: Lab 5 timing/toy-language model; 48–55: discuss model limits; 55–60: scenario justification.

**Misconceptions:** Compiler means no errors; interpreter universally means one physical line; compiled always faster.

**Response/pedagogy:** Contrast syntax-valid wrong arithmetic and the cost crossover; qualify implementation claims.

**Collect:** Two-mode output prediction and translator justification.

**Support:** give a partially labelled diagram or trace and a short vocabulary bank. **Stretch:** change one assumption, predict the consequence and state the model's limit. Require mechanisms before terminology-only answers.

### Lesson 5 — 5.2 hybrid execution and IDEs
Slides/reading 26–30; focus: Java route, coding and presentation tools.

**Timing (60 minutes):** 0–8: retrieve translator tradeoffs; 8–20: Java route diagram; 20–32: compare IDE with translator; 32–45: prompt/syntax/folding mini tasks; 45–55: breakpoint prediction; 55–60: exit diagram.

**Misconceptions:** Bytecode is host machine code; IDE equals compiler; collapsed code cannot execute.

**Response/pedagogy:** Trace source to compatible runtime; alter editor view without changing source semantics.

**Collect:** Java diagram plus three IDE features tied to concrete benefits.

**Support:** give a partially labelled diagram or trace and a short vocabulary bank. **Stretch:** change one assumption, predict the consequence and state the model's limit. Require mechanisms before terminology-only answers.

### Lesson 6 — 5.2 debugging and synthesis
Slides/reading 31–36; focus: Evidence-led debugging and assessment.

**Timing (60 minutes):** 0–5: predict values; 5–20: debugger task in Lab 5; 20–30: formative retrieval and corrections; 30–55: independent assessment selected questions; 55–60: identify next learning target.

**Misconceptions:** A breakpoint fixes the bug; running once proves correctness.

**Response/pedagogy:** Require expected/actual state before edits and regression tests after the fix.

**Collect:** Debugger evidence and independently marked assessment response.

**Support:** give a partially labelled diagram or trace and a short vocabulary bank. **Stretch:** change one assumption, predict the consequence and state the model's limit. Require mechanisms before terminology-only answers.

## Scope-to-evidence map
| Section/component | Teaching evidence | Practice/check evidence |
|---|---|---|
| 5.1 OS need and five management roles | Slides/reading 1–9,19 | Labs1–2, quiz1–6, assessment1 |
| 5.1 formatting, virus checks, HDD defrag | 10–13 | Symptom cards, quiz7–9, assessment2 |
| 5.1 contents analysis/repair, compression/backup | 14–16 | Labs3–4, quiz10–11, assessment2 |
| 5.1 program libraries and DLL benefits/risks | 17–18 | Lab3 reuse, Lab4 analogy, quiz12–13, assessment3 |
| 5.2 assembler/compiler/interpreter and justification | 20–26 | Lab5, quiz14–16, assessment4 |
| 5.2 partially compiled/interpreted Java route | 27 | quiz17, assessment4 |
| 5.2 coding/initial error checks and presentation | 28–30 | quiz18–19, assessment5 |
| 5.2 debugger stepping/breakpoint/variables/expressions/report | 31–34 | Lab5 debug task, quiz20, assessment5 |
| Integration and model limits | 35–36 | Post-class transfer and assessment6 |

## Discussion answers and feedback
Use slide reveals and reading's worked reasoning for immediate explanations, quiz answers for retrieval and the separate marking guidance for assessment. Accept a defensible alternative utility when the learner states a relevant mechanism and limitation. Do not award an explanation mark for simply repeating the tool's name.

Practical formative rubric, per lab /8: contract and validation2; correct ordinary case2; boundary/invalid evidence2; explanation and limitation2. Maximum40 across five labs, separate from the theory assessment's40. Reference suite has27 methods covering selected cases; it is not exhaustive. Record a student's initial prediction separately from changes after seeing solutions.

For the full theory assessment allow approximately50 minutes as a separate session or homework with declared conditions; lesson6's25-minute segment is deliberately only selected questions, not an unrealistic claim that the whole paper fits. Mark independently, return one precise correction and have learners revise a scenario explanation without the mark scheme open.

## Teacher accuracy notes
An OS is more than a GUI. Count-only allocation is not paging. Interleaving is not proof of multicore parallelism. Defragmentation is an HDD placement example, not a routine SSD recommendation. Quick format is not secure erasure. Compression need not shrink input and is not backup. A same-process dictionary snapshot is not durable recovery. DLL dispatch is an analogy only. Java bytecode is not generally the host CPU's machine code. Compiler/interpreter contrasts describe execution strategies, not immutable properties of language names. IDE suggestions and syntax checks cannot establish logical correctness.

[Official syllabus 5.1–5.2](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) · [Official past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/)
