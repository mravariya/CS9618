# Topic 15 — Hardware and Virtual Machines

**Status: COMPLETE — 21 December 2026**

Cambridge 9618, examinations 2027–2029 version 3. A Level, **Paper 3 Advanced Theory**. Sections15.1 →15.2 in syllabus order. Python develops understanding here; Paper4 is the programming Practical. Independent original teaching, not endorsed by Cambridge.

## Ready to teach
Download/extract the repository ZIP and open [launcher](../../index.html) locally, then launch [36 offline slides](slides.html). GitHub preview displays HTML source rather than running the deck. No server, external scripts, fonts, CDN or slide library is needed. Read [instructor manual](instructor.md) first. Do not distribute public teacher answers with closed assessments.

## All thirteen artefacts
| Artefact | Teaching use |
|---|---|
| [slides.html](slides.html) |36 original slides, tables/diagrams, navigation, feedback and teacher notes |
| [reading.md](reading.md) |Substantial explanations, full adder/state tables, feedback circuits, algebra and K-maps |
| [instructor.md](instructor.md) |Six timed lessons, pedagogy, misconceptions, differentiation and component/assessment map |
| [pre-class.md](pre-class.md) |Prerequisite retrieval and preparation with feedback |
| [post-class.md](post-class.md) |Transfer/retrieval tasks, answers and correction log |
| [practicals.md](practicals.md) |Five safe Python model labs/challenges with hand predictions and limits |
| [starter.py](starter.py) |Student function skeletons |
| [solutions.py](solutions.py) |Original reference implementation, Python3.10+ standard library |
| [test_solutions.py](test_solutions.py) |28 test methods with finite exhaustive cases/boundaries |
| [quiz.md](quiz.md) |20 formative checks and separate feedback section |
| [assessment.md](assessment.md) |Original40-mark Cambridge-style assessment |
| [mark-scheme.md](mark-scheme.md) |Separate original marking guidance and feedback plan |
| [resources.md](resources.md) |Primary references and two free MIT video selections |

## Section map and evidence
Official version3 printed p.34 was checked before authoring. 15.1: RISC/CISC characteristics including interrupt handling; registers and pipeline importance/limits; SISD/SIMD/MISD/MIMD; massive parallelism/coordination; VM concept, roles, benefits and limitations. 15.2: combinational truth tables/multi-input gates; half/full adders; active-high NOR SR and clocked JK circuits/state tables/storage; Boolean identities/De Morgan/simplification; three-/four-variable Gray maps, grouping, wrapping and benefits. Instructor manual maps each component to teaching/practice/assessment.

Models are finite, serial and in memory: equal-stage independent-instruction pipeline, stream-count classification, round-robin partial sums, strict no-overcommit RAM admission, bit adders, exhaustive small truth tables, K-map placement and ideal SR/JK state transitions. No actual pipeline, parallel execution, VM/hypervisor, electrical timing or performance measurement is implemented. K-map code places cells; students group/simplify/draw manually. Active-high SR 11 is rejected rather than resolved. JK models a chosen edge; the reading and block diagram explain opposite-phase master–slave storage. Tests check selected contracts and finite cases, not every input or written answer. RISC/CISC and interrupt differences are qualified by implementation; neither guarantees a speed/latency ranking.

## Verification — 21 December 2026
The unchanged read-only validation workflow passed the complete candidate in [run 267](https://github.com/mravariya/CS9618/actions/runs/50765832317), [commit](https://github.com/mravariya/CS9618/commit/394e047c7914df9a31bd0bcfe7448390df5c7477). The raw job log showed all 28 Topic 15 HardwareTests methods passing, Ran 28 tests / OK, and the repository-wide PASS for gates, local links, offline assets and reference tests. The hardened keyboard handler then passed [run 268](https://github.com/mravariya/CS9618/actions/runs/50766523569), [commit](https://github.com/mravariya/CS9618/commit/ea9729c6a1b3c1609ce4133ec0bcc9d9b638c2b7), before completion-gate upgrade.

Commit-pinned private previews loaded the public committed source at 390px and 1280px. All 36 positions were checked with notes/reveals both hidden and shown: no horizontal overflow. Previous/Next, selector, Home/End, arrows, Show all/return, notes on/off and feedback reveal/hide were exercised. The phone JK block diagram and desktop pipeline/K-map tables were visually inspected. No preview was published. Actual local ZIP extraction, video playback and caption accuracy were not tested.

All13 artefacts matched authored committed source after trimming only editor-added trailing whitespace; the refined deck was checked again after the keyboard improvement. Earlier metadata commits may show transient failures while local links/artefacts were still being added; the complete candidate passed before this gate changed. Teacher notes, reveals, tests, solutions and marking guidance are public and cannot be hidden from learners.

Run from repository root: python -m unittest discover -s topics/15-advanced-hardware -p 'test_*.py' -v; then python tools/validate.py. Validation is read-only and unchanged.

Official references: [syllabus §15](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) · [Cambridge overview](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/) · [official past-paper listings](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/). Official questions, marking guidance and syllabus prose are linked, never reproduced.

Topics1–14 retained unchanged. Topics16–20 remain SKELETON ONLY. Continue at Topic16 after rechecking its version3 scope.
