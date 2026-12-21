# Continue at Topic 3

## Completed inventory — 21 December 2026

* Topic 1 (1.1–1.3): complete, unchanged during the Topic 2 continuation. Its existing 36 slides, reading, six-lesson manual, pre/post work, Python practicals/tests, quizzes, original assessment and resources are retained.
* Topic 2 (2.1): complete. topics/02-communication contains README plus all 13 required artefacts: slides.html (36 offline slides), reading.md, instructor.md (six 60-minute lessons), pre-class.md, post-class.md, practicals.md (five modelling labs), starter.py, solutions.py, test_solutions.py (27 methods), quiz.md (20 checks), assessment.md (40 marks), mark-scheme.md and resources.md. Every 2.1 component has an evidence row in the instructor manual. Assessments and explanations are original, not copied Cambridge material.
* Topics 3–20: skeleton-only, not classroom-ready. No partial Topic 3 pack has been started.

## Verification and known limitations

The read-only Validate classroom resources workflow runs compileall, local-link/artefact/offline-slide checks and separate per-topic unittest processes. It now checks complete packs and candidate folders containing slides. Topics 1 and 2 passed; Topic 2's committed HTML rendered at desktop and phone widths with navigation, notes and answer reveals exercised. External resource/video listings were inspected, but actual video playback/download was not tested. Core teaching needs no Internet. The workflow retains contents: read and uses the publisher-documented checkout runtime to avoid its deprecated Node 20 warning. Check the newest Actions run after any new commit.

## Next run

1. Read root README.md, curriculum/coverage.md and curriculum/assessment.md. Recheck the official 2027–2029 version 3 syllabus and any updates before authoring.
2. Start topics/03-hardware at **3.1 Computers and their components**, then **3.2 Logic gates and logic circuits**. Use the current official document, not historical scaffold assumptions. Do not redo Topics 1–2.
3. Build the full artefact set listed in Topic 3's README to the completed-topic pattern. Hardware operations need original causal explanations and labelled sequences; logic needs original truth tables/circuit representations, worked derivations, Python models, solutions and tests. Do not merely swap nouns in an earlier pack.
4. Run python tools/validate.py and reference tests, inspect rendered committed slides at desktop/narrow widths, check resource links, and only then upgrade the gate and coverage ledger. Gate changes must reflect real completeness.
5. Continue with Topic 4 (4.1–4.3) only after Topic 3 is complete. Stop at a clean topic boundary and update this file with the exact next section.

Keep repository Public; change nothing outside it. Paper 3 is Advanced Theory; Paper 4 is Practical. Link official syllabuses/past-paper listings rather than copying syllabus prose, questions, mark schemes or PDFs. All new assessment material must be original.
