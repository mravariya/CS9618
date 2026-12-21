# Original Topic 8 assessment — student paper

9618 sections 8.1–8.3; 50 minutes; 40 marks. Independent Cambridge-style practice, NOT a Cambridge paper or a grade prediction. All questions and data are original. No calculator required. Answer on separate paper. State assumptions and use consistent SQL notation. DML questions involve at most two tables. Python/SQLite-specific syntax is not required. Teacher: issue this file only, not the public solutions, notes, quiz feedback or separate marking guidance.

## 1 — Identity and retrieval (6 marks)
A workshop keeps Member(MemberID,MemberName,House) and Visit(VisitID,MemberID,Minutes,Fee,VisitDate). A member may have many visits or none; each visit belongs to one member. MemberID and VisitID are their tables' primary keys.

(a) Explain what it means that MemberID is the primary key, including its relationship to candidate keys. [2]
(b) Explain why Visit.MemberID can repeat while referential integrity must still be maintained. [2]
(c) House is used frequently to find a small subset of members. Explain one possible benefit and one cost of indexing it. [2]

## 2 — From booking sheets to a design (10 marks)
A booking sheet stores MemberID,MemberName,EventID,Title,HostID,HostName,Seats. A member has one stored name; each event has one title and one host; each host has one stored name. Members may book many events and each event may be booked by many members. Only one booking per member/event is allowed. Seats is the quantity for that member's booking, not the event capacity. An earlier sheet held several event details in one cell.

(a) Describe how to bring the earlier sheet into 1NF. [1]
(b) Identify the composite booking key and give two partial dependencies in the atomic booking sheet. [3]
(c) Produce a 3NF relational design, stating all primary and foreign keys. Explain the transitive dependency removed. [4]
(d) Document the final design with an E-R diagram (text notation allowed), showing the relationships around Booking and Host/Event. [2]

## 3 — Managing the service (6 marks)
(a) Explain what the data dictionary stores and how it helps a developer checking a schema. [2]
(b) Explain the role of the query processor rather than just naming an SQL editor. [1]
(c) Reception should add visits but not redefine tables. Propose an appropriate rights arrangement. [1]
(d) The live database is lost. Explain two features of a useful backup/recovery arrangement. [2]

## 4 — Defining structure (8 marks)
Write SQL for the following. Use a product supporting CREATE DATABASE for part (a); do not replace that part with a Python call.

(a) Create a database named Studio. [1]
(b) Create table Visit with VisitID INTEGER primary key, MemberID INTEGER required, Minutes INTEGER, Fee REAL and VisitDate DATE. MemberID refers to the existing Member table's MemberID. Include the primary and foreign key clauses. [5]
(c) Alter Member to add an Active BOOLEAN column. [1]
(d) Give an appropriate syllabus type for a variable-length MemberName of up to 40 characters. [1]

## 5 — Data questions and maintenance (10 marks)
Use this new assessment dataset, not the reading fixture:

| MemberID | MemberName | House |
|---|---|---|
| 11 | Davi | Pine |
| 12 | Ema | Ash |
| 13 | Femi | Pine |

| VisitID | MemberID | Minutes | Fee | VisitDate |
|---|---|---|---|---|
| 201 | 11 | 10 | 1.00 | 2027-02-01 |
| 202 | 11 | 30 | 3.00 | 2027-02-02 |
| 203 | 12 | 20 | 2.00 | 2027-02-02 |
| 204 | 13 | 40 | 4.00 | 2027-02-03 |

(a) Write a two-table query returning MemberName and Minutes for visits of at least 30 minutes, ordered by MemberName ascending, then VisitID ascending. [4]
(b) Write a one-table query returning each MemberID and SUM(Minutes), grouped by member and ordered by MemberID. State the three output rows. [3]
(c) Write SQL inserting visit 205 for member 12, 10 minutes, fee 1.00 and date 2027-02-04. [1]
(d) After that insert, write SQL changing only visit 205 to 20 minutes and fee 2.00, and then removing only visit 205. [2]

End of student paper. Total: 6 + 10 + 6 + 8 + 10 = 40.
