# Topic 8 — Databases

**Status: COMPLETE** — 21 December 2026. Original materials aligned to 9618 examinations 2027–2029, version 3, sections **8.1 Database Concepts → 8.2 Database Management Systems → 8.3 DDL and DML**. AS; Paper 1. Independent teaching resources, not Cambridge publications.

## Teach this topic
Download the whole repository with Code → Download ZIP, extract, open [launcher](../../index.html) and choose Topic 8. GitHub's preview shows HTML source; the deck runs locally without a server or network. Read [instructor manual](instructor.md) first, then use [36 offline slides](slides.html) and [student reading](reading.md).

## Complete pack
- [Instructor manual](instructor.md): six timed lessons, pedagogy, misconceptions, differentiation and a section/component evidence map.
- [Pre-class preparation](pre-class.md) and [post-class consolidation](post-class.md), with teacher feedback.
- [Five Python practicals/challenges](practicals.md), [learner starter](starter.py), [reference solutions](solutions.py), [28 test methods](test_solutions.py). Python 3.10+, standard library only.
- [20 formative checks](quiz.md), [original 40-mark assessment](assessment.md), [separate marking guidance](mark-scheme.md).
- [Curated free sources and video listings](resources.md), including official syllabus/update/past-paper links and primary SQLite/Python documentation.

## Section evidence and limits
8.1 covers file limitations, relational terminology/keys, integrity/indexing, E-R/cardinality and dependency-led 1NF–3NF. 8.2 covers dictionary/modelling/logical schema, integrity/security/rights/backup and developer/query tools. 8.3 covers the official DDL/type and DML subset, including at most two tables per DML statement. See the instructor map for exact evidence locations.

All lab data is fictional and databases are in-memory. SQLite affinity, CREATE DATABASE/ALTER limitations and absence of server user/role security are explained explicitly; the lab dialect is not an exam notation rule. Backups here illustrate independent state, not durable off-site recovery. Tests sample behaviours, not proof of every input or real-world data accuracy.

## Verification
All 13 artefacts matched authored committed source. The unchanged read-only workflow passed the complete candidate in [run 133](https://github.com/mravariya/CS9618/actions/runs/50727837054), [commit](https://github.com/mravariya/CS9618/commit/168d1fa81ac8e664f0060b6b922e91e30315da81), before the completion gate was upgraded. Private committed-source rendering at 390px/1280px exercised navigation, Home/End, selector, answer reveals, teacher notes and show-all/return. Phone SQL wrapping was checked. The initial raw-source preview fetch was blocked; a commit-pinned public-CDN preview succeeded. No preview was published; core slides have no network assets. Video playback/captions and local ZIP extraction were not tested.

Public teacher answers, notes and tests must not accompany a closed student assessment. All local questions, explanations and rubrics are original; no official papers/mark schemes/syllabus objectives are reproduced. Paper 3 is Advanced Theory; Paper 4 is the programming Practical. Topics 1–7 were retained unchanged. Next topic: 9, after checking its official scope.
