# Topic 3 — Five modelling practicals

Original classroom activities, not Paper 4 questions. Topic 3 is Paper 1 theory. Python 3.10+; standard library only; no Internet or physical electronics required. Work on a copy of starter.py. Keep solutions.py and teacher tests separate until predictions are recorded. Submit code, predicted/actual results, explanations and one limitation per model. Do not use Python eval to execute a supplied expression.

## Common workflow
1. Write a hand trace before coding; label units (buffer units, coordinates or degrees Celsius).
2. Implement one function at a time; test normal, boundary and invalid inputs.
3. From this folder run: python3 -m unittest -v. These tests import solutions.py. To test student work, copy the tests to a separate working directory alongside the student's file named solutions.py, or change the import in that copy. Do not overwrite the repository reference answer.
4. Explain what the model leaves out; correct code alone does not establish hardware understanding.

## A — A finite printer buffer (25 minutes, lesson 2)
Implement buffer_trace(arrivals, capacity, service). Each tick receives a non-negative integer arrival count, accepts only what fits, rejects the excess, then consumes up to service units. Start empty. Return one (accepted, rejected, remaining) tuple per tick. Capacity and service may be zero. Reject negative/non-integer values, including Boolean values, with ValueError.

Worked oracle: arrivals [5,0,2], capacity 4, service 1 gives [(4,1,3),(0,0,2),(2,0,3)]. The first burst loses one unit before consumption; reversing the order changes the model. Trace occupancy, accepted, rejected and consumed separately.

Challenge: compare capacities 4 and 8 under ten ticks of 3 incoming units and service 2. Count total rejected units and explain why neither finite buffer fixes overload forever. Teacher result: capacities 4/8 reject 8/4 respectively; final occupancy 2/6. Extension: model a pause/retry sender instead of dropping data; state the new contract before coding.

Limit: real print jobs use bytes, protocols and flow control; this is a queue-size model, not printer electronics.

## B — Touch coordinates and screen buttons (20 minutes, lesson 3)
Implement hit_test(x,y,rectangle). rectangle=(left,top,right,bottom), with left<right and top<bottom. Accept finite int/float coordinates and bounds; reject Boolean/string/non-finite values, malformed bounds and empty/reversed rectangles with ValueError. Bounds are half-open: left/top included, right/bottom excluded. This avoids assigning a shared boundary to both adjacent buttons.

Worked oracle: rectangle (10,20,30,40): (10,20) is inside, (30,20) and (12,40) are outside. Include tests just inside and outside every edge. This model assumes rectangle is an iterable numeric tuple/list; non-iterable objects are outside the input contract.

Challenge: two adjacent buttons (0,0,100,50) and (100,0,200,50). Which receives (100,25)? Teacher: second only. Explain why this software test is not how the screen physically detects capacitance or pressure.

## C — Feedback and hysteresis (25 minutes, lesson 4)
Implement thermostat(readings,low=18,high=22,initial=0). Output heating state after each reading: at/below low -> 1; at/above high -> 0; otherwise retain the preceding state. Require finite numeric readings/thresholds, low<high, and an integer initial bit 0/1. Reject missing, Boolean and non-finite readings with ValueError. Empty readings return [].

Worked oracle: [17,20,23,20] -> [1,1,0,0]. At 20, history matters. Compare a run starting on with one starting off. Test exact low/high and invalid low>=high.

Challenge: readings [17,18,19,22,21,18] -> [1,1,1,0,0,1]. Draw the sensor -> processor -> heater -> environment -> sensor loop. Discuss a stuck sensor and a possible independent safety cut-out. Never use this teaching code to operate real heating equipment.

Limit: no thermal dynamics, sensor noise, response delay, actuator fault recovery or safety certification.

## D — Gates and a circuit interpreter (30 minutes, lesson 5)
Implement gate(name,a,b=None) for uppercase NOT, AND, OR, NAND, NOR, XOR. Only exact integer bits are accepted. NOT has one input; others exactly two. Invalid gate, arity or bit -> ValueError. Create the two-row NOT table and all four rows for each other gate before implementation.

Then implement evaluate(expr,inputs), where expr is a bit constant, a named input string, ('NOT',child), or (binary_gate,left,right). Evaluate recursively and reject missing names, unsupported operations or wrong arity. This is a deliberately restricted tuple tree, not executable Python text.

Worked oracle: ('AND',('OR','A','B'),('NOT','C')) with A=0,B=1,C=1 returns 0; with C=0 returns 1. Draw the actual standard-symbol circuit, label internal P and Q, and compare its paper trace with the interpreter.

Challenge: exhibit a counterexample to OR being interchangeable with XOR. Teacher: inputs (1,1) give 1 and 0. Explain why the output bubble of NAND inverts the whole AND result.

## E — Truth-table synthesis and verification (35 minutes, lesson 6)
Implement truth_table(expr,names), using distinct, non-empty string input names. Enumerate tuples in binary order (000,001,...), append the evaluated output to each row, and reject empty/duplicate names with ValueError.

Implement from_rows(names,ones), constructing a tuple-tree expression from input rows whose desired output is 1. For each row, negate every zero-valued input, combine its literals using cascaded two-input AND gates, then combine terms using two-input OR gates. Empty ones -> constant 0. Reject wrong-width/non-binary rows. Duplicate rows are permitted but redundant. The rows must be sequences under the input contract.

Worked oracle: names ['A','B'], ones [(0,1),(1,0)] gives an expression with output sequence 0,1,1,0: XOR behaviour. A possible tree is ('OR',('AND',('NOT','A'),'B'),('AND','A',('NOT','B'))). All-zero and all-one functions must work too.

Challenge: build the three-input function with a 1 only for 101; verify all eight rows, then draw its standard-symbol circuit. Teacher: (A AND NOT B) AND C. Extension: compare a problem-derived alarm expression with a table-derived expression row by row; report the first mismatch rather than just counting 1s.

## Evidence rubric (formative, 20 points)
For each lab: correct core operation (1), explicit predicted boundary result (1), invalid-input test with reason (1), and hardware/logic explanation plus model limitation (1). Award explanation credit independently of Python fluency. Reference tests support feedback, not a complete proof of physical correctness. [Reading](reading.md) · [Reference implementation](solutions.py) · [Teacher tests](test_solutions.py).
