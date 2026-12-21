# Topic 4 — Processor fundamentals

**Status: COMPLETE — sections 4.1–4.3**

Cambridge International AS & A Level Computer Science 9618, examinations 2027–2029, syllabus version 3. AS; Paper 1 theory. Original independent materials, not Cambridge questions or endorsed guidance. Paper 3 is Advanced Theory; Paper 4 is Practical.

## Start teaching
Download and extract the repository ZIP, open [the launcher](../../index.html) locally and select Topic 4. GitHub preview shows HTML source; it does not run the deck. The slides and Python models require no server, Internet, external font or slide library. Python 3.10+, standard library only. Start with [the instructor manual](instructor.md). Core explanations are also in [the reading](reading.md), with no video dependency.

## Syllabus order and evidence
- **4.1 CPU Architecture**: von Neumann/stored programme/IAS; ALU, CU and clock; working and dedicated registers, including PC, MAR, MDR, CIR, ACC, IX and status; address/data/control buses; F-E transfers; interrupts/ISR; processor design, cores, widths, clock/cache; USB, HDMI and VGA. Lessons 1–2, slides 1–14.
- **4.2 Assembly Language**: machine-code relationship, opcode/operand/labels, applied two-pass assembly, programme tracing, instruction groups and all five addressing modes. Lessons 3–4, slides 15–26. The example instruction vocabulary is explained originally, not reproduced as an official table. Relative addressing is conceptual; no official relative-branch mnemonic is invented.
- **4.3 Bit manipulation**: logical/arithmetic/cyclic shifts in both directions, fixed-width signed interpretation/overflow; AND/OR/XOR, logical-shift instructions, test/set/clear/toggle masks and a fictional device byte. Lessons 5–6, slides 27–36.

The instructor manual maps each component to teaching and independent evidence; Python tests cannot replace written architecture explanations.

## Classroom pack
| Artefact | Contents |
|---|---|
| [Offline slides](slides.html) | 36 original slides; responsive labelled processor–memory data path, worked F-E/assembly/bit examples, navigation, reveals and notes |
| [Reading](reading.md) | Full original explanations and worked examples in section order |
| [Instructor manual](instructor.md) | Six 60-minute lesson plans, misconceptions, accessibility and component evidence map |
| [Pre-class](pre-class.md) / [Post-class](post-class.md) | Diagnostic and transfer tasks with teacher response guidance |
| [Practicals/challenges](practicals.md) | Five modelling laboratories, predictions, boundary tests and extensions |
| [Student starter](starter.py) | Six function stubs for staged lab work |
| [Reference models](solutions.py) | Fetch trace, addressing, two-pass assembler/interpreter, shifts and masks |
| [Reference tests](test_solutions.py) | 27 unittest methods, including exhaustive byte properties and error cases |
| [Formative quiz](quiz.md) | 20 original checks with teacher key |
| [Assessment](assessment.md) / [Marking guidance](mark-scheme.md) | Original 40-mark, suggested 50-minute summative and independent rubric |
| [Resources/videos](resources.md) | Official scope/practice listings, author-published extensions, Python reference and free MIT video listings |

## Validation and limitations
The read-only [Validate classroom resources workflow](https://github.com/mravariya/CS9618/actions/workflows/rebuild-classroom.yml) passed the complete candidate at [commit 2d34d63](https://github.com/mravariya/CS9618/commit/2d34d63072f7a2e9ebcacfbcbb1f1b90a8c482a0) on 21 December 2026, before upgrading this gate. It runs compileall, local-link/offline-asset checks and isolated per-topic tests; validation code/workflow were not changed for this topic. The commit's generated message is unrelated to its verified slide-file contents; the source was compared with the authored deck.

Committed-source slides were privately rendered at 390px phone and 1280px desktop widths. Button navigation, End key, answer reveals, teacher notes and show-all were exercised; the responsive data-path diagram was visually checked. The first GitHub-origin iframe preview inherited script restrictions; acceptance used a separate private renderer of commit-pinned source with working interactions. No page was published. Actual local ZIP extraction was not exercised in the browser environment; download/extract/open remains the documented classroom route.

Python models are deliberately simplified: eight-bit words, 256 word-addressed locations, one word per instruction, equality-only comparison state, bounded execution and ASCII I/O. They are neither real-machine emulators nor physical safety controllers. External resource pages/video listings were inspected; playback, captions, regional availability and downloads were not tested. Keep solutions, tests, marking guidance and answer sections out of supervised student handouts. A public repository cannot conceal answers.

[Official syllabus, sections 4.1–4.3](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) · [Official past-paper listing](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/). Official materials are linked, never mirrored; all new questions, explanations and marking are independently authored.
