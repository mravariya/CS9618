# Instructor manual — Topic 8: Databases

Six suggested 60-minute lessons, not Cambridge-prescribed guided hours. Teach 8.1, then 8.2, then 8.3. Paper 1 theory is the target; Python labs make abstractions observable and do not turn this into a Paper 4 unit. Assessment alignment follows [curriculum assessment](../../curriculum/assessment.md): Paper 3 Advanced Theory, Paper 4 programming Practical. All tasks/rubrics are original. Official scope rechecked 21 December 2026 against version 3, pp.25–27. Use [resources](resources.md) for the official reference/update and free optional videos.

## Preparation and accessibility
Download the whole repository ZIP, extract, open ../../index.html and launch Topic 8; GitHub's HTML viewer shows source. Slides require no server/assets/network and have previous/next, keyboard arrows/Home/End, selector, answer reveals, notes and show-all/print. Test projector scaling. Provide the reading in a Markdown reader and text alternatives for diagrams. The relationship diagrams spell out cardinality/optionality rather than relying on colour. Let keyboard users tab to controls; do not use arrow shortcuts inside form controls. Show-all supports a continuous reading/print view. Revealed answers and teacher notes are public: hide them initially and never distribute the full repository as a closed assessment handout.

Prepare Python 3.10+ with sqlite3. Use only synthetic :memory: data. Read the function contracts and dialect warnings in reading/practicals before teaching. Keep a private starter/test copy, because the public tests intentionally import the reference. Do not alter validator/workflow or completed topic folders. Teacher answer keys are in quiz feedback, post/pre feedback, solutions.py and mark-scheme.md, not in assessment.md.

## Component evidence map
| Syllabus section / focus | Slides | Reading | Practical evidence | Formative / summative |
|---|---|---|---|---|
| 8.1 files versus relations; entities, tuples, attributes | 1–4 | From files; vocabulary | Lab 1 key audit + explanation | Q1–2 quiz; assessment 1 |
| 8.1 candidate/primary/secondary/foreign keys; referential integrity; indexing | 5–7 | Vocabulary; running dataset | Lab 1 duplicates/orphans | Quiz 3–6; assessment 1 |
| 8.1 all three relationship cardinalities; E-R design | 8–9 | Cardinality and bridge | Labs 1–2 diagrams | Quiz 7; assessment 2 |
| 8.1 1NF, 2NF, 3NF with dependency reasons | 10–12 | Normalisation worked sequence | Lab 2 decomposition/conflicts | Quiz 8–10; assessment 2 |
| 8.2 dictionary, modelling, logical schema, integrity, security/backup, developer/query tools | 13–18 | What the DBMS provides | Labs 3 and 5 metadata/recovery, rights plan | Quiz 11–13; assessment 3 |
| 8.3 DDL/DML, CREATE DATABASE/TABLE, seven type families, ALTER, PK/FK | 19–24 | SQL/type/DDL examples and dialect table | Lab 3 creation/metadata/ALTER | Quiz 14–15; assessment 4 |
| 8.3 SELECT/FROM/WHERE/ORDER, INNER JOIN, GROUP BY/SUM/COUNT/AVG; at most two tables | 25–30 | Read query outputs | Lab 4 reports/aggregates | Quiz 16–18; assessment 5a–b |
| 8.3 INSERT, UPDATE, DELETE and scoped maintenance | 31–36 | Maintenance; safe parameter binding extension | Lab 5 maintenance/rollback | Quiz 19–20; assessment 5c–d |

## Lesson 1 — Identity before storage (8.1; slides 1–7)
0–6: pre-class retrieval, anonymous confidence poll. 6–15: demonstrate the same house held in two files, edit only one and ask which is authoritative. 15–25: model entity versus row/attribute/value; compare candidate, chosen primary and secondary keys. 25–40: Lab 1 pair tracing, one driver/one explainer; inject duplicate and orphan IDs. 40–50: discuss FK repetition versus PK uniqueness and parent deletion. 50–56: index lookup cards versus a full scan; account for index update/storage cost. 56–60: exit quiz 3 and 6, collect one-sentence reasons.

Hinge: two members share House=Cedar; is House a candidate key? No under these rules; it can be a secondary search key. If >25% confuse uniqueness and searchability, re-model three rows before moving on. Support: colour-free labelled cards for keys. Stretch: why a sample with unique names proves no guarantee about next year's members.

## Lesson 2 — Design and normalise (8.1; slides 8–12)
0–5: retrieve PK/FK. 5–14: translate one-to-one, one-to-many and many-to-many rules to diagrams. 14–24: show repeating event lists and turn them into 1NF booking rows. 24–34: dependency arrows and 2NF decomposition. 34–43: HostName transitive dependency and 3NF. 43–55: Lab 2 design first, then code/tracing (finish implementation after class if needed). 55–60: quiz 8–10 and exit: justify why Seats remains in Booking.

