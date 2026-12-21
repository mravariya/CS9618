# Post-class consolidation — Topic 8

Complete after the six-lesson sequence (35–45 minutes). Teacher feedback is below, separate from the closed summative paper. Use invented data only. Link each correction to the rule it demonstrates, not just the answer.

1. Explain a file-based update anomaly using a workshop host. Write a better relational location for HostName.
2. In Booking(MemberID,EventID,MemberName,Title,HostID,HostName,Seats), state the assumed composite key and dependencies, then write 2NF and 3NF relations with PK/FK labels.
3. A member may hold at most one locker, and a locker at most one member. Draw this relationship. Contrast it with members attending several events and events having several members. Show the bridge key for the latter.
4. A receptionist may add visits but must not change table definitions. An administrator manages schema and recovery. Propose a rights matrix and explain why the SQLite lab is not server access control. Distinguish logical schema, dictionary, developer interface and query processor.
5. Write DDL to add a BOOLEAN Active column to Member; explain the practical meaning/limits of this declaration in SQLite. Give separate appropriate uses of CHARACTER, VARCHAR(n), INTEGER, REAL, DATE and TIME.
6. Using the reading data, write a two-table query returning House and SUM(Minutes), grouped by House and ordered by House. Predict exact output. Explain why filtering Minutes before grouping changes the total.
7. On paper insert visit 105 for member 2 (20 minutes, fee 2, date 2027-01-07), update only that visit to 30 minutes/fee 3, then delete only that visit. State the danger of dropping either WHERE.
8. In a private lab copy, add a test that rejects an inconsistent HostName and a test that snapshot refuses an open transaction. Explain why passing 30 methods after adding them would still not prove general correctness. Write an error log: prediction → observation → rule → new check.

## Teacher feedback and suggested evidence
1. If HostName is repeated in many event/booking rows, changing one copy leaves disagreement. Host(HostID PK,HostName) stores the host fact once; Event retains HostID FK.
2. Dependencies: MemberID→MemberName; EventID→Title,HostID; HostID→HostName; pair→Seats. 2NF: Member; Event(EventID PK,Title,HostID,HostName); Booking(MemberID PK/FK,EventID PK/FK,Seats). 3NF splits Host out of Event, leaving Event(EventID PK,Title,HostID FK). MemberName belongs to Member; Seats belongs to the pair, not to Event alone.
3. Locker allocation is at most one-to-one (optional end labels matter). Member/Event is many-to-many; Booking has composite PK(MemberID,EventID) with both also FKs, assuming one booking per pair.
4. Reception: read Member, read/insert Visit, no DDL or arbitrary deletion. Admin: authorised schema/backup/restore, reviewed access. Accounts may read fee reports only. Individual accounts plus role/group rights in a suitable DBMS support this. SQLite Python code has no such built-in server privilege model. Schema is structure; dictionary metadata describes that structure; developer tools define/use it; processor interprets/executes queries.
5. ALTER TABLE Member ADD COLUMN Active BOOLEAN; SQLite stores Boolean values by convention (usually integer 0/1), not a dedicated Boolean class; extra validation would be needed. CHARACTER: category symbol; VARCHAR(40): name; INTEGER: count; REAL: approximate measurement; DATE: calendar day; TIME: time of day. SQLite also does not enforce VARCHAR length or calendar validity merely from those type names.
6. SELECT Member.House, SUM(Visit.Minutes) FROM Member INNER JOIN Visit ON Member.MemberID=Visit.MemberID GROUP BY Member.House ORDER BY Member.House; Output (Cedar,105),(Oak,15). WHERE Minutes>=30 would exclude 25 and 15 before grouping, leaving Cedar=80 and no Oak group.
7. Follow the named-column INSERT example in reading and WHERE VisitID=105 in UPDATE/DELETE. Other four visits remain unchanged and final count is 4. Without WHERE, UPDATE/DELETE affects all rows. Check target rows before changing and verify rowcount afterward.
8. Use assertRaises(ValueError) with changed host name for an existing host ID; start an uncommitted INSERT before snapshot, then roll back and close. Tests sample behaviours only. A good error log explains, for example, why GROUP BY is not sorting and adds ORDER BY as a separate check.

Next retrieval: after two days, redo a normalisation justification and one join/group query without notes; after a week, use a new invented dataset. See [quiz](quiz.md) and the independently administered [assessment](assessment.md).
