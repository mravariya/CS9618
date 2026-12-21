# Topic 20 — 20 formative checks

Original low-stakes questions, not past-paper extracts. Try one per hinge/exit task. Unless stated otherwise use the pack's toy word-addressed model with next-instruction PC. One diagnostic point per item; “why” is part of a correct answer. The 20 points guide reteaching, not grade predictions.

## Questions
1. M[5]=17. Compare immediate #5 with direct @5.
2. M[5]=8 and M[8]=29. Give effective address and value for @@5.
3. Base 30 and IX=4: give the indexed EA, and state the units used here.
4. Next PC=50 and displacement -7: give relative EA. What if code relocates by +100?
5. Write toy instructions to add literal 6 to M[9] and store at 10. Declare notation.
6. Explain a paradigm versus a language; can a program combine paradigms?
7. Why are a sum function's parameter and local accumulator different? Give its loop invariant.
8. Two calls create Item("A",2) and Item("B",5). Does changing A's days change B's days?
9. What should happen to the state after set_days(0) fails, and why?
10. Does _days provide enforced access control in Python?
11. Item.fee is days*2; Kit.fee adds 3 through super(). What do calls on Item("A",2) and Kit("B",2) return? Name the polymorphic use.
12. A Basket retains existing Item references. Explain aggregation versus inheritance and the effect of mutating one referenced Item.
13. Given member(uma,art) and stock(art,brush), write can_borrow(P,O) with a correctly shared variable.
14. Add stock(art,easel). What answers satisfy can_borrow(uma,X)? Does a failing drum goal prove a real-world universal negative?
15. Compare r/w/a for an existing text file; which risks erasing data on opening?
16. Why can serial keys 7,2,5 not use the same early-stop rule as sequential keys 2,5,7?
17. Explain how to insert key 3 into ordered keys 2,5,7 without destroying key order; is sequential append accepted by the reference helper?
18. For 16-byte fixed slots and keys starting at 1, calculate key 4's byte offset and choose the correct existing-file binary update mode.
19. Classify missing colon, invalid int conversion and wrong-but-legal offset arithmetic. Does except cure all three?
20. Compare except, else, finally and with, and distinguish safe_load's failed load from a valid empty file.

## Feedback and teaching response
1. Values 5 and 17. Immediate uses its literal, direct dereferences memory. Reteach address/content cards if equal values were assumed.
2. EA 8, value 29. The first lookup yields an address; the second yields data. Draw both arrows.
3. EA 34 words. A real byte-addressed wider-element machine may need scaling; don't silently change units.
4. 43; relocated EA 143 with PC 150 and unchanged -7. Specify the reference PC rather than assuming one universally.
5. Our notation: LD #6 / ADD @9 / ST @10. LD loads accumulator, ADD dereferences direct memory, ST stores. Other declared equivalent toy notations are valid.
6. A paradigm is an organising approach; a language is a notation/system that may support several. Combining procedural control and objects is normal.
7. Parameter supplies caller data; accumulator is local state of this call. Before each step it equals the sum of the accepted prefix.
8. No, distinct instances have distinct state. But an alias to A still refers to A. Use separate object boxes.
9. Retain the previous valid days value; validate before assignment. Rejected input should not destroy the invariant.
10. No. It communicates a non-public convention, not enforcement or secrecy.
11. 4 and 7. A loop x.fee() uses the same interface with subtype-appropriate behaviour; Kit overrides the method, not the caller.
12. Basket has Items, not is-an Item. The Item exists independently; a later mutation is visible through the retained reference. A shallow list copy does not clone Items.
13. can_borrow(P,O) :- member(P,C), stock(C,O). The same C must connect both goals. Use uppercase variables and a full stop.
14. brush and easel. A drum failure means no proof from the given knowledge base, not a statement about everything in reality. Python's set model collapses duplicates.
15. r reads; w truncates then writes; a writes at end. w can destroy prior contents immediately; use only scratch paths.
16. In serial order a smaller key may occur later. Ordered sequential scan can stop when current key exceeds target; worst-case scan is still O(n).
17. Merge/rewrite into 2,3,5,7 using separate output and a duplicate policy. The helper rejects append=True with sequential=True; it does not implement merge insertion for the learner.
18. (4-1)*16=48 bytes; r+b with seek and a fixed-size write. Append would write at the end; wb would truncate.
19. Syntax, runtime exception, logic error. A handler does not make syntax parse or prove arithmetic correct. Use syntax repair, specific handling and reasoning/tests respectively.
20. except handles matched failures; else runs after normal try completion; finally runs on leaving either route; with manages resource cleanup. safe_load returns ([],error_name) on failure, ([],None) for valid empty input. Cleanup is not transactional rollback.

After each answer: request a new example or counterexample. A one-word label without the requested explanation is not yet secure understanding. Use [post-class transfer](post-class.md) for delayed retrieval.
