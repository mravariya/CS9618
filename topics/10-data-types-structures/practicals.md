# Five practicals and challenges — Topic 10

Original tasks for sections 10.1–10.4, in syllabus order. Python 3.10+, standard library only. These are models for reasoning, not replacement Paper 2 notation. ADT implementation code is an enrichment activity: AS 10.4 requires explanations, array representations and operation traces, not writing ADT pseudocode. Allow about 35 minutes per lab plus optional challenge time. Some work belongs after class; see [instructor plan](instructor.md).

## Setup and evidence
Download and extract the complete repository. Work in this topic folder on a copy of [starter.py](starter.py). No installation or internet is needed. Run reference checks with:

~~~sh
python -m unittest discover -s topics/10-data-types-structures -p 'test_*.py' -v
~~~

Run that command from the repository root. The supplied tests import **solutions**, so a green run checks the reference, not a learner's starter. To test learner work, make a private copy of the test file and change its import from solutions to starter. Do not commit that import change. Keep [solutions.py](solutions.py) and [test_solutions.py](test_solutions.py) away from a closed assessment. All names and records are invented. Never supply a path to an existing personal file; Lab 4 must use TemporaryDirectory. No real accounts, networks or personal data are needed.

For each lab submit: a prediction before execution, implementation, observed result, a normal/boundary/error test table, one explained correction and the requested written representation. Reference tests are examples, not a proof of correctness or a mark for diagrams.

## Lab 1 — A record is one related item (10.1)
**Purpose:** preserve the meaning and types of a kit loan. Implement make_loan and return_loan using the supplied Loan dataclass. Fields: code STRING, units INTEGER, rate REAL, returned BOOLEAN, due DATE and bay CHAR.

**Contract:** code is a non-empty Python str; units has exact type int and is non-negative (True is not accepted); rate has exact type int or float, is non-negative and finite; returned has exact type bool; due has exact type datetime.date; bay is a str of length one. Invalid fields raise ValueError. Store rate as float. Do not invent conversion rules: the caller supplies a date object. return_loan returns an updated record with returned=True and does not mutate its input. Dataclass annotations alone do not enforce these checks; frozen records are a Python modelling choice, not a claim that pseudocode records cannot change.

1. Build code="007B", units=3, rate=2.5, returned=False, due=date(2027,2,6), bay='B'. Predict the six fields.
2. Implement checks before creating the record. Explain why converting code to int is wrong.
3. Read code and units, update the return flag using return_loan and compare old/new values.
4. Test zero units/rate, units=True, negative rate, invalid date string and two-character bay.
5. Write a complete original TYPE definition and pseudocode to declare one instance, store inputs in fields and output two fields. Distinguish the type name from the instance name.

**Expected evidence:** valid fields survive; the old record remains unreturned while the new one is returned; invalid samples are rejected. **Challenge:** add a second loan without creating a second record type; propose an array-of-records declaration. Do not add unchecked new fields to the required API.

## Lab 2 — Bounded arrays and a rectangular grid (10.2)
**Purpose:** connect the two indices to a stated meaning. Rows are two shelves, columns three days. Use [[4,2,0],[1,3,5]].

Implement cell(grid,row,column): indices are one-based; a non-empty rectangular grid is required. Empty/ragged shape raises ValueError; non-int or out-of-range indices raise IndexError. Explicitly reject zero and negative indices rather than accepting Python's wrap-from-end behaviour. Implement row_totals(grid): return one sum per row; [] returns []; any empty or ragged row raises ValueError. Values for this lab are integers; arbitrary value-type validation is not part of the contract.

1. Predict cell(grid,2,3), row_totals(grid), and the outcome of row=0.
2. Translate one-based coordinates to Python's two list indices only after checking bounds.
3. Produce a six-cell diagram labelled with both bounds and the meaning of each dimension.
4. Write pseudocode declaring ARRAY[1:2,1:3] OF INTEGER, input all values and output each row's total. Reset the accumulator in the correct loop.
5. Compare [ [0]*3 for _ in range(2) ] with [ [0]*3 ]*2 after changing the first row. Explain shared-row aliasing; do not use the second form for independent rows.

**Expected evidence:** bottom-right=5, totals=[6,9], all six coordinates accessible, invalid coordinates rejected. **Challenge:** write a separate column_totals extension and show [5,5,5], without changing row_totals. Explain why a list of lists does not guarantee contiguous rectangular memory like a simplified array diagram.

## Lab 3 — Search and sort are different operations (10.2)
Implement linear_search(values,target), returning the **first one-based** position or **0** if absent. It must work without sorting. Implement bubble_sort(values), returning (ascending_copy, pass_snapshots). A snapshot is taken after each complete left-to-right pass, including a final no-swap checking pass if one is needed; reduce the active upper boundary each pass and stop on no swaps. Empty/singleton input has no passes. Do not mutate the argument. Assume comparable values; avoid builtin sort in the implementation (sorted is fine as a test oracle).

