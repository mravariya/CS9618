# Topic 8 — Databases: student reading

Original teaching text for 9618 (2027–2029), sections 8.1, 8.2 and 8.3. This is independent support, not Cambridge wording. Paper 1 assesses this theory; these Python activities are supporting models. Paper 3 is Advanced Theory and Paper 4 is the programming Practical.

## 8.1 From files to relations
Imagine a community workshop keeps separate attendance files for reception, tutors and accounts. A member changes house. Reception edits its copy; accounts still uses the old value. Repetition has become inconsistency. Programs may each assume a different column layout, so a structural change breaks several applications. Separate files can also make cross-file questions awkward and lead to duplicated access-control/backup arrangements. Files are not inherently wrong: a small single-purpose export can be entirely adequate. Explain the actual limitation in the scenario, rather than writing that files cannot store much data.

A relational design stores related facts in tables with declared keys. Applications ask the DBMS for data rather than each defining its own storage mechanism. Central constraints and a shared schema reduce inconsistent copies; joins reconstruct information when needed. A relational database is not automatically secure, accurate or well designed. A single shared service can become a point of failure unless availability and recovery are planned.

### Vocabulary with meaning
An **entity** is a kind of thing about which facts are held, such as Member or Visit. An individual member is an entity instance. A **table** represents a relation; its **records** (tuples/rows) describe instances, and its **fields** (attributes/columns) name properties. A record's field contains a value from the permitted domain. Do not confuse the attribute name MemberName with a particular value, Asha.

A **candidate key** is a minimal set of attributes that uniquely identifies a row under the business rules. Minimal means that removing any part destroys that guarantee. A sample containing distinct names does not prove names are candidate keys. A **primary key** is the candidate chosen for identification; it must be unique and not null. A **composite key** has more than one attribute. Other candidate keys remain possible identifiers. A **secondary key** is a search/grouping attribute such as House: it need not be unique and is not necessarily a candidate key.

A **foreign key** in one table refers to a key in another (or the same) table. With referential integrity enforced, a non-null foreign-key value must match a referenced key. Deleting a referenced parent must be rejected or handled by an explicitly configured rule; never assume automatic cascading. A valid reference does not prove the member ID was transcribed from the right person.

An **index** is an extra lookup structure linking search values to rows. It can avoid scanning every row for a selective search. It consumes storage and must be maintained after relevant inserts, updates and deletes. It does not sort the table permanently or guarantee every query is faster. Primary/unique keys are often indexed by a DBMS, but an ordinary secondary index does not itself make values unique.

### Running dataset and cardinality
Member(MemberID PK, MemberName, House)

| MemberID | MemberName | House |
|---|---|---|
| 1 | Asha | Cedar |
| 2 | Bruno | Oak |
| 3 | Chika | Cedar |

Visit(VisitID PK, MemberID FK → Member.MemberID, Minutes, Fee, VisitDate)

| VisitID | MemberID | Minutes | Fee | VisitDate |
|---|---|---|---|---|
| 101 | 1 | 25 | 2.50 | 2027-01-05 |
| 102 | 1 | 40 | 4.00 | 2027-01-05 |
| 103 | 2 | 15 | 1.50 | 2027-01-06 |
| 104 | 3 | 40 | 4.00 | 2027-01-06 |

Read this E-R diagram using the stated rules, not just the sample counts:

	the Member end: exactly 1  ←—— Visit ——→  the Visit end: 0..many
	Member 1 ───────── 0..* Visit

Every visit belongs to exactly one member; a member may have no visits or many. Place MemberID on the many side as a foreign key. A one-to-one example is Member and an optional LockerAllocation, when a member has at most one locker and a locker belongs to at most one member. A unique foreign key can enforce that restriction. In a many-to-many Member/Event relationship, one member can attend several events and an event can have several members. Introduce Booking(MemberID, EventID, Seats) with composite primary key (MemberID, EventID); both are foreign keys. The bridge replaces a many-to-many relationship with two one-to-many relationships. Label keys and optionality in diagrams and explain the business rules. If repeat bookings for the same event/member are allowed, this composite key is insufficient: change the model, do not suppress real records.

### Normalisation: a dependency argument, not cosmetic splitting
For this example ONLY, a member has one stored name, an event has one title and host, a host has one stored name, and a member can make at most one booking per event. Seats is the quantity booked, not the capacity of an event.

An unnormalised member sheet might contain a list of event details in one cell. **1NF** removes repeating groups and gives each field one value from its domain, using a separate row for each booking. Atomic depends on intended use: a name need not be split if components are never queried separately. Use the business rules to identify a key; unique-looking sample rows alone do not establish it.

BookingSheet(MemberID, MemberName, EventID, Title, HostID, HostName, Seats) now has composite key (MemberID, EventID). Dependencies are:

- MemberID → MemberName
- EventID → Title, HostID
- HostID → HostName
- (MemberID, EventID) → Seats

