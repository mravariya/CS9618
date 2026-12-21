# Twenty formative checks — Topic 10

Original low-stakes questions, in syllabus order. Attempt first, justify aloud/in writing, then use the separate feedback. Each item is a diagnostic prompt, not a Cambridge past-paper question. Public feedback must be removed from closed handouts.

## Student questions
1. A kit code is "002R". Choose a scalar type and justify it rather than merely naming it.
2. Distinguish suitable types for 4 whole units, 4.25 measured kilograms, a one-letter bay, a returned flag and a due day.
3. Explain the difference between LoanRecord as a type and TodayLoan as an instance.
4. Write an assignment to update TodayLoan.Returned and a statement reading TodayLoan.Code. Must all other fields change?
5. ARRAY[4:9] contains how many elements? Name the bounds and explain whether index3 is valid.
6. Select 1D or2D for daily totals over six days versus stock by three shelves and six days. Justify both.
7. Write declarations for six INTEGER totals indexed1..6 and a three-by-six INTEGER grid with both lower bounds1.
8. For rows [2,4,1] and [3,0,5], output the row totals. Where should an accumulator be reset in nested loops?
9. A linear search of [6,2,6,9] stops at the first match for6. Give the result with one-based indexing. What does a result0 mean in this contract?
10. What result and how many comparisons arise when searching that array for8? Does linear search require sorted input?
11. Perform one left-to-right ascending bubble-sort pass on [6,2,5,1]. What fact is established at the end of that pass?
12. Why does a loop compare positions I and I+1 only while I<Last? Explain the need for Temp during a swap.
13. Explain what resetting Swapped=FALSE before each pass enables. What happens for an already sorted two-element array?
14. Give a reason to save a file instead of relying only on an in-memory array between program runs. Is this a backup guarantee?
15. An existing text file contains three lines. Contrast READ, WRITE and APPEND in terms of the content they preserve/change.
16. Explain why a blank line is not EOF. How many READFILE operations should an empty existing file receive in an EOF-before-read loop?
17. Give a task suited to a stack and one to a queue; justify each by the next removal, not by naming an operation alone.
18. A capacity2 stack holds A then B, bottom to top. Edit top to C, then pop twice. Give outputs and the result of another pop. Is arbitrary middle editing a basic stack operation?
19. A capacity3 circular queue uses next-removal front, next-insertion rear and count. Can front=rear mean both full and empty? State how to decide and why wraparound is useful.
20. Head=2, links2→0→3→-1. Describe deleting node0, including its predecessor link and free-node reuse. Why is physical adjacency not enough to traverse a linked list?

---
## Teacher feedback and re-teach cues
1. STRING: retain leading zeros and letter. Numeric operations are not the purpose of the identifier. Re-teach meaning before appearance.
2. INTEGER, REAL, CHAR, BOOLEAN, DATE respectively, with context reasons. CHAR is one character; DATE is a calendar value, not an arbitrary formatted string. Python bool being an int subclass does not change the intended distinction.
3. The type defines fields/types; an instance stores one set of values. Multiple instances can share a type. Draw blueprint versus two filled records.
4. TodayLoan.Returned←TRUE; OUTPUT TodayLoan.Code. Only the targeted field need change. A record is not one unstructured concatenated string.
5. Bounds4 and9; count9-4+1=6. Index3 is outside this declaration. Re-teach inclusivity with six labelled cells.
6. 1D for one axis of daily totals, 2D for the shelf/day relationship. A 2D grid does not make mixed-type record fields interchangeable.
7. DECLARE Totals : ARRAY[1:6] OF INTEGER; DECLARE Stock : ARRAY[1:3,1:6] OF INTEGER. Both dimensions need bounds.
8. Totals7 and8; reset once for each new row, outside its inner column loop. Resetting inside produces only the last value; resetting once outside both produces cumulative rows.
9. Position1;0 means absent, not an accessible position in an array whose lower bound is1. State the contract explicitly.
10.0 after four comparisons. No sorting needed. A not-found flag/position must survive the loop.
11. [2,5,1,6];6, the largest original value, is fixed at the active upper end. One pass need not sort the whole list.
12. At I=Last, I+1 would be out of bounds; Temp preserves one old value before assignment overwrites it. Demonstrate lost information without Temp.
13. A no-swap pass proves this active range is already ordered and allows stopping. Sorted length2 gets one checking pass and no swaps, not zero passes in this algorithm.
14. Stored data can persist after the process ends and be reused. Files can still be deleted, overwritten or damaged; persistence alone is not backup.
15. READ consumes lines without intentionally replacing content; WRITE creates/replaces, destroying old content; APPEND adds after it. Mode choice is not cosmetic.
16. A blank line is a valid empty string line; EOF means no next line. Empty file: zero reads after EOF is TRUE. Missing file instead fails to open for reading.
17. Undo latest action: stack/LIFO; ordinary print waiting order: queue/FIFO. Award explanations tied to removal order, not generic “organised data”.
18. C then A; another pop is underflow/rejected. The lab's top-edit is an added correction operation; arbitrary middle editing is not native push/pop behaviour.
19. Yes in this count-based model: count0=empty, count3=full. Wrapping reuses freed earlier cells instead of exhausting the rear of a linear array. Other implementations may use other conventions; do not mix them.
20. Set link[2]=3, bypassing0. Return0 to a separate free chain; head stays2. Traversal follows stored links, not adjacent slots. Check that free and active chains do not overlap or cycle.

Use errors to select a fresh counterexample: a nonzero lower bound, duplicate search target, empty file, full circular queue or a linked node stored out of order. A corrected answer needs a reason, not only the answer key.