Do not teach '3NF means three tables'. Our model needs four. Do not remove every repeated value: foreign keys should repeat on a many side. Explain that a single-attribute primary key alone is not proof of 3NF, especially if alternative candidate keys/business dependencies exist. Assess labelled keys, dependency reasoning and preserved facts, not a memorised diagram. Stretch: multiple hosts per event requires another bridge.

## Lesson 3 — DBMS as a managed service (8.2; slides 13–18)
0–6: retrieve three anomalies. 6–16: distinguish schema, dictionary metadata and record values. 16–25: role-play developer interface → query processor → data/index. 25–40: Lab 3 metadata and three constraint failures. 40–49: rights matrix for reception/accounts/admin, including explicit denied actions; not executable SQLite user security. 49–56: backup/restore reasoning using Lab 5 demonstration. 56–60: quiz 11–13.

Misconception: 'DBMS rejects all incorrect data'. A wrong existing MemberID can pass FK checks. Misconception: backup equals immediate availability; ask how long restoration takes and what changes are missing since the last copy. Show an independent in-memory snapshot, explain that it is not an off-site durable backup. Support: a two-column metadata/data sorting task. Stretch: explain why a dictionary should be updated automatically when the schema changes.

## Lesson 4 — Define deliberately (8.3; slides 19–24)
0–7: sort DDL versus DML cards. 7–20: choose all seven syllabus type families with justified examples. 20–32: construct the Member/Visit CREATE TABLE definitions, identify PK/FK clauses. 32–42: compare CREATE DATABASE paper notation with sqlite3.connect(':memory:'); then ALTER TABLE ADD COLUMN in a disposable copy. 42–54: finish Lab 3, predict rejections and inspect dictionary. 54–60: quiz 14–15 and an explanation of one SQLite limitation.

Keep syntax and semantics together: a key clause does not add a column of member IDs. SQLite accepts broad type names but does not enforce VARCHAR length/DATE/BOOLEAN as a fully typed product would. No CREATE DATABASE or ALTER ADD PRIMARY KEY execution in SQLite. Parameter placeholders and PRAGMA are Python/SQLite teaching extensions, not demanded exam notation. Support: partially completed schema. Stretch: explain why a leading-zero code is often text, not INTEGER.

## Lesson 5 — Ask useful questions (8.3; slides 25–30)
0–5: retrieval of projections/rows. 5–15: predict WHERE/ORDER BY examples. 15–27: join keys with cards, then two-table INNER JOIN; add a member without visits and explain its absence. 27–39: group by member, physically collect cards and compute COUNT/SUM/AVG. 39–54: Lab 4 implementation/boundary cases plus House totals challenge. 54–60: quiz 16–18 and diagnose one wrong query.

Do not accept accidental row order as guaranteed. An INNER JOIN can repeat a member's name when visits are different; DISTINCT is not a universal repair. GROUP BY does not imply sorting; WHERE filters before aggregation. Students must select an appropriate table and join condition, not add a join mechanically. Keep assessed DML to at most two tables per statement. Support: row-by-row joined result sheet. Stretch: COUNT(*) versus COUNT(column) when null appears, without expanding the core test fixture.

## Lesson 6 — Change with evidence; assess (8.3; slides 31–36)
0–5: retrieve join versus grouping. 5–14: predict INSERT/UPDATE/DELETE target sets and distinguish DELETE from schema change. 14–27: Lab 5 scoped update, absent/invalid IDs, independent snapshot and rollback (pre-stage code to keep to time). 27–32: feedback on omitted WHERE and transaction/backup limits. 32–57: selected 25-minute assessment practice (Q1, Q3 and Q5; 22 marks); assign the complete 40-mark assessment separately with 50 minutes if a full sitting is wanted. 57–60: collect error-log intentions. Do not pretend the entire 50-minute paper fits in this lesson.

## Feedback, re-teaching and assessment use
Use 20 quiz items as low-stakes retrieval, not a published-grade predictor. Students answer first; feedback section stays folded/closed. Mark reasons, not just outputs. Record errors under identity/relationships, dependencies, DBMS responsibility, SQL definition, query semantics or mutation scope. Re-teach a category with a new invented example; require a fresh independent response. Summative total is 40 (6+10+6+8+10). Allow equivalent correct SQL under a consistent stated dialect; see separate marking guidance. No official past-paper content is copied, and no Cambridge grade boundaries are inferred.

## Verification record
The gate stays SKELETON ONLY until every artefact exists, unchanged read-only validation passes, and committed slides have rendered at phone/desktop sizes. Completion evidence belongs in README, curriculum/coverage.md and NEXT-RUN.md; do not claim video playback, local ZIP extraction or general functional proof from reference tests. The reference has 28 test methods, including clean/faulty/empty/boundary and database constraint/aggregate/maintenance/recovery cases.
