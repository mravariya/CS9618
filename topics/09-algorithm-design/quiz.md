# Topic 9 — 20 formative checks

Original low-stakes retrieval for 9.1/9.2. Attempt the questions before reading teacher feedback. A public repository cannot hide these answers; issue only the question section for an independent check. No Cambridge questions or grade boundaries are reproduced.

## Questions
1. Define the purpose of abstraction using the fictional delivery-price task.
2. For the original tariff, identify relevant and irrelevant features among boxes, express choice, decorative message and label colour. Explain the consequence of omitting express choice.
3. When does label colour become relevant? What does this reveal about a model?
4. Decompose producing a quote into four or more responsibilities. State one hand-off between modules.
5. Distinguish abstraction from decomposition. Can either guarantee a correct program by itself?
6. Why is 'work out a fair charge' insufficient as an algorithm? Replace it with definite steps for four express boxes.
7. Give suitable identifiers/types for box count, express choice and calculated fee. Explain why a declaration is not the same as input.
8. What belongs in an identifier table besides a name? Distinguish constant UnitCharge=3 from variable Fee.
9. Identify input, process and output in the tariff algorithm. What fails if Fee is increased before initialisation?
10. Write a two-way IF producing Target met for Points>=10 and Keep practising otherwise. Which path does10 take?
11. State the club logic rule in guide notation. Explain AND, OR and NOT; does OR exclude the case when both operands are true?
12. Give a counterexample showing that ((Age>=12) AND Member) OR GuestPass differs from the intended grouping.
13. Name the usual terminal, I/O, process and decision flowchart shapes. What labels should leave a decision?
14. Translate 'read Boxes and Express; set Fee to Boxes*3; if nonempty express add5; output Fee' to pseudocode.
15. In the tariff flowchart a TRUE branch adds5 and FALSE skips addition. Where must the branches rejoin? How can the condition be inverted without changing behaviour?
16. How many iterations does FOR Position←1 TO3 perform? Compare Python range(1,3). Where should an accumulating Total be initialised?
17. Contrast WHILE and REPEAT...UNTIL, including whether zero executions are possible and what TRUE means.
18. Trace4,0,6,-1 through the sentinel algorithm. Why must -1 not be added, why must0 be counted, and when is division safe?
19. Refine 'pack full batches' until another programmer can implement it. State the precondition ensuring subtraction makes progress.
20. Trace Total15,Capacity5 using WHILE Remaining>Capacity. Explain the repair and what passing28 reference tests does NOT prove.

## Teacher feedback — reveal after the independent attempt
1. Choose essential detail for a specified purpose and omit irrelevant detail; price depends on count/express, not the decorative message. This simplifies reasoning, not the required result.
2. Keep boxes/express; omit message/colour for this tariff. Without express the model cannot distinguish standard and express quotes of the same nonzero size.
3. Colour matters to printing a coloured label. Relevance depends on purpose; assumptions must be revisited if requirements change.
4. Acquire request; validate contract; calculate base; calculate surcharge; display result. Example hand-off: checked integer Boxes/Boolean Express go to calculation, which returns integer Fee. Interfaces must agree.
5. Abstraction selects relevant detail; decomposition splits responsibilities/subproblems into possible modules. Wrong rules or incompatible interfaces can remain, so neither guarantees correctness.
6. 'Fair' supplies no precise rule. For valid four express boxes: Fee←4*3, add5 because express/nonempty, output17. An algorithm needs definite steps and stated input assumptions.
7. Boxes INTEGER, Express BOOLEAN, Fee INTEGER for this integer-credit model. DECLARE defines a name/type; INPUT supplies its current value.
8. Type, role/meaning and relevant range/initial value or constant value. UnitCharge is fixed literal3; Fee varies with the request. Do not declare an input-dependent expression as a constant.
9. Input Boxes/Express; process base/conditional surcharge; output Fee. Reading an uninitialised Fee or resetting it after adding loses the intended result.
10. IF Points>=10 THEN OUTPUT "Target met" ELSE OUTPUT "Keep practising" ENDIF, formatted on separate lines/indented.10 takes the first branch: the comparison is inclusive.
11. Eligible←(Age>=12) AND (Member OR GuestPass). AND needs both true, OR at least one true (both allowed), NOT reverses Boolean value. Comparisons produce Booleans.
12. Age11,MemberFALSE,GuestPassTRUE: intended FALSE, wrong grouping TRUE. The pass must not override the age condition.
13. Terminal ellipse/rounded terminal; I/O parallelogram; process rectangle; decision diamond. Label both exits TRUE/FALSE or Yes/No and use directed arrows. A merge is not another decision.
14. DECLARE names/types; INPUT Boxes; INPUT Express; Fee←Boxes*3; IF (Boxes>0) AND Express THEN Fee←Fee+5 ENDIF; OUTPUT Fee. This assumes valid inputs; do not claim it parses/validates raw text.
15. Before OUTPUT Fee, so either path produces the result. If decision becomes NOT((Boxes>0) AND Express), swap which labelled exit adds5 and which skips it.
16. Three values1,2,3; Python range(1,3) gives1,2 only. Initialise Total before the loop, not each time round. Python range(1,4) matches the inclusive count here.
17. WHILE tests first, may execute zero times and continues when TRUE. REPEAT executes once before testing and stops when UNTIL is TRUE. State changes/input refresh must permit termination.
18. After data values: (Total,Count)=(4,1),(4,2),(10,3); -1 leaves state unchanged. Sentinel means stop, while0 is valid data. Divide only if Count>0; immediate sentinel means No data.
19. Set Full=0,Remaining=Total; while Remaining>=Capacity subtract Capacity and increment Full; output Full,Remaining. Require non-negative Total and strictly positive Capacity, so Remaining decreases by a positive amount.
20. (0,15)→(1,10)→(2,5), premature stop. Use>= to include the third full batch, producing(3,0). Tests cover samples, not all inputs, correctness of every representation or real-world suitability. Tests importing solutions do not test an unimplemented starter.

Diagnose by category:1–5 modelling;6–9 precise representation/data;10–12 selection/logic;13–15 translation;16–18 iteration;19–20 refinement/progress. Require a fresh example after correction.
