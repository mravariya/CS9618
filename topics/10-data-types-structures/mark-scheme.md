# Original marking guidance — Topic 10

Teacher-only when issuing assessments. This guidance accompanies [the original 40-mark paper](assessment.md); it is not Cambridge's mark scheme. Credit technically equivalent pseudocode with consistent indexing, suitable declarations and stated assumptions. Do not double-credit the same feature. Use error-carried-forward judiciously for a consistent trace after one arithmetic slip, but not for changing FIFO/LIFO or reading past EOF. Total8+12+8+12=40.

## Q1 — 8 marks
(a) Code STRING [1], reason preserving zeros/letters rather than numeric calculation [1]. CollectionDay DATE [1], reason calendar comparison/valid calendar representation rather than arbitrary text [1].
(b) A coherent TYPE RepairRecord … ENDTYPE with named fields [1]; Parts INTEGER, Mass REAL, Shelf CHAR, Completed BOOLEAN all suitable [1]. Accept alternative syntax only if clearly typed and record-like; do not credit a plain list of unnamed values as a record definition.
(c) DECLARE Job : RepairRecord [1]; both Job.Completed←TRUE and OUTPUT Job.Parts (or equivalent explicit field read) [1]. Do not require redefining Code/CollectionDay in this part: part(b) explicitly requests four fields.

## Q2 — 12 marks
(a) DECLARE Counts : ARRAY[2:3,1:3] OF INTEGER [1]; six elements [1]; last coordinate[3,3] [1].
(b) Correct outer Row2..3 and inner Column1..3 loops [1]; reset Total to0 once per row before inner loop and add Counts[Row,Column] inside [1]; output Row/Total after each inner loop (totals6 and9) with required identifiers declared [1]. A grand total only is not the requested output.
(c) Initialise Position=1 and Found=0, suitable declarations [1]; bounded traversal through1..4 comparing to Target [1]; preserve first match and output its index or0 on absence [1]. A suitable complete pattern is below; accept equivalent FOR with a first-match guard or return/exit.

~~~text
DECLARE Position, Found : INTEGER
Position ← 1
Found ← 0
WHILE (Position <= 4) AND (Found = 0)
    IF Values[Position] = Target THEN
        Found ← Position
    ENDIF
    Position ← Position + 1
ENDWHILE
OUTPUT Found
~~~
The array access is inside the bounded loop, not in a potentially unsafe compound bounds/access expression. Continuing while overwriting Found on later duplicates loses the first-match feature.
(d) Pass1=[3,6,1,8] [1]; pass2=[3,1,6,8] and pass3=[1,3,6,8] [1 together]; Last+1 is outside the active adjacent-pair boundary and, on the initial pass, outside the declared array bound [1]. Sorting after just one pass is not correct. The question asks pass states and a bound explanation, not full sort pseudocode (that is checked in formative/practical work).

## Q3 — 8 marks
(a) File can persist between process runs for later reuse [1]. “Files are backups” without this reason is not enough.
(b) Correct declarations Line STRING and count INTEGER with count initialised0 [1]; OPENFILE "repairs.txt" FOR READ [1]; EOF-before-read loop that handles empty input [1]; READFILE, output and increment once per line [1]; CLOSEFILE and final output of count [1]. Example original solution:

~~~text
DECLARE Line : STRING
DECLARE Count : INTEGER
Count ← 0
OPENFILE "repairs.txt" FOR READ
WHILE NOT EOF("repairs.txt")
    READFILE "repairs.txt", Line
    OUTPUT Line
    Count ← Count + 1
ENDWHILE
CLOSEFILE "repairs.txt"
OUTPUT Count
~~~
(c) Count3 including the blank line [1]; WRITE creates/replaces/truncates the file and discards previous content [1]. Empty and missing files are different; the paper assumes the file exists.

## Q4 — 12 marks
(a) Stack removes most recent action/LIFO, matching undo [1]; queue removes earliest waiting job/FIFO, matching arrival order [1]. A bare acronym without relating order to the situation is insufficient.
(b) Pop C and final count1 [1 together]; reject full push/report overflow without overwriting or incrementing count [1]. A later push after the pop is possible but is not the full-state event asked about.
(c) Physical array [S,Q,R] [1]; logical removal order Q,R,S [1]; front1,rear1,count3 [1 together]; count3=full and count0=empty, so equal front/rear alone is ambiguous [1]. Credit consistent equivalent zero-based diagrams, not a silent change of pointer definitions.
(d) Allocate slot1 for X: Next[1]=2, Head=1, Free=-1, preserving old chain [1]; logical third node is physical0, so change Data[0]=Y without changing links [1]; delete logical second node (physical2) by Next[1]=0 and recycle it with Next[2]=-1, Free=2 [1]; final active chain1:X→0:Y→3:C→-1 with Head1, free chain2→-1 [1]. Any lost remainder/cycle must not earn the corresponding relinking mark. Do not award marks for implementing ADT pseudocode; explanations/diagrams suffice here.

## Feedback record
Classify each lost mark: type/record access, inclusive bound, loop placement, first-match rule, pass trace, file mode/EOF, ADT order, or pointer/free-chain state. Ask for a fresh counterexample and corrected trace. A reference-test pass cannot assess written explanations, prove general correctness or establish an examination grade.
