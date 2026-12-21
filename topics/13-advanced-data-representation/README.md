# Topic 13 — Advanced data representation

Status: COMPLETE — 21 December 2026. Original independent teaching for 9618 examinations 2027–2029, syllabus version 3. A Level Paper 3 Advanced Theory, in order **13.1 User-defined data types → 13.2 File organisation and access → 13.3 Floating-point numbers, representation and manipulation**. Not a Cambridge publication. Paper 4 is the programming Practical.

## Teach from this pack
Download/extract the complete repository ZIP and open the [classroom launcher](../../index.html); choose Topic 13. GitHub previews HTML source, not running slides. The [36-slide offline interactive deck](slides.html) needs no server, packages or network assets. Start with the [six-lesson instructor manual and component map](instructor.md), then the [student reading](reading.md).

## Materials
- [Pre-class](pre-class.md) and [post-class](post-class.md) tasks with separated feedback.
- [Five Python labs/challenges](practicals.md), [starter](starter.py), [reference implementations](solutions.py) and [28 test methods](test_solutions.py). Standard library, Python 3.10-compatible syntax on a supported installation.
- [20 formative checks](quiz.md), [original 40-mark assessment](assessment.md), [separate original marking guidance](mark-scheme.md).
- [Free primary resources and two institutional video listings](resources.md), plus official syllabus, pseudocode and past-paper links.

## Scope and model limits
Official version 3 cover/update and printed pp.32–33 were read before authoring. The instructor map traces the rationale for custom types; enumeration/pointer and set/record/class-object design/use; serial, sequential and random organisation; sequential/direct access; remainder/folding address rules and collision read/write; signed floating conversion, normalisation, allocation, approximation, range errors and rounding. Types and file layouts are chosen against a workload, not just named.

Synthetic data only. Pointer is a checked index model; frozen dataclass is record-like. In-memory storage has no persistence, deletion, concurrent access or timing claim. Hashing is record addressing, not cryptography. The numeric model uses a two's-complement fraction/exponent, not IEEE 754. Positive-only encoder accepts exact int/Fraction inputs, rejects out-of-range before rounding, and uses nearest/ties-to-even; signed decoding and manual conversion cover negatives. No subnormals, infinities or NaNs. Width limits are lab contracts, not extra examination requirements. More mantissa bits need not improve every single approximation: 1/10 has the same stored value with five and six mantissa bits, then improves with seven.

Public notes, reveals, feedback, tests, solutions and marking guidance cannot be hidden from learners. Remove them from closed handouts. Tests check selected contracts, not all possible inputs or written reasoning. No official question, scheme or syllabus pages are mirrored.

## Verification — 21 December 2026
All 13 artefacts matched committed source after trimming only editor-added trailing whitespace. The unchanged read-only workflow passed the full candidate in [run 227](https://github.com/mravariya/CS9618/actions/runs/50753456170); its visible job log showed all 28 RepresentationTests methods passing, Ran 28 tests / OK, and the repository-wide PASS for gates, local links, offline assets and reference tests. A subsequent spacing/diagram refinement passed [run 228](https://github.com/mravariya/CS9618/actions/runs/50754207559), [commit](https://github.com/mravariya/CS9618/commit/7c5f896e1f48f4ffa3f7d5aec4b14747c755e0f3), before gate upgrade.

Private rendering fetched the refined committed source at 390px and 1280px, visited all 36 slides and checked no horizontal overflow. Selector, Previous/Next, Home/End/arrows, feedback reveal/hide, teacher notes on/off and Show all/return passed at both widths. The phone collision table and desktop normalisation table were visually inspected. No page errors were reported. No preview was published; core slides have no network assets. Actual local ZIP extraction, external video playback and caption accuracy were not tested.

Topics 1–12 retained unchanged. Topics 14–20 remain SKELETON ONLY. Continue with Topic 14 (14.1 Protocols, then 14.2 Circuit switching, packet switching).
