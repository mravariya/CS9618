# Continue at Topic 7

## Completed inventory — 21 December 2026

Topics 1–5 remain complete and unchanged. Topic 6 is now complete: **6.1 Data Security**, then **6.2 Data Integrity**. topics/06-security-privacy-integrity contains README and all 13 required artefacts: 36 self-contained offline slides, comprehensive reading, a six-lesson instructor manual/component map, pre/post tasks and feedback, five safe Python labs/challenges, matching starter/reference implementations, 28 reference test methods, 20 formative checks, an original 40-mark assessment with separate marking guidance, and curated free resources/video listings. Main assessment is Paper 1. Paper 3 is Advanced Theory; Paper 4 is the programming Practical.

Topics 7–20 remain **skeleton-only**, not classroom-ready. Clean continuation boundary after Topic 6.

## Verification and limits

The unchanged read-only [Validate classroom resources workflow](https://github.com/mravariya/CS9618/actions/workflows/rebuild-classroom.yml) passed the full Topic 6 candidate in [run 97](https://github.com/mravariya/CS9618/actions/runs/50721327197), at commit 975f7595e2efa3a12992d75a11454e8c9f511250, before the completion gate was upgraded. It retains contents: read, runs compileall plus tools/validate.py, checks local links/offline assets and reference tests. All 13 committed artefacts matched their authored source exactly. Completion-record edits trigger further runs: inspect the newest one before new work. No workflow/validator changes were made.

Private rendering fetched the verified committed main-branch slide source at 390px phone and 1280px desktop widths. Previous/next, Home/End, selector, answer reveals, teacher notes and show-all/return were exercised. The block-parity grid and wrapping were inspected on phone. Core slides have no network assets. No preview was published. GitHub previews HTML source: use Code → Download ZIP → extract → open index.html. Actual local ZIP extraction was not exercised.

Official 2027–2029 version 3 syllabus section 6, update and past-paper listing were read. NCSC/Python documentation and free Code.org video listings were inspected; video playback/captions were not tested. All explanations/questions/rubrics are original: no Cambridge paper, mark scheme or syllabus prose is reproduced. Public teacher answers must not be included in closed student handouts.

Labs are defensive in-memory models only: no real credentials/biometrics, malware, network probing, cipher construction or cryptanalysis. The role matrix is not a login/enforcement system. Check digits/parity/simple checksums teach accidental errors, not cryptographic authentication. Passing the reference suite establishes only its cases.

## Next run — Topic 7, then onward

1. Read README.md, curriculum/coverage.md and curriculum/assessment.md, and inspect the newest validation run. Do not redo Topics 1–6.
2. Recheck the official version 3 scope for **7.1 Ethics and Ownership**; start topics/07-ethics-ownership. Complete it before Topic 8 (Databases), then continue syllabus order as capacity permits.
3. Match the completed-topic standard: original substantial reading, 36 offline slides with interactions, timed pedagogy/misconceptions, pre/post work with feedback, five meaningful safe Python labs/challenges with starter/solutions/tests, 20 formative checks, an original 40-mark assessment and separate marking guidance, and verified free resource/video links. Refer to topic/section numbers, not copied objectives.
4. Keep each unfinished README SKELETON ONLY until its whole pack exists, candidate validation passes and committed slides render at phone/desktop widths. Commit slides last among candidate artefacts. Upgrade gates/coverage/launcher/NEXT-RUN only after checks, then recheck the newest workflow. Stop at a clean completed-topic boundary.
5. Keep CS9618 Public, change nothing outside it, and retain Topics 1–6 unchanged. Avoid unsupported jurisdiction-specific legal claims; ethics/ownership examples should distinguish legal requirements from professional/ethical judgement and direct students to authoritative sources.

## GitHub operational notes

The existing authenticated owner session worked for Topic 6; no login/code request was needed. No commit rate-limit was observed. If CS9618 returns HTTP 429 or “File could not be edited”, pause writes for ten minutes, then verify which files landed before resuming. Another task may share the profile for a different repository: do not access or modify it. Use exact full paths for edits; do not create nested duplicate curriculum/topic folders. Check final completion-record commits and Public visibility before reporting.
