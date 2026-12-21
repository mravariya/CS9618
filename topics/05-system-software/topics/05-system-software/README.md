# Topic 5 — System software

**Status: COMPLETE — 21 December 2026**

Cambridge International AS & A Level Computer Science 9618, examinations 2027–2029, syllabus version 3 (October 2026). Independent original teaching materials, not Cambridge-endorsed. Main assessment: Paper 1. Paper 3 is Advanced Theory; Paper 4 is the programming Practical.

## Teach in this order
1. **5.1 Operating Systems** — purpose; memory, file, security, process and hardware management; maintenance utilities; program libraries and DLLs.
2. **5.2 Language Translators** — assembler/compiler/interpreter purposes and tradeoffs; hybrid Java execution; IDE coding, presentation and debugging features.

The instructor manual maps components to slides, practice and assessment. Topic 4 is a useful prerequisite for machine-code/assembly terminology; its completed pack has not been changed.

## Classroom pack
| File | Contents |
|---|---|
| [Offline slides](slides.html) | 36 original slides, OS request and Java execution diagrams, worked examples, navigation, reveals and teacher notes |
| [Reading](reading.md) | Full explanations, worked reasoning and extended OS/translation examples in section order |
| [Instructor manual](instructor.md) | Six timed lessons, pedagogy, misconceptions, safety, differentiation and component evidence map |
| [Pre-class](pre-class.md) | Preparation sets and self-check answers |
| [Post-class](post-class.md) | Consolidation/transfer tasks and worked feedback |
| [Practicals](practicals.md) | Five Python labs with contracts, predictions, challenges, evidence and explicit limits |
| [Starter](starter.py) | Student implementation contracts |
| [Reference solutions](solutions.py) | Standard-library, in-memory learning models |
| [Reference tests](test_solutions.py) | 27 test methods, isolated from other topics |
| [Formative quiz](quiz.md) | 20 original checks and separate answer section |
| [Assessment](assessment.md) | Original 40-mark theory practice; suggested 50 minutes |
| [Marking guidance](mark-scheme.md) | Independent detailed guidance and feedback, separate from student assessment |
| [Resources](resources.md) | Verified official/free reading and public educational video listings |

## Open and run
On GitHub choose Code → Download ZIP, extract, then open [the root launcher](../../index.html) locally. GitHub's file preview shows HTML source rather than running the slides. No server, external script, font or CDN is needed. Use Previous/Next, selector, arrow keys/Home/End, reveals, teacher notes and show-all/print.

Use Python 3.10+ and standard library only. From this folder run:

~~~text
python -m unittest -v test_solutions.py
~~~

From the repository root run python tools/validate.py. Read practicals.md before using starter.py; teacher reference tests import solutions.py. Student implementations can be tested in a private workspace by changing the copied tests' import to starter.

## Verification and limits
The unchanged read-only [Validate classroom resources workflow](https://github.com/mravariya/CS9618/actions/workflows/rebuild-classroom.yml) passed the full candidate in **run 76**, at [candidate commit](https://github.com/mravariya/CS9618/commit/a389e46b760f1b6096c439d9f271e9780de5eaff), before this completion-gate upgrade. It runs compileall, local-link/offline-asset checks and the per-topic reference suites. The committed 36-slide source matched the authored deck apart from a final newline. Completion-record commits trigger the same checks; inspect the newest run for the final record.

Committed-source rendering was checked privately at 390px phone and 1280px desktop widths. Next navigation, End key, slide selection, reveals, notes and show-all worked; OS request/Java flow diagrams were visually checked, including phone wrapping. No preview was published. The private check fetched committed source for testing; the actual deck has no network assets. Actual local ZIP extraction and video playback/captions were not tested.

All labs are safe learning models. No drive is formatted, malware obtained, protection disabled, unknown DLL loaded or real OS process/device controlled. Count-only RAM allocation and interleaving are not a kernel; dictionary snapshots are not durable backups; dictionary dispatch is not native DLL loading; the toy language is not a general compiler/JVM. Passing selected tests does not prove correctness for every case.

## Distribution and copyright
All new questions, explanations and marking are original. **This is a public repository: keep solutions.py, test_solutions.py, mark-scheme.md and quiz answers out of closed assessment handouts.** Use fresh supervised variants for high-stakes work. Official content is linked, never mirrored; resource licenses remain their owners'.

[Official syllabus, sections 5.1–5.2](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) · [Official past-paper listings](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/) · [Coverage ledger](../../curriculum/coverage.md)
