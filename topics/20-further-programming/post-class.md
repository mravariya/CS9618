# Topic 20 — Retrieval, correction and transfer

Original tasks, §20.1–20.2. First attempt without notes after about 48 hours; retry the weakest strand after a week. Suggested spacing, not fixed deadlines. Spend 30–40 minutes total and use a temporary directory for all file work. Public answers/tests are study aids.

## A — Addressing and procedural transfer (8 minutes)
Given M[3]=8, M[8]=22, M[10]=31, IX=2, next PC=13: find values for #3, @3, @@3, @8[IX], and relative -3. Then write three invented instructions to store 5+M[8] at address 14, declaring your notation. State a loop invariant for a sum of validated quantities.

Feedback: 3,8,22,31,31. With the deck notation LD #5 / ADD @8 / ST @14 stores 27. Before an iteration, total equals the accepted prefix sum. Keep the next-PC convention and word units; an identical target does not make indexed and relative the same operation.

## B — Design and object trace (8 minutes)
Create Camera as a subclass of Item, with fee equal to its inherited fee plus 4. Create a Basket containing Item("P",1) and Camera("Q",2); predict total. Change the Item to three days. Explain inheritance, polymorphic call and aggregation; show a failed zero-day update leaves state unchanged.

Feedback: fees initially 2 and 8, total 10; after Item change total 14. Camera is-a Item; Basket has Items; total_fee sends the same fee message to each. Validate before assignment. A shallow list copy retains shared object references. Explain why making Basket inherit Item would not express this relationship.

## C — Declarative extension (6 minutes)
Add member(ren,art) to the reading's facts. Write goals asking what Ren can borrow and who can borrow drum. Explain the variable bindings and one goal that fails.

Feedback: can_borrow(ren,X) gives brush/easel; can_borrow(P,drum) gives sol; can_borrow(ren,drum) fails from these facts. Club=art joins Ren to art stock. Python eligible returns a set for a fixed join; it is not a general Prolog system and does not preserve proof multiplicity/order.

## D — Files and failure evidence (12 minutes)
In scratch storage, create serial CSV with keys 7,2,5; read it back. Why can search for 2 not stop at key 7? Create a separately ordered version 2,5,7 and show the early-stop reasoning for key 4. Explain why appending key 3 would break that order. For a random 16-byte record layout, compute key 5's offset; explain update mode. Test one missing-file and one bad-record load; compare a valid empty file.

Feedback: serial later keys may be smaller. Sequential scan for 4 stops at 5. Insert/merge key 3 before 5, not at the end. Offset (5-1)*16=64; use r+b for updating an existing binary slot, not a/wb. safe_load returns error names for missing/bad data but None for a valid empty file. with closes resources; it does not make writes atomic.

## E — Error correction card (6 minutes)
Write a card containing: original mistaken claim; a minimal counterexample; corrected rule; one new test with expected/actual result. Choose one: underscore means enforced privacy; append supports random overwrite; exception handlers fix wrong offset formulas; goal failure proves a universal negative.

Feedback examples: _days is a convention; direct assignment remains possible. Append writes at end, so use r+b and seek for a fixed slot. Wrong offset logic needs tests/reasoning even if no exception occurs. A failed goal is only unprovable in the given facts/rules. A useful correction names the mechanism, not just “I was wrong”.

## Self-review
Can the explanation be reproduced with new data? Are addressing units, ordering preconditions and byte widths explicit? Is an exception distinguished from a valid empty result? Is every claimed test accompanied by evidence? Take unresolved questions to the teacher; do not assign a Cambridge grade from this local pack. Use [assessment](assessment.md) only after attempting the retrieval tasks.
