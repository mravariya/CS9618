# Continue at Topic 4

## Completed inventory — 21 December 2026

* Topic 1 (1.1–1.3): complete, retained unchanged. Existing 36 slides and full teaching/assessment/practical pack.
* Topic 2 (2.1): complete, retained unchanged. Existing 36 offline slides, six-lesson manual, five modelling labs, 27 test methods, 20 checks, original 40-mark assessment and full supporting pack.
* Topic 3 (3.1–3.2): complete. topics/03-hardware now contains README and all 13 required artefacts: slides.html (36 offline slides), reading.md, instructor.md (six 60-minute lessons and full component evidence map), pre-class.md, post-class.md, practicals.md (five labs/challenges), starter.py, solutions.py, test_solutions.py (27 methods), quiz.md (20 checks), assessment.md (original 40 marks), mark-scheme.md and resources.md. Covers device operations/memory/embedded/feedback, then all six standard gates and conversions among statements, expressions, circuits and truth tables. Includes original inline symbols and a labelled worked circuit. All questions and marking guidance are independently authored, not copied Cambridge items.
* Topics 4–20: skeleton-only, not classroom-ready. No Topic 4 teaching pack has been started. Stop/resume boundary is clean after Topic 3.

## Verification and limitations

The read-only Validate classroom resources workflow still has contents: read and runs compileall plus tools/validate.py. It checks 20 honest gates, local links, artefact completeness, offline assets and isolated per-topic unittest processes. Run 39 passed the committed Topic 3 candidate pack, including reference tests, before gate upgrades. Completion-record commits trigger the same checks: inspect the newest Actions result before new work. No workflow/tool changes were needed in this continuation.

Committed Topic 3 HTML was rendered privately at 390px phone and 1280px desktop widths with controls, answer reveals and notes exercised. The gate grid was improved for narrow screens and the compound circuit checked visually. Raw-main CDN caching initially showed old source, so the accepted check loaded commit-pinned source. GitHub's file preview shows HTML, not a running deck; teaching remains download ZIP -> extract -> open index.html. Core assets need no Internet. Actual local ZIP extraction was not exercised in the browser environment.

Official syllabus/update and external resource/video listings were inspected. Video playback, captions, region availability and downloads were not tested. Python models are teaching abstractions, not real device/safety controllers. Paper 3 is Advanced Theory; Paper 4 is Practical.

## Next run: Topic 4 in syllabus order

1. Read README.md, curriculum/coverage.md and curriculum/assessment.md. Recheck the official 2027–2029 version 3 syllabus and update notice; do not rely on an old scaffold alone.
2. Start topics/04-processor-fundamentals at **4.1 Central Processing Unit (CPU) Architecture**, then **4.2 Assembly Language**, then **4.3 Bit manipulation**. Do not redo Topics 1–3.
3. Build all 13 artefacts to the completed-topic pattern. Use original labelled processor/data-flow and fetch/execute traces, instruction/register worked examples, an explicit instruction-set model, Python tasks/solutions/tests, and distinct shifts/masks examples appropriate to the current syllabus. Do not merely replace nouns in an earlier pack. Verify all official notation and scope before authoring.
4. Keep its README SKELETON ONLY until full coverage, original assessment/marking, verified free resources, runnable tests and committed offline slides are all present. Let the read-only workflow validate the candidate pack; fix failures, inspect committed slides at desktop/phone widths and exercise interactions before upgrading gates.
5. After Topic 4 is complete, continue Topic 5, then onward in order as the run allows. Stop at a clean topic boundary and update this file and coverage.md with the exact next section. Leave every unfinished gate honest.

Keep CS9618 Public; change nothing outside it. Link official syllabus/past-paper pages rather than mirroring PDFs, questions or mark schemes. No official syllabus prose is copied into teaching text. Avoid including teacher answer files in assessment handouts: this public repository cannot hide them.
