# Teacher marking guidance — original Topic 8 assessment

40 marks; original guidance, not a Cambridge mark scheme. Keep outside a closed student handout. Apply positive marking: credit equivalent correct explanations/SQL, ignore harmless case/whitespace/trailing-semicolon differences and avoid repeated penalties for the same carried-forward identifier typo. SQL must preserve required semantics; a query that accidentally works only on current rows is not generally correct. Accept consistent standard/product notation, except CREATE DATABASE is explicitly requested in 4a. Do not award syntax credit for unrelated Python. No grade boundaries are supplied.

## 1 (6)
(a) 1: a primary key uniquely identifies records (unique/non-null requirement explained); 1: it is selected from candidate keys, which are minimal guaranteed identifiers. If the first point only says unique, accept for the point but feed back nullability.
(b) 1: many different visits can belong to the same member, so the referencing FK repeats; 1: each non-null referenced ID must match a Member key, otherwise reject/handle under a defined rule. Do not require automatic cascade.
(c) 1: selective House lookup can avoid a whole-table scan; 1: extra storage or maintenance/write cost. 'Faster' with no link to finding rows is insufficient. It does not make House unique.

## 2 (10)
(a) 1: remove repeating event groups so each booking/event has a separate row and one value per field. Do not demand arbitrary splitting of every text field.
(b) 1: key (MemberID,EventID); 1: MemberID→MemberName; 1: EventID→Title and/or HostID (HostName also follows the event under the stated rules). Reasons must identify a dependency on part of the key.
(c) 1: Member(MemberID PK,MemberName); 1: Booking(MemberID PK/FK→Member,EventID PK/FK→Event,Seats); 1: Event(EventID PK,Title,HostID FK→Host) and Host(HostID PK,HostName); 1: EventID→HostID→HostName is transitive, so HostName belongs to Host. Award the third point only with both Event/Host and linkage; annotation can be in prose. Four relations do not alone prove 3NF without the key/dependency detail.
(d) 1: Member 1—many Booking and Event 1—many Booking, resolving Member/Event many-to-many; 1: Host 1—many Event. For optionality, zero bookings/events is allowed at the many end; each booking references exactly one member/event and each event exactly one host. Accept any legible labelled E-R/text equivalent; do not require a particular crow's-foot font. A direct unresolved many-to-many loses the first point.

## 3 (6)
(a) 1: metadata such as attribute names/types, constraints/keys or relationships, not all member values; 1: a developer can inspect/check permitted fields/types/links when building a schema/query/interface. A logical schema describes the structure; the dictionary holds metadata about it.
(b) 1: interprets/checks a query and arranges/plans execution or retrieves requested results (not merely the screen for entering it).
(c) 1: individual/role/group rights permit needed read/INSERT operations but deny DDL, administered/reviewed by authorised staff. Do not imply SQLite has these server roles.
(d) 1 each, max2: scheduled copies aligned with tolerated data loss; protected independent/off-site copies; retention/versioning; tested restore/integrity checks with a recovery procedure. Two phrases restating 'make backups' earn at most one. Backups alone do not give continuous availability.

## 4 (8)
(a) 1: CREATE DATABASE Studio;
(b) 5 points below; equivalent inline primary/FK declarations accepted.
~~~sql
CREATE TABLE Visit (
    VisitID INTEGER NOT NULL,
    MemberID INTEGER NOT NULL,
    Minutes INTEGER,
    Fee REAL,
    VisitDate DATE,
    PRIMARY KEY (VisitID),
    FOREIGN KEY (MemberID) REFERENCES Member(MemberID)
);
~~~
1: correct CREATE TABLE/name and valid attribute-list structure; 1: VisitID, MemberID and Minutes INTEGER with MemberID required; 1: Fee REAL and VisitDate DATE; 1: primary key VisitID; 1: foreign key MemberID references Member(MemberID). Extra sensible constraints do not lose marks. A key clause is not another column. NOT NULL on the primary key shown explicitly is good practice; an enforced primary-key definition is acceptable where its semantics imply it.
(c) 1: ALTER TABLE Member ADD COLUMN Active BOOLEAN; accept ADD Active BOOLEAN in a dialect that uses it.
(d) 1: VARCHAR(40).

## 5 (10)
(a) 4: projection 1; correct two-table INNER JOIN/link 1; inclusive threshold 1; requested ordering 1.
~~~sql
SELECT Member.MemberName, Visit.Minutes
FROM Member INNER JOIN Visit ON Member.MemberID = Visit.MemberID
WHERE Visit.Minutes >= 30
ORDER BY Member.MemberName ASC, Visit.VisitID ASC;
~~~
Aliases/equivalent qualified forms accepted. Output, if supplied: (Davi,30),(Femi,40), but output alone earns no SQL marks here. Cartesian combinations or '>' instead of '>=' lose the relevant point. Unqualified ambiguous names are not accepted.
(b) 3: correct projection/SUM 1; FROM Visit, GROUP BY MemberID and ORDER BY MemberID 1; all rows (11,40),(12,20),(13,40) 1.
~~~sql
SELECT MemberID, SUM(Minutes) FROM Visit
GROUP BY MemberID ORDER BY MemberID;
~~~
(c) 1: INSERT INTO Visit (VisitID,MemberID,Minutes,Fee,VisitDate) VALUES (205,12,10,1.00,'2027-02-04'); Equivalent correctly ordered VALUES without column list accepted for the stated schema. Dates must be consistently delimited as a date/text literal for the dialect.
(d) 1 each: UPDATE Visit SET Minutes=20,Fee=2.00 WHERE VisitID=205; DELETE FROM Visit WHERE VisitID=205; Missing either WHERE makes that operation unsafe/incorrect and earns no point for that operation. These predicates must target just 205 independently of the tiny sample.

## Diagnostic follow-up
1 errors → distinguish identifiers from search fields and referencing from referenced keys.
2 errors → redraw dependencies before splitting; explain which anomaly changes.
3 errors → sort metadata/data/tools and write a restore test.
4 errors → separate structure from values and recheck types/dialect.
5 errors → hand-join/filter/group first and preview mutation targets with SELECT.

Award total /40, annotate one next action, and recheck with a fresh invented task. Public reference tests do not mark the written paper or establish exam readiness.