1. On [7,2,5,1], predict search for5 and8 and each sort pass.
2. Implement the search and explain why an absent target needs an explicit result.
3. Implement adjacent comparisons and a temporary-value swap. Reset the swapped flag each pass.
4. Compare reference trace: [2,5,1,7], [2,1,5,7], [1,2,5,7]. Test duplicates, already sorted, reverse, empty and singleton lists.
5. Write both algorithms in pseudocode with declarations and explicit inclusive bounds. Keep array access out of an unsafe combined bounds/access expression. A target position computed before sorting need not still locate that target afterwards.

**Expected evidence:** first 5 is at3; missing8 gives0; input stays unchanged; final copy=[1,2,5,7]. **Challenge:** enumerate all length0..4 lists over {0,1,2} and compare output with sorted; explain why finite testing is not a general proof. State the invariant that each pass fixes a largest remaining item at the upper end.

## Lab 4 — Persistent text, safely (10.3)
Implement write_lines(path,lines,append=False) and read_lines(path). Use UTF-8. Each supplied string is one logical line; empty strings and spaces are valid. Reject non-strings or embedded CR/LF with ValueError **before** opening/truncating a file. Writer adds a newline after every supplied string. READ returns a list with line terminators removed but other whitespace preserved. Missing files propagate FileNotFoundError; an empty existing file returns []. A with block ensures closure.

Always contain experiments like this:

~~~python
from pathlib import Path
from tempfile import TemporaryDirectory
from starter import write_lines, read_lines
with TemporaryDirectory() as directory:
    path = Path(directory) / 'notes.txt'
    write_lines(path, ['kit', '', '  return  '])
    print(read_lines(path))
    write_lines(path, ['checked'], append=True)
    print(read_lines(path))
~~~

1. Predict all lines, including the blank, before running.
2. Test APPEND preserving earlier lines, then WRITE replacing them. Use invented strings only.
3. Test an empty write and a missing read. Explain why these outcomes differ.
4. Try an invalid embedded-newline write after storing ['keep']; verify the error happens without destroying 'keep'.
5. Write complete pseudocode to open an existing text file for READ, loop until EOF, read/output/count each line and close. Give a separate WRITE then APPEND example.

**Expected evidence:** blank/spaces preserved, append adds, write replaces, safe closure and pre-validation. The round-trip contract assumes files made by this writer, which terminates its last line. Appending to unrelated files without a final newline may join text and is outside this lab. **Challenge:** propose and privately test a copy-to-new-file routine, including empty input. Never use an original file as both source and destination.

## Lab 5 — Trace ADTs, then inspect array implementations (10.4)
**Core evidence is a diagram/trace, not memorised Python.** Arrays are fixed in capacity by our contract even though Python lists can grow. Stack/queue store arbitrary sample values; do not use None as an empty/full test because it could itself be a value. Positive int capacity required; otherwise ValueError. Overflow raises OverflowError before changing state; empty removal/edit raises IndexError.

A. ArrayStack: count occupied cells; push at count, then increment; pop decrements then returns the old top. edit_top changes only the most recent value. With capacity2, push A,B; edit top to C; pop twice gives C,A. Show top=count-1. Trace rejected third push and empty pop. Editing a buried item is not a native stack operation.

B. ArrayQueue: front points to next removal, rear to next insertion, count distinguishes empty/full. Both pointers wrap modulo capacity. With capacity3 enqueue A,B,C; dequeue returns A; enqueue D; edit_front to E; removals give E,C,D. Show physical data [D,E,C] and logical order separately. A general middle deletion is not basic FIFO dequeue.

C. ArrayLinkedList: data/links arrays; -1=null; head points to first active node; free points to unused-node chain. Start by labelling every slot in capacity3. add_front A,B,C gives C,B,A. edit logical position2 to D, delete position2, then delete head and last; show links and free-chain changes each time. Add a new value to demonstrate freed-node reuse. Positions are one-based in logical traversal, not physical slot numbers. Invalid positions raise IndexError; no free node raises OverflowError.

**Expected evidence:** LIFO/FIFO ordering, unmodified state on rejected operations, linked traversal follows links, active/free chains disjoint and ending at -1. **Challenge:** check after each operation that no chain cycles and every physical slot belongs to exactly one of the two chains. Explain traversal cost before a middle edit; relinking alone does not remove the need to locate a node. The provided reference code is optional implementation enrichment for AS 10.4, not an extra pseudocode examination demand.

## Reflection and exit evidence
For each structure justify one suitable use and one unsuitable use. Translate one Python example back to examination pseudocode where required (records/arrays/files), and annotate pointer diagrams for the ADTs. Use [post-class](post-class.md) to transfer to unseen values rather than memorising this pack's outputs.
