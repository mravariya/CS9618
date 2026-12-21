# Topic 11 — Programming

**Status: COMPLETE** — 21 December 2026. Original independent teaching for 9618 examinations 2027–2029, syllabus version 3. AS Paper 2, in order **11.1 Programming Basics → 11.2 Constructs → 11.3 Structured Programming**. Not a Cambridge publication.

## Teach from this pack
Download the complete repository ZIP, extract it and open the [classroom launcher](../../index.html); choose Topic 11. GitHub previews HTML source, not running slides. The [36-slide offline interactive deck](slides.html) requires no server, package or network. Begin with the [six-lesson instructor manual and component evidence map](instructor.md) and [student reading](reading.md).

## Materials
- [Pre-class](pre-class.md) and [post-class](post-class.md) activities with separated teacher feedback.
- [Five Python labs/challenges](practicals.md), [starter](starter.py), [reference implementations](solutions.py), [28 reference test methods](test_solutions.py). Standard library only; Python 3.10-compatible syntax on a supported Python 3 installation.
- [20 formative checks](quiz.md), [original 40-mark assessment](assessment.md), [separate original marking guidance](mark-scheme.md).
- [Checked free primary resources and two institutional video listings](resources.md), including official syllabus, pseudocode guide and past-paper listing.

## Scope and distinctions
Translate flowcharts and structured English; declarations/constants/assignment/arithmetic/logical expressions and console I/O; supplied built-in/library/string interfaces; IF/ELSE/nesting/CASE; count-, pre- and post-condition loops with justifications; procedures with zero or multiple parameters; functions in expressions; headers/interfaces/parameters/arguments/results; BYVAL/BYREF effects and efficient pseudocode. Scope was rechecked from official version 3 printed pp.29–30 and the 2027–2029 guide. String routines are supplied in examinations. Python is a teaching implementation, not a replacement for Paper 2 notation. Paper 3 is Advanced Theory; Paper 4 is the programming Practical.

## Safe use and honest limits
Synthetic values and simulated finite input streams only; no personal data, network calls or persistent files. Lab contracts explicitly reject invalid counts/masses, and the sentinel is excluded. Empty means are undefined, not zero. Python object sharing is not selectable integer BYREF; the one-item box is a labelled analogy. Public solutions/tests/reveals/notes/feedback/marking guidance cannot be hidden: remove them from closed-assessment copies. Tests check selected reference behaviours, not every input or written reasoning.

## Verification — 21 December 2026
All 13 artefacts matched authored committed source after trimming only editor-added trailing whitespace. The unchanged read-only validation workflow passed the complete candidate in [run 190](https://github.com/mravariya/CS9618/actions/runs/50741897745), [commit](https://github.com/mravariya/CS9618/commit/c76deebd79d9cb204b97fa8614b35c297b050168), before completion-gate upgrade. Its visible job log showed all 28 ProgrammingTests methods passing and Ran 28 tests / OK. Committed-source private inline rendering at 390px and 1280px visited every slide with no horizontal overflow; Previous/Next, arrows, Home/End, selector, answer reveals, teacher notes and Show all/return were exercised successfully at both widths. The phone price-band table and desktop BYREF example/reveal/notes were visually inspected. No interaction errors were observed. Core slides have no network assets; no preview was published. Actual local ZIP extraction, video playback and caption accuracy were not tested.

All questions, examples and marking guidance are original. Official papers and syllabus prose are linked, not mirrored. Topics 1–10 retained unchanged. Topics 12–20 remain **SKELETON ONLY**; next clean boundary is Topic 12 (12.1 Program Development Life Cycle, 12.2 Program Design, 12.3 Program Testing and Maintenance). Further record commits trigger fresh validation; inspect the latest result before continuing.
