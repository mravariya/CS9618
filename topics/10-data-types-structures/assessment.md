# Original summative assessment — Topic 10

**40 marks · suggested 50 minutes · AS Paper 2 preparation, 9618 2027–2029 version3.** Independent original questions, not Cambridge examination material. No grade boundaries or endorsement implied. Answer in pseudocode where requested; use labelled traces/diagrams for ADTs. ADT pseudocode is not required. No computer or reference code needed. Teacher: separate [marking guidance](mark-scheme.md), solutions, tests and quiz feedback before issuing. This public repository cannot conceal answers.

## Question 1 — Repair records [8]
A workshop stores one repair with a code (which may start with zero and contain letters), a whole number of parts, a measured mass, a one-letter shelf, a completed flag and a collection day.

(a) Choose suitable data types for Code and CollectionDay. Justify each choice. [4]

(b) Write a pseudocode definition for RepairRecord containing Parts, Mass, Shelf and Completed with suitable types. [2]

(c) Declare Job using RepairRecord. Show an assignment marking Job complete and a statement outputting its parts count. [2]

## Question 2 — Array processing [12]
A 2D INTEGER array Counts has rows2..3 and columns1..3. The rows contain [4,0,2] and [1,3,5]. A separate 1D INTEGER array Values has bounds1..4 and contains [8,3,6,1].

(a) Declare Counts with its bounds. State the number of elements and the coordinate of the last cell. [3]

(b) Write pseudocode outputting each row's total using nested loops and an accumulator. [3]

(c) Write pseudocode for a linear search of Values for Target. Return the first matching position or0 if absent. Include the case where no element matches. Assume Values and Target are declared/initialised; declare your other identifiers. [3]

(d) Give Values after each full left-to-right pass of an ascending bubble sort with a shrinking active upper bound. Explain why the comparison loop must not compare Values[Last] with Values[Last+1]. [3]

## Question 3 — Text files [8]
An existing text file "repairs.txt" has three lines: "opened", a blank line, and "closed".

(a) Explain why a program might save these lines in a file instead of only retaining an array in memory. [1]

(b) Write pseudocode to open this file for reading, output every line, count the lines and output that count, and close the file. Include declarations. The same algorithm must work for an empty existing file without an invalid read. [5]

(c) State the count for the stated file. Explain what an OPENFILE FOR WRITE operation would do to existing content. [2]

## Question 4 — ADT behaviour and array representations [12]
(a) Justify a stack for undoing the most recent drawing action, and a queue for serving ordinary print jobs in arrival order. [2]

(b) A capacity2 stack uses zero-based array slots and count; the top index is count-1. Starting empty, push A, push B, edit the top to C, pop. Give the popped value and final count. Explain what a third push **before that pop** should do when the stack is full. [2]

(c) A circular queue of capacity3 has next-removal front, next-insertion rear and count, all initially0. Enqueue P,Q,R; dequeue once; enqueue S. Give the physical array, logical removal order, final front/rear/count and explain how full is distinguished from empty. [4]

(d) An array-backed linked list has Head=2, Free=1 and the table below; -1 means null.

| Slot | Data | Next |
|---|---|---|
|0|B|3|
|1|unused|-1|
|2|A|0|
|3|C|-1|

Describe adding X at the front using slot1; then editing logical position3 to Y; then deleting logical position2 and returning that node to the free chain. State the final active order and the link/head/free changes needed. [4]

**End — 8+12+8+12=40 marks.** Check bounds, blank-line handling and pointer conventions. No actual past-paper questions or marking text are reproduced.
