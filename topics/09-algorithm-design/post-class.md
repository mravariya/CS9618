# Topic9 consolidation and feedback

35–45 minutes after the sequence. Written representations matter as much as executable output. Complete independently before reading feedback. Teacher answers are public and must not accompany a closed summative paper.

## Tasks
1. A new rule adds two credits for fragile boxes. Explain how the abstract pricing model must change; distinguish this from decomposing calculation into modules.
2. Produce structured English, identifier table and pseudocode for the original tariff. Trace0 express boxes and4 express boxes. Do not silently apply the new rule from task1.
3. Translate the original slide24 flowchart back to pseudocode. Then redraw from your pseudocode with terminal/I-O/process/decision shapes and labelled branches. Compare both paths.
4. Use a truth table or complete case reasoning to compare (Age>=12) AND (Member OR GuestPass) with ((Age>=12) AND Member) OR GuestPass. Give a counterexample.
5. Trace4,0,6,-1 and -1 through the sentinel algorithm. Explain why zero is data and why Count>0 is needed. Write a FOR algorithm for exactly three inputs separately.
6. Refine the batch-packing task to implementable steps. Trace15,5 under > and >= conditions. Explain the capacity precondition and how the state changes toward termination.
7. In private tests add a negative-age case and pack_batches(10000,100). Predict before running. Explain what the resulting pass does not establish.
8. Complete an error log: prediction→observation→rule→fresh check. After two days redo one translation and one loop trace without notes; after a week use new invented numbers.

## Teacher feedback / evidence expectations
1. Add a relevant Boolean fragile property and specify exactly when the surcharge applies. Abstraction changes the model; decomposition might add a surcharge module with agreed inputs/output. The old function contract/tests still describe the old rule until deliberately revised.
2. See reading's original sequence. Boxes0,ExpressTRUE gives Fee0; Boxes4,ExpressTRUE gives17. DECLARE required identifiers, INPUT boxes/flag, assign base, conditionally add5 only when boxes>0, OUTPUT fee. Constants use literals; assignment uses ←, equality = in guide notation.
3. Preserve A input→B base→C decision→D conditional addition or direct E output→F end. Both branch routes must reach output. Swapping the visual position of nodes must not change the directed edges. The node/edge table is an accessible reconstruction aid.
4. Age11,MemberFALSE,GuestPassTRUE: intended expression FALSE; wrong expression TRUE. A valid counterexample disproves equivalence. OR allows both inputs true as well as one; AND requires both sides true.
5. Data-cycle states (Total,Count): (4,1),(4,2),(10,3); sentinel unchanged, mean10/3. Immediate -1 leaves(0,0) and prints No data. A zero is a valid count, while -1 is outside the data domain and marks stopping. FOR Position←1 TO3 is inclusive, accumulates three values with Total initialised outside. WHILE can run zero times; REPEAT at least once.
6. Set Full=0,Remaining=Total; while Remaining>=Capacity subtract capacity and increment Full; output. With > at15,5: (0,15),(1,10),(2,5), then premature stop. With >=: also(3,0), correct. Capacity>0 ensures decreasing Remaining; capacity0 would make no subtraction progress. Keep total=Full*Capacity+Remaining and at end0<=Remaining<Capacity.
7. Negative age raises ValueError; (10000,100) gives(100,0). These checks sample behaviours, not all inputs, flowchart equivalence or real-world validity. Tests importing solutions do not test an unimplemented starter: change the import only in a private test copy.
8. A useful correction cites the cause, e.g. 'range endpoint differs from guide FOR' or 'sentinel added too early', then verifies a new boundary case rather than copying the reference.

Use [quiz](quiz.md) for retrieval and [assessment](assessment.md) for a separately timed independent sitting. Detailed testing/software-development and array/search/sort work belong to later topics, not evidence that those skeletons are complete.
