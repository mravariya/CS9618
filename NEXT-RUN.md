# Continue at Topic 5

## Completed inventory — 21 December 2026

* Topics 1 (1.1–1.3), 2 (2.1) and 3 (3.1–3.2): complete, retained unchanged in this continuation. Each has 36 offline slides and its full teaching/practical/assessment pack. Topic 3's earlier final workflow was green before this run.
* Topic 4 (4.1–4.3): complete. topics/04-processor-fundamentals contains README and all 13 required artefacts: 36 offline slides, student reading, six-lesson instructor manual/component evidence map, pre-class/post-class work, five Python modelling labs/challenges, starter.py, solutions.py, test_solutions.py (27 methods), 20-check formative quiz, original 40-mark assessment, independent marking guidance and curated resources/video listings. Content proceeds CPU Architecture → Assembly Language → Bit manipulation, covering processor registers/buses/F-E/interrupts/performance/ports, two-pass assembly/all addressing modes/instruction groups/traces, all shift kinds/directions and device-byte masks.
* Topics 5–20: skeleton-only, not classroom-ready. No Topic 5 teaching pack has been started. Clean continuation boundary after Topic 4.

## Verification and limitations

The read-only Validate classroom resources workflow retains contents: read and runs compileall plus tools/validate.py. No validation/workflow changes were made. The full Topic 4 candidate passed at commit 2d34d63072f7a2e9ebcacfbcbb1f1b90a8c482a0 before completion-gate upgrade; completion-record commits trigger the same checks. Inspect the newest Actions result before new work. That candidate's generated commit message mentions a print statement but its only changed file is the verified 36-slide Topic 4 deck; do not infer content from the message.

Committed slide source was compared to the authored deck and privately rendered at 390px phone and 1280px desktop widths. Navigation, End key, reveals, notes and show-all worked, and the responsive processor–memory diagram was visually checked. A GitHub-origin iframe inherited script restrictions; the accepted checks used a separate private renderer loading commit-pinned source. No preview was published. The core deck itself has no network assets. GitHub preview shows source; teaching route remains download ZIP → extract → open index.html. Actual local extraction was not exercised here.

GitHub commit writes initially returned HTTP 429; reconnecting the existing authenticated profile recovered writes. All artefacts were checked as present before candidate slides were committed. The Python model is an explicit eight-bit, 256-word teaching abstraction, not a real emulator or physical safety controller. Tests do not replace written architecture evidence. Official syllabus/update and external resource/video listings were inspected; playback/captions/region access/downloads were not tested. All newly authored questions/explanations/rubrics are original; no Cambridge prose, questions or marking files are mirrored. Paper 3 is Advanced Theory; Paper 4 is Practical.

## Next run — Topic 5 in order

1. Read README.md, curriculum/coverage.md and curriculum/assessment.md. Recheck official 2027–2029 version 3 scope/update, rather than relying on an old scaffold.
2. Start topics/05-system-software: **5.1 Operating Systems**, then **5.2 Language Translators**. Do not redo Topics 1–4.
3. Build all 13 artefacts to the completed-topic pattern: genuine section-specific reading, offline slides, timed instructor plan/misconceptions, pre/post tasks, practicals/challenges with Python solutions/tests, formative checks, original assessment/rubric and verified free resources/videos. Distinguish OS roles/management/utilities from translator/IDE concepts and verify the exact official scope before authoring.
4. Keep README SKELETON ONLY until the whole pack is present, candidate workflow passes and committed slides render with functioning interactions at phone/desktop widths. Commit slides last among candidate artefacts; the validator requires the rest of the pack when it sees slides. Upgrade gates and ledgers only after verification, then check the newest run.
5. Continue Topic 6 and onward in order as the next run allows; stop at a clean completed-topic boundary. Keep every unfinished gate honest. Leave CS9618 Public, change no other repository/profile, and do not include teacher answer files in student assessment handouts; this public repo cannot hide them.

Completion-record verification: workflow run 62 passed after the Topic 4 README gate, root coverage/launcher and continuation records were committed. Recheck the newest run after any later change. Resume with Topic 5; do not redo Topics 1–4.
