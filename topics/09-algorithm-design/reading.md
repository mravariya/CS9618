# Topic 9 — Algorithm design and problem-solving

Original student reading for 9618 (2027–2029), sections 9.1 and 9.2. These sections support Paper 2. Paper 3 is Advanced Theory; Paper 4 is the programming Practical. Python lab execution provides feedback, but it is not a replacement for Cambridge pseudocode or flowchart competence. The [official syllabus](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) and [2027–2029 pseudocode guide](https://www.cambridgeinternational.org/Images/721401-2027-2029-pseudocode-guide.pdf) set the reference scope/notation. All scenarios and explanations below are original, not quotations from those documents.

## 9.1 Computational thinking: choose a useful model
A fictional community studio wants a delivery-price model. The classroom rule is three integer credits for each box, plus five credits for express delivery only when at least one box is sent. Boxes is an integer from 0 to 20. Express is Boolean. A real delivery business would have many more rules: this deliberately narrow model must not be used to quote real orders.

### Abstraction is purpose-dependent
A request may include Boxes, Express, label colour and decorative message. For calculating this tariff, retain Boxes and Express; omit colour/message. This is **abstraction**: represent essential features for the task and leave irrelevant detail out. It reduces the amount to reason about, makes the rule clearer and allows different presentation designs to use the same price model. It is not random deletion, making a program shorter at any cost, or merely hiding information on a screen.

The purpose decides what is essential. If the task changes to printing coloured labels, colour is relevant again. If fragile items incur a surcharge, a new property belongs in the price model. A model can be a diagram, set of rules, data specification or algorithm, not just a picture. Record assumptions so users know where the simplification stops being valid. Omitting Express from this tariff would be a faulty abstraction because the same box count can have different charges.

### Decomposition creates manageable responsibilities
Break 'produce a quote' into: acquire the relevant inputs; check the stated contract; calculate the base charge; apply any express charge; present the result. Each subproblem has a clear responsibility and can be examined separately. A hierarchy is useful:

	ProduceQuote
	├── AcquireRequest → Boxes, Express
	├── CheckRequest → accepted/rejected
	├── CalculateCharge → integer Fee
	│   ├── BaseCharge
	│   └── ExpressCharge
	└── DisplayQuote

The output of one stage must match what the next expects. For example, validation returns a usable Boolean, not arbitrary text 'maybe'. Subtasks can become program modules implemented as procedures or functions. A function typically returns a value to its caller; a procedure performs a specified action. Detailed parameter mechanisms belong to later programming work, but the idea of a well-defined interface matters now.

Decomposition is not the same as abstraction. Decomposition splits responsibilities; abstraction chooses what detail matters for a purpose. A group can split work among members and still share a wrong abstract model. Neither guarantees correctness: module contracts and the way modules are combined must agree.

## 9.2 Algorithms: from intention to definite steps
An algorithm specifies ordered, unambiguous steps for solving a defined problem. It needs a clear starting state, input assumptions and an expected result, with a way to finish for the allowed inputs. 'Work out an appropriate price' is a goal, not enough detail to implement. 'Multiply Boxes by 3; add 5 if express and nonempty; output Fee' is a much more definite plan. Algorithms can be expressed in structured English, flowcharts or pseudocode; they are not limited to a specific programming language.

### Identify the data before writing steps
An identifier table records what each name means, its type and role/range. This helps avoid using a count as a Boolean or reusing one variable for unrelated facts.

| Identifier | Type | Role / contract |
|---|---|---|
| Boxes | INTEGER | input count, 0..20 |
| Express | BOOLEAN | input choice |
| UnitCharge | INTEGER constant | literal 3 credits/box |
| ExpressCharge | INTEGER constant | literal 5 credits |
| Fee | INTEGER | calculated result, initially base charge |

Choose meaningful names such as Boxes rather than x when the role is not otherwise obvious. Naming conventions should be consistent; a longer identifier is not automatically clearer. Assignment changes a variable's stored value. A constant names a fixed literal. The formula for a calculated result belongs in an expression/assignment, not a constant declaration pretending that input never changes.

### Input, process and output
Input supplies data, process transforms it according to the rules, and output communicates results. A program that calculates Fee but never displays or returns it has not met a requirement to present a quote. Do not confuse reading an input with declaring the variable that will hold it.

Original structured English for valid inputs:
1. Read the number of boxes and express choice.
2. Set the fee to three times the number of boxes.
3. If the delivery is express and has at least one box, add five to the fee.
4. Display the fee.

Equivalent pseudocode, following the current guide's forms:
~~~text
DECLARE Boxes : INTEGER
DECLARE Express : BOOLEAN
DECLARE Fee : INTEGER
CONSTANT UnitCharge = 3
CONSTANT ExpressCharge = 5
INPUT Boxes
INPUT Express
Fee ← Boxes * UnitCharge
IF (Boxes > 0) AND Express THEN
    Fee ← Fee + ExpressCharge
ENDIF
OUTPUT Fee
~~~
This version assumes inputs already satisfy the contract. Do not claim it validates them. A production implementation would need to turn raw keyboard text into typed values and handle invalid entry; the Python lab functions receive values directly and reject contract violations rather than pretending to be an input interface.

### Sequence and selection
**Sequence** means that the order of steps matters. Fee must be assigned before it is increased. **Selection** uses a Boolean condition to choose which path executes. For this tariff there is one conditional addition; the other path leaves the base fee unchanged. An ELSE branch is not required when no alternative action is needed. A two-way example for an invented reward band is:
~~~text
IF Points >= 10 THEN
    OUTPUT "Target met"
ELSE
    OUTPUT "Keep practising"
ENDIF
~~~
Check the boundary: Points=10 takes the first branch. A nested selection can express multiple decisions, but a long chain is not automatically clearer than a carefully stated logic condition. For any representation, each branch must lead to a well-defined continuation.

### Logic statements state exact rules
For an invented club exercise, eligibility means age at least 12 AND either membership OR a guest pass. Write:
~~~text
Eligible ← (Age >= 12) AND (Member OR GuestPass)
~~~
The parentheses make the intended grouping explicit. If age is 11 and GuestPass is TRUE, the result must still be FALSE. The expression ((Age >= 12) AND Member) OR GuestPass is not equivalent: it would allow the pass alone to override the age rule.

| AgeOK | Member | GuestPass | Intended result |
|---|---|---|---|
| FALSE | FALSE | FALSE | FALSE |
| FALSE | FALSE | TRUE | FALSE |
| FALSE | TRUE | FALSE | FALSE |
| FALSE | TRUE | TRUE | FALSE |
| TRUE | FALSE | FALSE | FALSE |
| TRUE | FALSE | TRUE | TRUE |
| TRUE | TRUE | FALSE | TRUE |
| TRUE | TRUE | TRUE | TRUE |

AND requires both operands true; OR allows either or both; NOT reverses a Boolean. Comparisons such as >= produce Boolean values. In the guide, = is equality and ← is assignment; Python uses == for equality and = for assignment. Do not copy Python syntax into a pseudocode response. A condition like 'Age >= 12 AND <= 18' lacks the left operand of its second comparison; use (Age >= 12) AND (Age <= 18).

### Iteration: repeat the right part
Iteration repeats a set of steps. Select a loop based on what is known and when the continuation decision can be made.

A count-controlled loop is useful for exactly three values:
~~~text
DECLARE Position : INTEGER
DECLARE Value : INTEGER
DECLARE Total : INTEGER
Total ← 0
FOR Position ← 1 TO 3
    INPUT Value
    Total ← Total + Value
NEXT Position
OUTPUT Total
~~~
The upper bound is inclusive in this pseudocode: 1,2,3 are three iterations. Python range(1,4) is one executable counterpart; range(1,3) runs only twice. Resetting Total inside the loop would discard earlier values. Initialise accumulators before entering the repeated section.

A **pre-condition** WHILE tests before each iteration and may execute zero times. A **post-condition** REPEAT tests after the body and executes at least once. In a REPEAT...UNTIL, a TRUE condition means stop; in a WHILE, a TRUE condition means execute/continue. Mixing those meanings causes incorrect termination.
~~~text
REPEAT
    INPUT Boxes
UNTIL (Boxes >= 0) AND (Boxes <= 20)
~~~
This assumes each input is an INTEGER and keeps asking until the range is valid. It is an original range example, not a full raw-text parser. The value must be read again inside the repeated body; otherwise invalid data may never change.

### Sentinel input and a dry run
A sentinel is a special input that means 'stop', not ordinary data. Our counting activity accepts 0..20 and uses -1 to finish. Zero is valid data and must be counted. The algorithm below assumes each input is either a valid count or the sentinel; it does not include range validation.
~~~text
DECLARE Value : INTEGER
DECLARE Total : INTEGER
DECLARE Count : INTEGER
DECLARE Mean : REAL
Total ← 0
Count ← 0
INPUT Value
WHILE Value <> -1
    Total ← Total + Value
    Count ← Count + 1
    INPUT Value
ENDWHILE
IF Count > 0 THEN
    Mean ← Total / Count
    OUTPUT Total, Count, Mean
ELSE
    OUTPUT "No data"
ENDIF
~~~
The first input lets the loop test whether any data exists. The final input inside the loop makes progress toward the next test. The sentinel is never added or counted, and Count>0 prevents division by zero.

Trace input 4,0,6,-1 by recording state after each read/test/body cycle:
| Value read | Process as data? | Total after cycle | Count after cycle |
|---|---|---|---|
| 4 | yes | 4 | 1 |
| 0 | yes | 4 | 2 |
| 6 | yes | 10 | 3 |
| -1 | no: stop | 10 | 3 |
Output is total10, count3, mean10/3. If -1 is the first input, no data is processed and the output is 'No data'. A zero total does not imply no data: input 0,-1 has Count=1 and Mean=0. Python's reference returns None for the no-data mean as an implementation convention; this is not a pseudocode keyword taught by the guide.

### Flowcharts express the same control, not a different algorithm
Use a terminal shape for Start/End, parallelogram for input/output, rectangle for assignment/process and diamond for a decision. Directed arrows show the next step; decision exits are labelled TRUE/FALSE (or Yes/No). A loop includes a return edge and a route to termination. Avoid relying on an unexplained crossing of lines.

The delivery flowchart is drawn in slide 24. Its node/edge specification below is a readable alternative for reconstruction:

| Node | Shape / contents | Next edge(s) |
|---|---|---|
| S | terminal: Start | A |
| A | input: Boxes, Express | B |
| B | process: Fee ← Boxes * 3 | C |
| C | decision: (Boxes > 0) AND Express | TRUE→D; FALSE→E |
| D | process: Fee ← Fee + 5 | E |
| E | output: Fee | F |
| F | terminal: End | none |

Translate **from** a flowchart by preserving edge order and branch conditions, not by reading node positions left-to-right. Translate **to** a flowchart by identifying input/process/output, drawing decisions with both labelled exits, and rejoining before common continuation. A join point is not an extra decision. For the sentinel loop, Start→initialise→input→Value<>-1?; TRUE→accumulate/count→input→back to test, FALSE→Count>0?→appropriate output→End. The condition on a flowchart may be phrased as a stopping test instead; if so the branch directions must change consistently.

### Stepwise refinement makes the design executable
Decomposition identifies subproblems; **stepwise refinement** successively replaces a high-level step with more precise steps while preserving its purpose. For packing equal-sized batches:

Level0: 'Determine full batches and leftovers.'
Level1: 'Read Total and Capacity; repeatedly remove a full batch; output the results.'
Level2, assuming Total is a non-negative integer and Capacity a positive integer:
~~~text
FullBatches ← 0
Remaining ← Total
WHILE Remaining >= Capacity
    Remaining ← Remaining - Capacity
    FullBatches ← FullBatches + 1
ENDWHILE
OUTPUT FullBatches, Remaining
~~~
A complete solution also declares/inputs its identifiers and states or checks those assumptions. For Total17,Capacity5 the states (FullBatches,Remaining) are (0,17),(1,12),(2,7),(3,2), then stop. At all stages original Total = FullBatches*Capacity + Remaining; at termination 0<=Remaining<Capacity. This invariant is a useful reasoning aid, not extra assessed notation. Capacity must be positive so each iteration decreases Remaining and can eventually stop. Replacing >= with > mishandles exact division: Total15,Capacity5 stops with (2,5), not (3,0).

Refinement should remove vague verbs such as 'handle the batches' until another programmer can implement the step without inventing a missing rule. It is not simply translating a finished Python line word-for-word. The repeated-subtraction method is chosen to expose sequence/condition/progress; integer division/remainder would be shorter here, but efficiency comparisons/search/sort belong to later contexts.

### Check a representation before coding
Use a small trace to check sequence, boundaries and termination. Test ordinary, edge and empty-data cases against predicted outcomes, then explain any disagreement. A program may pass examples but still implement the wrong requirement. Testing here supports design/refinement; fuller testing/software-development coverage is reserved for later topics. Arrays, bubble sort and linear search are Topic10, not added requirements of Topic9.

## Retrieval and practice
Explain why a colour can be irrelevant to pricing but relevant to printing. Give a decomposition whose interfaces fit. Translate the tariff between structured English, pseudocode and the flowchart; then trace zero express boxes and four express boxes. Finally use [five practicals](practicals.md), [formative checks](quiz.md) and [post-class work](post-class.md). Keep public reference answers/teacher notes closed until an independent attempt; a public repository cannot hide them.
