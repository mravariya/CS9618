# Topic 16 — Advanced system software

**Status: COMPLETE — §§16.1–16.2**

Original teaching pack for Cambridge International AS & A Level Computer Science 9618, examinations 2027–2029, syllabus version 3. Official printed p.35 was rechecked before authoring. Independent material, not Cambridge-endorsed. Topic 16 supports **Paper 3 Advanced Theory**; **Paper 4 is the programming Practical**.

## Start teaching
Download/extract the repository ZIP and open the [launcher](../../index.html) locally, then launch [36 offline slides](slides.html). GitHub preview displays HTML source rather than running the deck. No server, external scripts, fonts, CDN or slide library is needed. Read the [instructor manual](instructor.md) first. All teacher notes, reveals, tests and solutions are public, not secure: omit teacher answers from closed assessment handouts.

## Complete artefact inventory
| File | Content |
|---|---|
| [slides.html](slides.html) | 36 original slides with worked examples, tables/diagrams, navigation, feedback and teacher notes |
| [reading.md](reading.md) | Substantial original explanations, scheduling/address/replacement traces, derivations and RPN stack reasoning |
| [instructor.md](instructor.md) | Six timed lessons, pedagogy, misconceptions, differentiation, evidence map and follow-up |
| [pre-class.md](pre-class.md) | Retrieval/prediction and feedback |
| [post-class.md](post-class.md) | Transfer, spaced retrieval and corrective explanations |
| [practicals.md](practicals.md) | Five safe Python modelling labs, test contracts, challenges and limitations |
| [starter.py](starter.py) | Learner API skeletons for a separate working copy |
| [solutions.py](solutions.py) | Standard-library reference models; no OS settings changed |
| [test_solutions.py](test_solutions.py) | 28 test methods with bounded exhaustive and boundary cases |
| [quiz.md](quiz.md) | 20 formative checks with feedback |
| [assessment.md](assessment.md) | Original 40-mark theory assessment, suggested 65 minutes |
| [mark-scheme.md](mark-scheme.md) | Separate original pointwise guidance and reteaching plan |
| [resources.md](resources.md) | Primary references and two free MIT video selections |

## Section map and evidence
16.1: OS resource use and hardware-hiding interfaces; program/process and multitasking; ready/running/blocked states and cause-labelled transitions; context preservation; kernel interrupt handling and low-level scheduling; FCFS, non-pre-emptive SJF, SRT and round robin with declared tie/arrival rules; virtual memory, paging, segmentation, replacement and thrashing. 16.2: interpreter execution; lexical analysis, syntax analysis, code generation and optimisation; BNF derivation and equivalent syntax routes; RPN evaluation, operand order and stack validity. The instructor map links each component to teaching, practice and assessment evidence.

## Verification — 21 December 2026
The unchanged read-only validation workflow passed the complete candidate in [run 286](https://github.com/mravariya/CS9618/actions/runs/50772973848), [commit](https://github.com/mravariya/CS9618/commit/62c13e067ceb66cc67e4e0d9a2b60e4781ee28bf), before completion-gate upgrade. Its raw job log showed all 28 Topic 16 SoftwareTests methods passing, Ran 28 tests / OK, and the repository-wide PASS for gates, local links, offline assets and reference tests. The workflow and validator were read again and matched the original unchanged files.

Commit-pinned private previews loaded the public committed source at 390px and 1280px. All 36 positions were checked with notes/reveals hidden and shown: no horizontal overflow. Previous/Next, selector, Home/End, arrows, Show all/return, notes and feedback controls were exercised. The phone paging diagram and desktop syntax-route diagram were visually inspected. No preview was published. Actual local ZIP extraction, video playback and caption accuracy were not tested.

All 13 artefacts matched authored committed source after trimming only editor-added trailing whitespace. Earlier metadata commits can show transient failures while linked files were still being added; the full candidate passed before this gate changed. All explanations, questions and marking guidance are original; official syllabus/past-paper material is linked, not copied.

## Lab contracts and limits
Python 3.10+, standard library only. Run from repository root: python -m unittest discover -s topics/16-advanced-system-software -p 'test_*.py' -v; then python tools/validate.py. The starter intentionally does not pass until implemented in a separate learner working folder.

Models are finite, serial and in memory: one CPU burst/no I/O/zero-overhead schedulers; arithmetic address translation; FIFO/LRU policy-order lists; a deliberately tiny lexer/name recogniser; and a numeric RPN stack. They do not implement a kernel, real RAM/disk transfers, memory pressure, a general parser/compiler or arbitrary source execution. Tests cover stated contracts and bounded cases, not every workload or written explanation. No eval/exec, real personal data or resource-exhaustion experiments are required.

Official references: [syllabus §16](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) · [Cambridge overview](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/) · [official past-paper listings](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/).

Topics 1–15 retained unchanged. Topics 17–20 remain **SKELETON ONLY**. Continue at Topic 17 (§17.1) after rechecking official version 3 scope.
