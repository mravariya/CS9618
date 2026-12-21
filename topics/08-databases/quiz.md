# Topic 8 — 20 formative checks

Low-stakes, original questions for sections 8.1–8.3. Answer and explain before reading feedback; use as hinges/retrieval, not an official paper or grade prediction. Teacher: issue only the questions during an independent check.

## Questions
1. Two files disagree about Asha's house. Identify a file-based limitation and explain one relational improvement.
2. In (1,Asha,Cedar), distinguish a record from an attribute and a value.
3. What makes a candidate key different from the chosen primary key? Why do three unique names not prove a key rule?
4. House repeats in Member. Can it still be a secondary key? Is it a candidate key under these rules?
5. Visit.MemberID=88 has no matching Member. Name the violated rule and one way a DBMS should respond.
6. An index on House speeds a selective lookup in one workload. Give two costs and explain why it does not guarantee every query is faster.
7. State rules/examples for one-to-one, one-to-many and many-to-many relationships. How would the last be implemented relationally?
8. An EventList cell contains several event references. Describe a 1NF repair. Does atomic data prove 3NF?
9. In BookingSheet with key (MemberID,EventID), MemberID→MemberName. Why is this a 2NF problem, and where should MemberName move?
10. EventID→HostID→HostName. Explain the 3NF repair and name one anomaly it avoids.
11. Distinguish a logical schema from a data dictionary. What could a developer learn from dictionary metadata?
12. Contrast developer interface and query processor. Which one interprets the requested SELECT?
13. Give a useful access-right separation and two features of a sound backup/recovery plan. Why do keys not prove real-world accuracy?
14. Classify CREATE DATABASE, CREATE TABLE, ALTER TABLE, SELECT and UPDATE as DDL/DML. Which of these cannot be run as written in SQLite: CREATE DATABASE Workshop?
15. Choose a syllabus type for a variable-length name, count, measured value, true/false flag, calendar date, time of day and a single category character. State one SQLite type caveat.
16. Predict SELECT VisitID FROM Visit WHERE Minutes >= 40 ORDER BY VisitID DESC using the reading fixture. What order can be assumed without ORDER BY?
17. A two-table INNER JOIN returns Asha twice when no minutes filter is used. Explain why this can be correct and why a member with no visits is absent.
18. Predict SELECT MemberID,COUNT(*),SUM(Minutes),AVG(Minutes) FROM Visit GROUP BY MemberID ORDER BY MemberID; Contrast GROUP BY and ORDER BY.
19. Write an INSERT for visit 105, member 2, 20 minutes, fee 2 and date 2027-01-07. Name two key-related reasons it could fail in a different database state.
20. Write an UPDATE setting only visit 105 to 30 minutes/fee 3, then a DELETE removing only 105. Explain why a backup is not the same as rollback.

## Teacher feedback — after independent attempt
1. Duplicated facts can become inconsistent. Store House in Member and refer to its key; central constraints/shared schema help coordinate changes. Do not claim a DBMS automatically makes every design correct.
2. The whole row is a record/tuple; House is an attribute/field and Cedar is a value.
3. Any minimal identifier guaranteed by rules is a candidate; one is selected as primary. Sample uniqueness says nothing about future shared names.
4. Yes: a secondary search/grouping attribute need not be unique. No as a candidate here, since several members share a house.
5. Referential integrity. Reject the orphan non-null reference; require an existing member. Do not silently invent a member or claim cascading must happen.
6. Extra storage and write/index-maintenance cost. Benefit depends on query/selectivity/table/workload, not all queries use that index.
7. At most one locker/member and member/locker (1:1); one member to many visits (1:many); members/events (many:many). Use Booking with both foreign keys and a composite primary key if one booking per pair. Include optionality when stated.
8. Put each booking/event reference in its own row with suitable key. No: partial/transitive dependencies may remain even with atomic values.
9. A non-key fact depends on just part of the composite candidate key. Move MemberName to Member(MemberID PK,MemberName), retaining MemberID in Booking as PK-part/FK.
10. Store Host(HostID PK,HostName), keep HostID FK in Event. One host-name change updates one fact, avoiding multiple possibly inconsistent event-row edits. Insertion/deletion examples also accepted if explained.
11. Schema defines structure/domains/keys/relationships; dictionary is DBMS-maintained metadata describing it (and other product-specific metadata). It can reveal type, nullability or FK target, not a substitute for all data rows.
12. Developer interface lets a developer define/edit/query the system; query processor checks/interprets/plans/executes retrieval or modification using the schema. The processor interprets SELECT.
13. Reception can insert visits but not change schema; admin changes schema. Scheduled protected/separate copies and tested restoration with an acceptable loss window. A wrong existing MemberID can still satisfy a FK. The SQLite lab is not server privilege enforcement.
14. CREATE DATABASE/TABLE and ALTER TABLE are DDL; SELECT/UPDATE are DML for this syllabus classification. SQLite uses connect to file/:memory: instead of CREATE DATABASE.
15. VARCHAR(n), INTEGER, REAL, BOOLEAN, DATE, TIME, CHARACTER respectively. SQLite VARCHAR length is not enforced merely by its declaration; BOOLEAN/date/time lack dedicated storage classes. Accept a clearly explained relevant caveat.
16. 104 then 102. No guaranteed presentation order without ORDER BY; insertion order is not a reliable SQL rule.
17. Visits 101/102 both reference Asha, so joined rows represent different visits. INNER JOIN includes only matched pairs; no visit means no matching pair.
18. (1,2,65,32.5), (2,1,15,15.0), (3,1,40,40.0). GROUP BY partitions input for aggregates; ORDER BY sorts the output. Overall Minutes average is 30, not an unweighted average of group averages.
19. INSERT INTO Visit (VisitID,MemberID,Minutes,Fee,VisitDate) VALUES (105,2,20,2,'2027-01-07'); Failure: 105 already exists or member 2 does not exist (with PK/FK enforced).
20. UPDATE Visit SET Minutes=30,Fee=3 WHERE VisitID=105; DELETE FROM Visit WHERE VisitID=105; Omitting WHERE affects all rows. Rollback undoes uncommitted transaction work; a backup is a separate copy used for recovery, and must be usable/tested.

Re-teach categories: 1–7 identity/relationships; 8–10 dependencies; 11–13 DBMS; 14–15 definitions; 16–18 queries; 19–20 maintenance. Require a new example after correction, not copied feedback.
