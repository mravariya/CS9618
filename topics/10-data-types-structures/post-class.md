# Post-class consolidation — Topic 10

30–40 minutes across the topic. Attempt before opening feedback. Original transfer tasks; no official examination questions reproduced. Use pseudocode for the required record/array/file work and labelled diagrams for ADTs.

## Student tasks
1. A repair record needs Code, Hours, Complete and VisitDay. Choose types with reasons, define a record type, declare Job and show storing/reading two fields. Keep leading zeros in Code.
2. A grid covers rows2..4 and columns1..2. State its element count and write nested loops to initialise all elements to0. Draw the coordinates of the last cell.
3. Trace ascending bubble sort on [4,1,3,2] after each full shrinking-bound pass. Search the unsorted input for3 and the sorted result for3; explain the two positions.
4. A text file contains lines "oak", "", "elm". Write pseudocode to output/count all lines. Predict the count. Explain what changes if WRITE is used instead of READ.
5. A capacity3 circular queue starts empty with front=rear=count=0. Enqueue P,Q,R; dequeue twice; enqueue S,T. Give both the physical array and logical removal order, with final pointers/count.
6. A linked list has Head=2; Next[2]=0, Next[0]=3, Next[3]=-1; data at2=A,0=B,3=C. Slot1 is free with Next[1]=-1. Insert X at front, edit logical position3 to Y, then delete logical position2. Show active/free chains after each step. Explain which link or head changes and why physical order is irrelevant.
7. Write an error-log entry: mistaken assumption, counterexample, corrected rule, fresh test. Pick one from record types, loop bounds, blank files or full/empty detection.

## Optional independent extension
Using only a temporary directory, implement a private test of file-copy preserving blank lines. For ADTs inspect the supplied array models and draw rather than memorise code. Pseudocode implementations of these ADTs are not an AS10.4 requirement.

---
## Teacher feedback — keep separate
1. Code STRING, Hours REAL if fractional hours allowed, Complete BOOLEAN, VisitDay DATE. Accept INTEGER Hours only with explicit whole-hour contract. TYPE RepairRecord / DECLARE fields / ENDTYPE; DECLARE Job : RepairRecord; assignments/read using Job.Field. DATE input can be assumed typed, not parsed from arbitrary text.
2. (4-2+1)*(2-1+1)=6; Row2 TO4, Column1 TO2, grid[Row,Column]←0; final coordinate[4,2]. Resetting a row total is different from initialising cells.
3. Pass1=[1,3,2,4]; pass2=[1,2,3,4]; pass3=[1,2,3,4] (a no-swap checking pass in this algorithm). Search positions3 before and3 after happen to agree here; do not infer that sorting always preserves positions. For target4 the positions are1 then4, which disproves that rule.
4. READ open, WHILE NOT EOF, READFILE/OUTPUT/increment, close; count3, including blank. WRITE replaces existing content and is not a reading mode; it risks losing the original before any meaningful read.
5. Final data [S,T,R], front2, rear2, count3; removal order R,S,T. Equal pointers can mean full or empty, so inspect count. Dequeues returned P thenQ.
6. Start2→0→3→-1; Free1→-1. Insert1:X, Next[1]=2, Head1, Free=-1. Edit logical3 means slot0 becomesY, links unchanged. Delete logical2 (slot2) by Next[1]=0; returned node2 becomes free with Next[2]=-1, Free2. Active1:X→0:Y→3:C→-1. Do not change Head when deleting that middle node. Contrast deleting head, which must advance Head.
7. Credit a specific counterexample and a correction that predicts a new case. “Careless” is not a diagnosis. Require a fresh explanation after revealing feedback, not just a copied answer.
8. 
