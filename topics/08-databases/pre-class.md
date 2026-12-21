# Pre-class preparation — Topic 8

25–30 minutes, no installation required for the first lesson. Read the 8.1 sections of [reading](reading.md); save the whole repo ZIP later for offline slides/Python. All examples are fictional. Make an independent attempt before the teacher feedback below; no real member information is needed.

1. (5 min) Reception and accounts both store a member's house. Only reception updates it. Explain the inconsistency and propose where that fact should live.
2. (5 min) For Member(MemberID,MemberName,House), label entity, record, attribute and value. Explain why one unique-looking list of names does not make names a reliable primary key.
3. (5 min) Member 1 has visits 101 and 102. Identify the keys that may repeat and those that may not. Draw the one-to-many relationship and label the FK side.
4. (5 min) A record has EventList='Clay,Print'. What makes this awkward for individual event searches? Propose one row per booking without claiming this alone proves 3NF.
5. (5 min) Predict the row IDs returned by SELECT VisitID FROM Visit WHERE Minutes >= 30 ORDER BY VisitID using the reading fixture. Classify CREATE TABLE and UPDATE as structure/data work. Record confidence and one question.

## Teacher feedback — reveal after attempt
1. Two copies of one fact disagree; keep the member's house in Member and refer to MemberID from visits. A DBMS/shared schema helps but application design and permissions still matter.
2. Member is an entity type; a row such as (1,Asha,Cedar) is a record; House is an attribute; Cedar is a value. Future members can share names, so sample uniqueness is insufficient.
3. Member.MemberID and Visit.VisitID are unique identifiers in their respective tables; Visit.MemberID repeats for different visits to one member. Each visit references one member; a member has zero/many visits under the stated rules.
4. Store atomic event references as separate booking rows. This enables selection per event, but dependencies and keys still need analysis for 2NF/3NF.
5. 102 and 104. CREATE TABLE is DDL; UPDATE is DML. Feed confidence into lesson 1 grouping, not grades.

Bring predictions rather than copied syntax. If Python/sqlite3 is unavailable, paper tracing completes the preparation; the teacher can demonstrate execution in class.