**2NF** requires 1NF and no non-key attribute depending on just part of a candidate key. Remove partial dependencies to obtain Member(MemberID, MemberName), Event(EventID, Title, HostID, HostName) and Booking(MemberID, EventID, Seats). Seats remains in Booking because it describes the pair. A relation whose only candidate key is a single attribute has no partial-key dependency; that does not automatically make it 3NF.

**3NF** additionally removes transitive dependencies of non-key attributes on a key through another non-key determinant in this example. In Event, EventID determines HostID, and HostID determines HostName. Separate Host(HostID, HostName); retain HostID as a foreign key in Event. Final relations:

	Member(MemberID PK, MemberName)
	Host(HostID PK, HostName)
	Event(EventID PK, Title, HostID FK)
	Booking(MemberID PK/FK, EventID PK/FK, Seats)

State all primary/foreign keys and dependencies in a design answer. In this model each non-key fact is about the key, the whole key, and not another non-key fact. That classroom memory aid is not a substitute for checking dependencies/candidate keys. More advanced dependency cases are beyond this pack.

Before decomposition, a host's new name might require many updates; missing one causes an update anomaly. A new host cannot be stored without inventing a booking (insertion anomaly). Removing a last booking may lose the only host information (deletion anomaly). After decomposition the host fact has one home and bookings can be added/deleted independently. Reconstruction via keys preserves the intended relationships. Normalisation reduces particular redundancy/anomalies; it is not encryption, a universal performance improvement or a guarantee of correct source data.

## 8.2 What the DBMS provides
A **database** is the organised data; a **DBMS** is the software managing its definition, access and maintenance. The **logical schema** describes tables, attributes, domains, keys and relationships, separately from physical storage details. A **data dictionary** is metadata maintained by the DBMS: names, types, lengths, constraints, defaults and relationship definitions (the exact contents vary by product). It is not a second copy of all member data. A developer uses modelling tools to represent entities and relationships before mapping them into a logical schema. The developer interface may provide schema editors, SQL entry, validation messages and application interfaces.

A **query processor** parses/checks a query, resolves objects with schema metadata, chooses an execution approach and arranges retrieval/update. An index may help its plan; the user states the desired result rather than an instruction to walk a particular disk layout. Do not claim every DBMS uses exactly the same internal stages.

Integrity tools include suitable types, primary/foreign keys, required fields and range/other constraints. They reject some invalid data but cannot discover every incorrect real-world fact. Access rights can separate reception (read members, add visits), accounts (read fees) and administration (schema changes). Individual accounts support accountability; groups/roles simplify granting shared rights. Grant only required operations, review membership and revoke old access. Rights do not replace backup, secure implementation or staff practice. The SQLite library here does not supply a server-style user/group privilege system: discuss or model roles on paper, not as a claim that a Python if statement secures a database.

Backups should have a schedule based on tolerated data loss, protected copies separate from the live store, retention and tested restoration. Backing up an inconsistent collection of open files may not produce a usable snapshot; use supported database procedures. A backup is not high availability, and an untested backup may fail when needed. Recovery includes restoring a known copy, checking consistency and deciding how to recover legitimate later changes. The lab's in-memory backup only illustrates independent state and disappears when the process closes.

## 8.3 SQL: definitions and data operations
SQL is used for structure definition and for querying/changing data. **DDL** changes the schema; **DML** retrieves or maintains records. Syntax varies by DBMS. For exam practice use the syllabus forms; for executable labs use the explicitly labelled SQLite equivalents. Do not treat a dialect quirk as an exam rule.

### Type choices
| Type in syllabus scope | Suitable use | Reason/caution |
|---|---|---|
| CHARACTER | a fixed one-character category | text, even if a digit looks numeric |
| VARCHAR(n) | a bounded variable-length name | choose n using realistic requirements |
| BOOLEAN | a true/false flag | not free-text Yes/Maybe/No |
| INTEGER | a count or whole-number identifier | leading-zero codes may need text instead |
| REAL | approximate measured value | binary representation may not exactly store money |
| DATE | calendar day | not an arbitrary text date in a well-typed DBMS |
| TIME | time of day | not automatically a duration |

SQLite uses type affinity: VARCHAR(40) does not enforce a 40-character maximum. It has no dedicated Boolean/date/time storage classes; labs use integer 0/1 or ISO-formatted text when needed. A DATE declaration alone in SQLite does not validate a calendar date. These are practical differences, not permission to ignore types in design. Currency is REAL only to match the introductory scope; real financial applications generally use an appropriate exact representation.

