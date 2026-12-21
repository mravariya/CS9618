# Topic 10 — Data types and structures

**Status: COMPLETE** —21 December2026. Original teaching for9618 examinations2027–2029, syllabus version3. AS Paper2, in order **10.1 Data Types and Records →10.2 Arrays →10.3 Files →10.4 Introduction to ADTs**. Independent resource, not a Cambridge publication.

## Teach from this pack
Download the complete repository ZIP, extract and open [launcher](../../index.html); select Topic10. GitHub previews HTML source, not running slides. The [36-slide offline deck](slides.html) needs no server, package or network. Start with the [six-lesson instructor manual and component map](instructor.md), then [student reading](reading.md).

## Materials
- [Pre-class](pre-class.md) and [post-class](post-class.md) tasks, with separate teacher feedback.
- [Five Python practicals/challenges](practicals.md), [starter](starter.py), [reference implementations](solutions.py), [28 reference test methods](test_solutions.py). Python3.10+, standard library only.
- [20 formative checks](quiz.md), [original40-mark assessment](assessment.md), [separate original marking guidance](mark-scheme.md).
- [Checked free primary resources and two video listings](resources.md), including official syllabus/notation/past-paper listings.

## Scope and distinctions
Scalar types and record definition/field access; inclusive1D/2D array bounds and processing; linear-search and bubble-sort pseudocode; line-text file modes/EOF/closure; ADT behaviour, justification, add/edit/delete traces and array-backed stack/queue/linked-list representations. AS10.4 does not require writing ADT pseudocode: optional Python implementation inspection is enrichment, not a new examination demand. See the instructor component map for precise slide/task/assessment evidence. Paper3 is Advanced Theory; Paper4 is the programming Practical.

## Safe use and honest limits
File labs use invented data only in TemporaryDirectory. Python lists are dynamic; fixed capacity, rectangular shape and one-based access are explicit model contracts. Python annotations do not enforce types; validation is explicit. Stack/queue correction operations affect top/front, not arbitrary native middle access. The linked-list model uses array indices and a separate free chain. Public solutions/tests/notes/reveals/marking guidance/feedback cannot be hidden: exclude teacher answers from closed handouts. Tests check reference models, not written diagrams or every possible input.

## Verification —21 December2026
All13 artefacts matched authored committed source after trimming only editor-added trailing whitespace. The unchanged read-only workflow passed the full candidate in [run171](https://github.com/mravariya/CS9618/actions/runs/50735738946), [commit](https://github.com/mravariya/CS9618/commit/46a6ae984159838fbb2314db030b5ece62a433ab); the final resource-text correction also passed in [run172](https://github.com/mravariya/CS9618/actions/runs/50736034024), [commit](https://github.com/mravariya/CS9618/commit/957719e4971167a00d7f687818658dbb00749025), before gate upgrade. Committed-source inline rendering at390px/1280px checked Previous/Next, arrows, Home/End, selector (including every slide), answer reveals, teacher notes and Show all/return. All36 slides had no horizontal overflow; no interaction errors were observed. The labelled linked-list table was visually inspected on both widths. The first network preview was sandbox-blocked and a GitHub-origin rendering inherited script restrictions; neutral private inline rendering of the same source ran correctly. No preview was published. Core slides have no network assets. Video playback/captions and actual ZIP extraction were not tested.

Official version3 sections10.1–10.4 and the2027–2029 pseudocode guide were read before authoring. All questions, explanations and marking guidance are original. Official resources are linked, not mirrored. Topics1–9 retained unchanged. Next unfinished topic:11 Programming; Topics11–20 remain skeleton-only. Further record commits trigger fresh checks; inspect the latest workflow before continuing.
