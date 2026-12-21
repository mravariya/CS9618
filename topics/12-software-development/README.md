# Topic 12 — Software development

Status: COMPLETE — 21 December 2026. Original independent teaching for 9618 examinations 2027–2029, syllabus version 3. AS Paper 2, in order **12.1 Program Development Life Cycle → 12.2 Program Design → 12.3 Program Testing and Maintenance**. Not a Cambridge publication.

## Teach from this pack
Download/extract the complete repository ZIP and open the [classroom launcher](../../index.html); choose Topic 12. GitHub's HTML preview displays source, not running slides. The [36-slide offline interactive deck](slides.html) needs no server, package or network assets. Start with the [six-lesson instructor manual and component map](instructor.md) and [substantial student reading](reading.md).

## Materials
- [Pre-class](pre-class.md) and [post-class](post-class.md) tasks, with separated teacher feedback.
- [Five Python labs/challenges](practicals.md), [starter](starter.py), [reference implementations](solutions.py), [28 reference test methods](test_solutions.py). Standard library; Python 3.10-compatible syntax on a supported Python installation.
- [20 formative checks](quiz.md), [original 40-mark assessment](assessment.md), [separate original marking guidance](mark-scheme.md).
- [Curated free primary documentation and two institutional video listings](resources.md), including official syllabus, pseudocode guide and past-paper listing.

## Scope and safety
Life-cycle purpose/stages and waterfall/iterative/RAD trade-offs; hierarchical decomposition, data/control interfaces and equivalent pseudocode; state-transition diagrams/tables; fault avoidance, location and correction; dry run, walkthrough, black-/white-box, stub, integration, alpha, beta and acceptance testing; strategy/plan, normal/abnormal/extreme-boundary data; corrective/adaptive/perfective maintenance and functionality enhancement. Official version 3 printed pp.30–31 and the 2027–2029 guide were rechecked before authoring. Paper 3 is Advanced Theory; Paper 4 is the programming Practical. Python is not a replacement for Paper 2 notation.

Synthetic data only: no personal details, network, persistent files or real payments/refunds. Strict integer counts 1–12; amounts are minor units. Known disallowed booking events retain state; unknown names reject. Empty mean is undefined, represented by None, not zero. Python dependency injection and dictionaries are teaching implementation choices, not assumed examination syntax. Public solutions/tests/feedback/notes/reveals/marking guidance must be excluded from closed handouts. Tests check selected reference behaviours, not diagrams/prose or every input/sequence.

## Verification — 21 December 2026
All 13 artefacts matched committed source after trimming only editor-added trailing whitespace. The unchanged read-only validation workflow passed the complete candidate in [run 208](https://github.com/mravariya/CS9618/actions/runs/50746739599); its visible job log showed all 28 DevelopmentTests methods passing, Ran 28 tests / OK, and the repository-wide PASS for gates/links/offline assets/tests. A phone selector-width refinement then passed [run 209](https://github.com/mravariya/CS9618/actions/runs/50747212755) at [candidate commit](https://github.com/mravariya/CS9618/commit/8eedca63814b2324aa2df75c5aa1d3cba5400f35) before gate upgrade.

Private rendering fetched the committed source at 390px/1280px, visited all 36 slides and checked no horizontal overflow. Previous/Next, arrows, Home/End, selector, answer reveal/hide, teacher notes on/off and Show all/return passed at both widths. The phone transition table and desktop structure-chart interface diagram/reveal were visually inspected. No interaction errors were observed. The first phone preview exposed a cramped selector; its width was corrected in the committed deck before final checks. Nothing was published as a web page.

Official/free resource pages and video listings were inspected; actual video playback/caption accuracy and local ZIP extraction were not tested. The deck contains no network assets; private verification fetched it only to load the committed bytes. All examples, questions and rubrics are original. Cambridge papers and syllabus are linked, never mirrored. Topics 1–11 retained unchanged; Topics 13–20 remain SKELETON ONLY. The next clean boundary is Topic 13 (13.1 User-defined data types → 13.2 File organisation and access → 13.3 Floating-point numbers, representation and manipulation). Record commits trigger fresh validation; inspect the newest run before continuing.