### DDL worked forms (portable teaching notation)
~~~sql
CREATE DATABASE Workshop;
CREATE TABLE Member (
    MemberID INTEGER NOT NULL,
    MemberName VARCHAR(40),
    House VARCHAR(20),
    PRIMARY KEY (MemberID)
);
CREATE TABLE Visit (
    VisitID INTEGER NOT NULL,
    MemberID INTEGER NOT NULL,
    Minutes INTEGER,
    Fee REAL,
    VisitDate DATE,
    PRIMARY KEY (VisitID),
    FOREIGN KEY (MemberID) REFERENCES Member(MemberID)
);
ALTER TABLE Member ADD COLUMN Active BOOLEAN;
~~~
CREATE DATABASE names a new database in supporting products. SQLite instead opens a database file or :memory: via connect, and does not execute that command. A table definition names columns/types and constraints; a key clause is not a new data column. Adding a column with ALTER TABLE changes the definition, not just one row. Some DBMSs permit ALTER TABLE ... ADD PRIMARY KEY ... or ADD FOREIGN KEY ...; SQLite does not generally add those constraints that way. Declare them in CREATE TABLE in these labs. Copying a whole table's data to a file is not CREATE DATABASE.

### Reading records: predict before running
~~~sql
SELECT VisitID, Minutes FROM Visit
WHERE Minutes >= 30
ORDER BY Minutes DESC, VisitID ASC;
~~~
Output is (102,40), (104,40). WHERE filters individual rows. ORDER BY determines presentation order; without it no row order is guaranteed. SELECT * selects all columns but a named projection is clearer when only a few are required.

~~~sql
SELECT Member.MemberName, Visit.Minutes
FROM Member INNER JOIN Visit ON Member.MemberID = Visit.MemberID
WHERE Visit.Minutes >= 30
ORDER BY Member.MemberName ASC, Visit.VisitID ASC;
~~~
Output is (Asha,40), (Chika,40). The ON condition matches the foreign key to its referenced key. Asha can occur more than once when the threshold is 0 because several visits match; this is not necessarily a duplicate-data error. An INNER JOIN excludes a member with no matching visit. Missing the correct linking condition can create unrelated combinations. Qualify ambiguous attribute names.

~~~sql
SELECT MemberID, COUNT(*), SUM(Minutes), AVG(Minutes)
FROM Visit GROUP BY MemberID ORDER BY MemberID;
~~~
Outputs: (1,2,65,32.5), (2,1,15,15.0), (3,1,40,40.0). GROUP BY makes one result group for each member ID. COUNT(*) counts rows, SUM totals a numeric expression and AVG divides the total of non-null inputs by their number. COUNT(column) ignores null values; COUNT(*) does not. For the seeded non-null Minutes values, overall SUM is 120 and AVG is 30. A WHERE condition applies before grouping. Do not select an ungrouped name beside an aggregate without a justified grouping/join design merely because a lenient DBMS accepts it.

### Maintaining records: inspect the target set first
~~~sql
INSERT INTO Visit (VisitID, MemberID, Minutes, Fee, VisitDate)
VALUES (105, 2, 20, 2.0, '2027-01-07');
UPDATE Visit SET Minutes = 30, Fee = 3.0 WHERE VisitID = 105;
DELETE FROM Visit WHERE VisitID = 105;
~~~
INSERT creates a record with a new unique key and valid member reference. UPDATE changes fields of existing records; DELETE removes matching records, not the table definition. Omitting WHERE on UPDATE or DELETE affects every row. In a safe local exercise, run a SELECT using the intended WHERE first, note the expected row count, execute inside a transaction and check the outcome. A rollback can undo uncommitted DML work; it is not a replacement for a backup. Transactions and Python placeholders are implementation extensions here. Bind Python values with ? placeholders rather than assembling SQL text from input. No adversarial input or attack lab is needed to learn safe parameter use.

The official section 8 scope uses at most two tables for the DML scripts: practise SELECT/FROM, WHERE, ORDER BY, GROUP BY, INNER JOIN, SUM, COUNT, AVG and INSERT/DELETE/UPDATE. CREATE DATABASE, CREATE TABLE with the seven type families above, ALTER TABLE, primary/foreign key definitions are the DDL focus. Multi-table design may involve more relations, but this pack's assessed SQL never requires more than two in one statement. Product administration, advanced joins/subqueries and HAVING are not prerequisites for these exercises.

## Self-explanation checkpoint
Explain why Visit.MemberID may repeat while Member.MemberID must not. Answer: several visits may refer to the same member; the referenced primary key identifies one member uniquely. Explain why 1NF alone does not remove host-name repetition. Answer: atomic fields may still have partial/transitive dependencies. Explain why a correct key constraint does not prove accuracy. Answer: a wrong but existing member ID can still satisfy it.

## Sources and next work
Read sections 8.1–8.3 of the [official version 3 syllabus](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf); see [resources](resources.md) for product documentation and optional free lectures. Complete [pre-class](pre-class.md), [practicals](practicals.md) and [post-class](post-class.md). Public teacher feedback/solutions are separate; avoid opening them before an independent attempt.
