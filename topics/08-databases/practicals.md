# Five Python practicals and challenges — Topic 8

Python 3.10+ with standard-library sqlite3; no package installation, credentials or network. Work in an extracted copy of this topic folder. All persons/dates are invented. Databases are :memory: and disappear at process end; do not substitute a real database. Keep starter work in a private copy. Public reference code/tests are teacher material, not a hidden assessment service.

## Setup and evidence
Read the SQLite/exam SQL differences in [reading](reading.md). Copy starter.py to a private working file; the supplied tests import solutions, so passing them unchanged only checks the reference. In a PRIVATE test copy change the import to starter to test the starter implementation. Run python -m unittest discover -s . -p 'test_*.py' -v from this folder. Run python solutions.py for the example report. Record predictions, actual rows, mismatches and explanations. Close each connection in finally or tearDown; a connection context manager commits/rolls back but does not close it. Use only synthetic fixtures.

## Lab 1 (25 min) — Keys and relationships, 8.1
Input Member rows (ID, name, house) and Visit rows (visit ID, member ID, minutes, fee, date). Implement audit_keys. Output a dictionary with member_duplicates, visit_duplicates and orphans: sorted lists. Duplicate ID values appear once in duplicate lists; orphan visit IDs are listed per input occurrence. Schema-level null/type checks are out of this function's contract.

First draw Member 1—0..* Visit. Predict the clean result for the reading fixtures. Then add a repeated member ID, a repeated visit ID and a visit referring to member 88. Expect [1], [101] and the added orphan's visit ID respectively. Explain why repeating Visit.MemberID is permitted, but repeating Visit.VisitID is not. Trace sets on paper before coding. Challenge: propose how an optional nullable relationship changes the audit; do not silently change the original function contract. Evidence: diagram, three fault predictions and audit output.

## Lab 2 (35 min) — Dependency-led normalisation, 8.1
Use rows (member_id, member_name, event_id, title, host_id, host_name, seats):
(1,'Asha',10,'Clay',7,'Mira',2), (2,'Bruno',10,'Clay',7,'Mira',1), (1,'Asha',11,'Print',7,'Mira',1).
One booking per member/event; one host per event. Implement normalise_bookings returning sorted lists of tuples in Member, Event, Host, Booking. Member columns are ID/name; Event columns ID/title/host ID; Host columns ID/name; Booking columns member ID/event ID/seats. Reject conflicting declared dependencies and duplicate composite booking keys with ValueError.

Write 1NF, 2NF and 3NF relations BEFORE coding. Expected Host is [(7,'Mira')], Booking is [(1,10,2),(1,11,1),(2,10,1)]. Give two more expected relation lists. Reconstruct all original facts through the foreign keys on paper. Explain one update, insertion and deletion anomaly avoided. Challenge: if one event can have several hosts, redesign with a bridge; do not pretend the current function supports it. Evidence: dependency arrows, key labels, outputs and the effect of an inconsistent host name. Sample data cannot establish every business rule.

## Lab 3 (30 min) — A DBMS owns the schema, 8.2/8.3
Implement make_database using the two reading tables, exactly their seeded rows and order. Enable PRAGMA foreign_keys = ON before transactions. Add NOT NULL constraints; Minutes and Fee must be >= 0. Use parameter binding when loading values. Commit seeds, return the connection. Inspect PRAGMA table_info(Member) and PRAGMA foreign_key_list(Visit): identify which returned entries are metadata, not stored member records. These PRAGMAs are SQLite extensions.

Try duplicate MemberID 1, an orphan visit and negative Minutes in isolated attempts; predict IntegrityError. Roll back after a failed attempt before reusing the connection. Compare CREATE TABLE to INSERT. Write CREATE DATABASE Workshop on paper but explain why it must not be executed in SQLite. In a disposable database try ALTER TABLE Member ADD COLUMN Active BOOLEAN; inspect metadata again. Do not add it to the reference fixture returned by make_database. Challenge: propose reception/accounts/admin rights on paper, including what each must NOT do. SQLite does not provide server roles. Evidence: metadata, three rejection results and a rights matrix.

## Lab 4 (30 min) — Queries that answer the question, 8.3
Implement query_report(con, minimum): return (MemberName, Minutes) with Minutes >= minimum, ordered by member name then VisitID. Reject negative or non-integer thresholds (including bool) with ValueError. For minimum=30 expect [('Asha',40),('Chika',40)]; at 40 the same; at 41 expect []. Explain why at 0 Asha appears twice.

Separately write and execute a one-table aggregate: member ID, number of visits, sum and average Minutes grouped by member, ordered by ID. Expected groups: (1,2,65,32.5), (2,1,15,15.0), (3,1,40,40.0). Count all visits=4; total=120; average=30. Change a WHERE threshold and predict totals before executing. Challenge: obtain House and SUM(Minutes) using at most Member and Visit; predict Cedar=105, Oak=15. Evidence: exact SQL, column order, expected and observed rows, explanation of GROUP BY versus ORDER BY.

## Lab 5 (35 min) — Bounded change, backup and recovery, 8.2/8.3
Implement update_visit(con,visit_id,minutes); require integer minutes >=0 (bool rejected), set Minutes and Fee=minutes/10 only for that VisitID in an atomic transaction, and return rowcount. Updating 101 to 50 returns 1, yields (50,5.0); visit 102 stays 40. Missing ID 999 returns 0. Invalid input must leave data unchanged. Use SELECT with the intended WHERE first.

On a fresh disposable copy practise the INSERT/UPDATE/DELETE example in reading, noting row counts at each step. Implement snapshot(con) using the supported backup API to an independent :memory: connection; reject an open transaction. Back up the committed initial data, modify the live database and show the snapshot still holds the old Minutes=25 for 101. Close both connections. Simulate an error inside a transaction after deleting 103, then attempt an orphan insert; verify rollback restored 103. Challenge: write a restore-test plan including what this demonstration cannot prove (off-site resilience, retention, availability, actual user permissions). Evidence: before/after counts, independence and rollback results, recovery explanation.

## Feedback and limits
Reference functions are in [solutions](solutions.py), with 28 methods in [tests](test_solutions.py). The tests cover clean, faulty, boundary and empty cases, schema keys, aggregates, scoped updates, rollback and independent backup; they do not prove full field validation, every dependency or server security. Add a host-conflict test and open-transaction snapshot test privately as extension. Re-run the unchanged repository validator through its read-only workflow when contributing. Copying reference code is not evidence of understanding: explain a failed prediction and repair it.
