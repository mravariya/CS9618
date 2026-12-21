# Continue at Topic 6

## Completed inventory — 21 December 2026

* Topics 1 (1.1–1.3), 2 (2.1), 3 (3.1–3.2) and 4 (4.1–4.3): complete, retained unchanged in this continuation. Each has 36 offline slides and its full teaching/practical/assessment pack. The pre-existing final read-only validation was run 63, green.
* Topic 5 (5.1 Operating Systems, then 5.2 Language Translators): complete. topics/05-system-software contains README and all 13 required artefacts: 36 offline slides, full student reading, six-lesson instructor manual/component map, pre/post tasks with answers, five safe Python labs/challenges, starter.py, solutions.py, test_solutions.py (27 methods), 20 formative checks, original 40-mark assessment, separate marking guidance and curated free documentation/videos. OS services, utilities, program libraries/DLLs, translator purposes/tradeoffs, hybrid Java route and IDE coding/presentation/debugging are covered in section order.
* Topics 6–20: skeleton-only, not classroom-ready. No Topic 6 teaching pack has been started. Clean continuation boundary after Topic 5.

## Verification and limitations

The unchanged read-only [Validate classroom resources workflow](https://github.com/mravariya/CS9618/actions/workflows/rebuild-classroom.yml) passed the full Topic 5 candidate in run 76 at [commit a389e46](https://github.com/mravariya/CS9618/commit/a389e46b760f1b6096c439d9f271e9780de5eaff). It retains contents: read and runs compileall plus tools/validate.py. No validator/workflow changes were made. Completion-record commits trigger the same checks: inspect the newest Actions run before new work.

Committed slides matched the authored deck apart from a final newline. Private rendering loaded committed source at 390px phone and 1280px desktop widths. Navigation, End key, selector, reveals, teacher notes and show-all worked; OS request and Java flow diagrams were checked, including phone wrapping. A preliminary pinned-source private preview fetch failed; the successful checks loaded the verified committed main-branch source. No preview was published and the core deck has no network assets. GitHub shows HTML source; teaching route is Download ZIP → extract → open index.html. Actual local extraction was not exercised.

All new explanations/questions/rubrics are original; no Cambridge prose, papers or mark schemes are mirrored. Paper 3 is Advanced Theory; Paper 4 is programming Practical. Official version 3 syllabus/update and linked free resource/video pages were inspected; video playback/captions were not tested. The labs only model safe in-memory operations: no real device maintenance, malware, DLL loading or OS process control. Dictionary backup/dispatch and toy translation have explicit limits; selected passing tests do not establish universal correctness.

## Next run — Topic 6 in order

1. Read README.md, curriculum/coverage.md and curriculum/assessment.md. Recheck the official 2027–2029 version 3 scope/update rather than relying on scaffold labels.
2. Start topics/06-security-privacy-integrity: **6.1 Data Security**, then **6.2 Data Integrity**. Do not redo Topics 1–5.
3. Build all 13 artefacts to the completed-topic pattern: genuine section-specific reading, offline slides, timed pedagogy/misconceptions, pre/post tasks with answers, safe practicals/challenges with Python solutions/tests, 20 formative checks, original 40-mark assessment/marking and verified free resources/videos. Keep any security activities defensive and harmless; do not deploy attacks or weaken cryptographic protections. Refer to section numbers, not copied syllabus objectives.
4. Keep README SKELETON ONLY until the full pack exists, candidate workflow passes and committed slides render with working interactions at phone/desktop widths. Commit slides last among candidate artefacts; the validator requires the other files when it sees slides. Upgrade gates/ledgers only after checks, then check the newest run.
5. Continue Topics 7, 8 and onward in syllabus order as far as the run permits; stop at a clean completed-topic boundary. Keep unfinished gates honest. Keep CS9618 Public and change no other repository/profile. Public teacher answers must not be bundled in closed student assessment handouts.

## GitHub operational notes

The existing authenticated owner session worked for this Topic 5 run. Browser UI commits landed with no observed rate limit. Another task may share a browser/profile for python-study-notes: do not access or modify it. On CS9618 HTTP 429 or “File could not be edited”, pause writes ten minutes, resume, and verify each intended file before retrying an uncertain action.

Completion-record verification: run 83 succeeded after all completion records were in their intended paths, at commit 884ca79d2ef29d21dd2bc42ee14df4e4286319a8. A temporary nested-path editing mistake was repaired; the final tree has no duplicate nested curriculum/topic folders. Recheck the newest run after this note. Resume at Topic 6; Topics 1–5 are complete.
