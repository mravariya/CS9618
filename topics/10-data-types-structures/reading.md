# Student reading — Topic 10: data types and structures

Original material for Cambridge 9618, 2027–2029 version 3, AS Paper 2. Read in order: **10.1 → 10.2 → 10.3 → 10.4**. [Official syllabus](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) and [pseudocode guide](https://www.cambridgeinternational.org/Images/721401-2027-2029-pseudocode-guide.pdf) are authoritative; examples below are new, not copied examination material. The Python models support understanding but do not replace written pseudocode. Paper 3 is Advanced Theory; Paper 4 is the programming Practical.

## 10.1 — Match the representation to the meaning
A data type determines which values and operations make sense. A count of loaned tripods is INTEGER: 3 is sensible, 3.7 is not a count of whole tripods. A measured mass may be REAL. A bay label such as 'B' is CHAR (one character), whereas a kit identifier such as "007B" is STRING. Leading zeros are part of that identifier, so converting it to an integer would lose information. BOOLEAN represents TRUE or FALSE, not the text "False". A due day is DATE: a calendar value can be compared as a date; comparing arbitrary formatted strings need not give calendar order. DATE is not just a displayed date format. Rate is modelled as REAL for this course; binary floating point is not a recommendation for exact financial accounting.

| Item | Suitable type | Reason |
|---|---|---|
| Units on a kit loan | INTEGER | Whole-number quantity |
| Demonstration rate per unit | REAL | Fraction permitted |
| Storage bay | CHAR | Exactly one character in this model |
| Kit code | STRING | Letters and leading zeros are meaningful |
| Returned flag | BOOLEAN | Two states |
| Due day | DATE | Calendar operations, not arbitrary text order |

A record combines related named fields, potentially of different types, under one identifier. The type definition is a blueprint; a variable declared with that type is one record instance. Two instances do not mean two different type definitions. Original complete example:

~~~text
TYPE LoanRecord
    DECLARE Code : STRING
    DECLARE Units : INTEGER
    DECLARE Rate : REAL
    DECLARE Returned : BOOLEAN
    DECLARE Due : DATE
    DECLARE Bay : CHAR
ENDTYPE
DECLARE CurrentLoan : LoanRecord
DECLARE EnteredDue : DATE
INPUT EnteredDue
CurrentLoan.Code ← "007B"
CurrentLoan.Units ← 3
CurrentLoan.Rate ← 2.5
CurrentLoan.Returned ← FALSE
CurrentLoan.Due ← EnteredDue
CurrentLoan.Bay ← 'B'
OUTPUT CurrentLoan.Code, CurrentLoan.Units
CurrentLoan.Returned ← TRUE
~~~
The field access uses the instance name, a dot and a field name. Reading a field is not reading an entire file. Updating Returned need not change Code or Units. INPUT EnteredDue assumes a DATE input, not a raw-text date parser. In the Python lab a frozen dataclass is an implementation choice: return_loan creates an updated copy. The pseudocode record remains an ordinary updateable record. Python annotations alone do not validate values; make_loan adds explicit checks.

## 10.2 — Arrays organise repeated values
A 1D array is appropriate for one sequence of same-type values. Use a 2D array for a rectangular relationship where both indices matter, such as shelf by day. An element is one stored value; the index identifies its position. Lower and upper bounds are inclusive in the notation here. ARRAY[3:7] has five elements, not seven or four. ARRAY[1:2,1:3] has six. A record is suitable for the unlike attributes of one loan; an array of LoanRecord values can represent many loans because each element has the same record type.

~~~text
DECLARE Stock : ARRAY[1:4] OF INTEGER
DECLARE UseCount : ARRAY[1:2,1:3] OF INTEGER
DECLARE Row, Column, Total : INTEGER
Stock[1] ← 7
Stock[2] ← 2
Stock[3] ← 5
Stock[4] ← 1
FOR Row ← 1 TO 2
    FOR Column ← 1 TO 3
        INPUT UseCount[Row, Column]
    NEXT Column
NEXT Row
FOR Row ← 1 TO 2
    Total ← 0
    FOR Column ← 1 TO 3
        Total ← Total + UseCount[Row, Column]
    NEXT Column
    OUTPUT Row, Total
NEXT Row
~~~
Reset Total once per row, before the inner loop. For rows [4,2,0] and [1,3,5], outputs are (1,6), (2,9). The first index selects row, the second column; do not silently transpose them. In Python, grid[row-1][column-1] models these one-based bounds, but Python lists are variable length and may mix types. The lab imposes a rectangular shape and bounds contract. A list of lists is not a promise of contiguous 2D memory. Create independent rows; [[0]*3]*2 aliases the same row twice.

### Linear search — first match or explicit absence
Search does not require ordered input. Walk from the lower bound, compare, and stop at the first match or after the last element. In the original fragment below N is the number of occupied elements (0..4); zero is not a valid index in Stock, so Found=0 is an unambiguous result. Nested IF avoids assuming short-circuit evaluation of an out-of-range access.

~~~text
DECLARE N, Position, Found, Target : INTEGER
// Stock declared and its occupied elements initialised; N and Target supplied
Position ← 1
Found ← 0
WHILE (Position <= N) AND (Found = 0)
    IF Stock[Position] = Target THEN
        Found ← Position
    ENDIF
    Position ← Position + 1
ENDWHILE
OUTPUT Found
~~~
The array access occurs inside the loop only after Position<=N has been tested. For [7,2,5,1], Target=5 gives Found=3. For target 8, Found stays zero after four comparisons. For N=0 no access is attempted. If duplicates exist, the first is returned. Do not output the final Position as the found position: Position has already advanced.

### Bubble sort — adjacent comparisons, repeated passes
Here is an original ascending sort of the first N occupied elements of Stock, with N in 0..4. Declare the array as above; input and validation of N happen before this fragment.

~~~text
DECLARE Last, I, Temp, N : INTEGER
DECLARE Swapped : BOOLEAN
Last ← N
Swapped ← TRUE
WHILE (Last > 1) AND Swapped
    Swapped ← FALSE
    FOR I ← 1 TO Last - 1
        IF Stock[I] > Stock[I + 1] THEN
            Temp ← Stock[I]
            Stock[I] ← Stock[I + 1]
            Stock[I + 1] ← Temp
            Swapped ← TRUE
        ENDIF
    NEXT I
    Last ← Last - 1
ENDWHILE
~~~
Never loop I to Last: I+1 would exceed the active range. Each full left-to-right pass places the largest remaining value at the active upper end. From [7,2,5,1]: pass1 [2,5,1,7], pass2 [2,1,5,7], pass3 [1,2,5,7]. The unsorted prefix shrinks. An already sorted array needs one checking pass when N>=2; N=0 or 1 needs none. Reset Swapped at the start of each pass; otherwise the early-stop test is meaningless. Swap through Temp or the first assignment would overwrite information. Equal values need not swap. Sorting changes positions: an index found before sorting may refer to a different item afterwards. The reference Python function sorts a copy, rather than changing its argument; that contract difference is explicit.

## 10.3 — Files preserve data between runs
Arrays and records in a running process normally disappear when it ends. A stored file can retain data for a later run and can hold more data than one wants to load at once. Persistence is not a guarantee against deletion, disk failure or an incorrect WRITE. Backup and access control are separate issues.

A text file contains zero or more lines. Reading a line gives a STRING; digits in a line are not automatically an INTEGER. Conversion and validation are separate work. The lab deliberately stores arbitrary lines without parsing them. A blank line is data and is not end-of-file. Whitespace-only lines must not accidentally disappear.

Choose a mode deliberately: READ consumes existing content, WRITE replaces existing content (or creates a new file), APPEND adds after existing content. Opening with WRITE merely to read is destructive. Close the file when finished. EOF tests whether another line is available, before attempting the next read in this pattern:

~~~text
DECLARE Line : STRING
DECLARE LinesRead : INTEGER
LinesRead ← 0
OPENFILE "loan-notes.txt" FOR READ
WHILE NOT EOF("loan-notes.txt")
    READFILE "loan-notes.txt", Line
    OUTPUT Line
    LinesRead ← LinesRead + 1
ENDWHILE
CLOSEFILE "loan-notes.txt"
OUTPUT LinesRead
~~~
An empty file yields zero lines; a file containing the three lines "kit", "", "return" yields three, including the blank. Missing file and empty file are different situations. The example assumes the input file exists. Output creation and later addition, with separate opens:

~~~text
OPENFILE "summary.txt" FOR WRITE
WRITEFILE "summary.txt", "Morning checks"
CLOSEFILE "summary.txt"
OPENFILE "summary.txt" FOR APPEND
WRITEFILE "summary.txt", "Afternoon checks"
CLOSEFILE "summary.txt"
~~~
Both lines now remain. Replacing APPEND with WRITE would discard the morning line. Python with open(...) closes even when an exception occurs. Python file iteration handles EOF without a visible EOF function; read_lines removes only a line terminator, not all whitespace. Work only in TemporaryDirectory so that replacement experiments cannot damage existing work. The writer always terminates its own lines; appending to an unrelated pre-existing file lacking a final newline could join text, so that is outside this lab's round-trip contract. No binary/random-access file algorithms are required in Topic10.

## 10.4 — Abstract behaviour versus concrete storage
An abstract data type (ADT) describes stored data together with permitted operations, without fixing the memory layout. Stack, queue and linked list are examples here. Choosing an ADT is about the operations and ordering a task needs; choosing arrays/indices is an implementation decision. For AS section10.4 explain, justify and trace add/edit/delete operations and array implementations. Writing ADT pseudocode is not required by this section; the Python extension is a learning model, not a new examination requirement.

### Stack: most recent first
A stack removes the most recently added item: LIFO. For an undo history, push "draw circle", push "move circle"; the first pop returns "move circle". The basic interface offers push, pop and often peek, not arbitrary middle access. Our lab additionally permits editing the top, interpreted as correcting the most recent command before it is removed. Editing a buried item is not a native stack operation: remove the overlying items and later restore them, or choose another structure.

With capacity3 and one-based array storage, Top=0 denotes empty. Push A stores at1 and sets Top=1; push B gives Top=2; edit top to C leaves Top=2; pop returns C and decrements to1. Top=3 is full: another push must report overflow without overwriting. Pop when Top=0 is underflow. Physical data may remain in a cell after pop, but only the active range is logically stored. The Python model uses zero-based slots and count; its top index is count-1 and empty is -1. Never mix these two pointer conventions.

### Queue: oldest first
A queue is FIFO: enqueue joins the rear, dequeue removes the front. A printer queue normally serves the earliest waiting job first; urgent-priority handling would be a different policy. Editing the front in our trace changes its value without moving it ahead or behind another item. Removing an arbitrary middle item is not a basic FIFO dequeue.

A simple linear array queue can exhaust the rear even though earlier cells are free. A circular queue reuses those cells by wrapping. For zero-based capacity3 storage the lab uses front=next removal, rear=next insertion, and count. Initially (front,rear,count)=(0,0,0). Enqueue A,B,C gives (0,0,3), full. Dequeue returns A giving (1,0,2). Enqueue D stores at0 giving (1,1,3). Logical order is B,C,D, not physical D,B,C. Empty is count=0, full is count=capacity; front=rear alone cannot distinguish them in this representation. Pointer wraps as (index+1) MOD capacity. Both checks happen before changing data.

### Linked list: follow links, not neighbouring addresses
A linked list holds nodes containing data and a link to the next node. A head/start link identifies the first node; a null link ends traversal. Logical order need not match physical slot order. The single-link model here supports insertion at front, changing data at a logical position, and deletion at a position. It is useful for a changing sequence when relinking is wanted, though finding a position may still require a traversal. Array-backed storage has fixed capacity; linked does not mean unlimited memory.

Original physical array example (indices0..3, -1=null):

| Slot | Data | Next |
|---|---|---|
|0|Map|2|
|1|unused|-1|
|2|Rope|3|
|3|Lamp|-1|

Head=0, Free=1. Active order is Map→Rope→Lamp. Free points to a separate chain of unused slots. To insert Tent at front: reserve slot1, advance Free to -1, put Tent there, set Next[1]=old Head=0, and set Head=1. To edit logical position2 now, follow one link from1 to0 and change Map to Compass; do not assume physical slot2. To delete Rope (physical2), set Next[0]=3 so traversal bypasses2; link freed slot2 to the old free chain and set Free=2. Active order is Tent→Compass→Lamp. The last active link is still -1. Deleting the first node instead changes Head. Losing the old head or failing to connect the predecessor can orphan the rest of the list. Free and active chains must be disjoint, acyclic and together account for all slots in this fixed-capacity model.

## Choose and check
Choose a record for one mixed-field item, a 1D array for a bounded sequence, a 2D array for a rectangle, a stack for latest-first removal, a queue for arrival order, and a linked list when explicit sequence links and changes are relevant. These are not interchangeable slogans: state the required operation and explain why its order matters. Use normal, boundary and erroneous cases: empty/full ADTs, array first/last/out-of-range, duplicate/missing search targets, sorted/reverse/short sort inputs, empty/blank-line files. A test passing does not prove every input correct, and reference tests do not mark written explanations or pointer diagrams.

Continue with [practicals](practicals.md), [formative checks](quiz.md) and [post-class transfer](post-class.md). Teacher feedback and reference code are public: attempt the tasks independently first.
