# Original Topic 9 assessment — student paper

9618 sections9.1–9.2;50 minutes;40 marks. Independent Cambridge-style practice, not a Cambridge paper or grade prediction. All scenarios/questions are original. No calculator required. Use current guide pseudocode, not Python. State assumptions, label diagram arrows and answer on separate paper. Teacher: issue this file only, excluding public answers, teacher notes/tests and marking guidance.

## 1 — Model the task (8 marks)
A fictional studio calculates delivery charges using the number of kits and a priority flag. A request also includes label colour, decorative message and display name. Under the stated rule only kits and priority affect the charge.

(a) Explain abstraction and its purpose for this task. [2]
(b) Identify one omitted feature and explain a changed task that would make it relevant. [2]
(c) Decompose producing a quote into suitable subproblems that could become modules. Give one clear input/output interface between them, and distinguish decomposition from abstraction. [4]

## 2 — From structured English to pseudocode (8 marks)
The studio charges4 integer credits per kit. Priority adds3 credits ONLY when the number of kits is greater than0. Kits is an integer0..15 and Priority is Boolean. For this question inputs are assumed already valid; no raw-text parsing or validation loop is required.

(a) Construct an identifier table for Kits, Priority and Charge, including type and role. [3]
(b) Write pseudocode to read both inputs, calculate Charge according to the rule, and output it. Use meaningful constants if desired. [5]

## 3 — Express a rule exactly (8 marks)
An invented activity permits participation only when Age>=12 AND either Member or GuestPass is true. AgeOK denotes the Boolean Age>=12.

(a) Complete a truth table with all eight combinations of AgeOK, Member, GuestPass and the permitted result. [4]
(b) A proposal instead uses (AgeOK AND Member) OR GuestPass. Give one counterexample and explain why it shows a different rule. [2]
(c) Write nested IF pseudocode that outputs Permitted or Not permitted according to the intended rule, without relying on the wrong expression in(b). [2]

## 4 — Translate representations (8 marks)
(a) The following labelled flowchart uses ( ) for terminal, / / for input/output and < > for a decision. Convert it into pseudocode. [4]
~~~text
              (Start)
                 |
             /INPUT Value/
                 |
             <Value < 0?>
             /         \
         TRUE           FALSE
          |               |
 /OUTPUT "Negative"/  /OUTPUT "Nonnegative"/
          |               |
          +-------+-------+
                  |
                (End)
~~~
(b) Draw a flowchart equivalent to this pseudocode. Show the initialisation, loop decision, body, return edge and output with suitable shapes and labelled decision exits. N is an already supplied non-negative INTEGER. [4]
~~~text
Total ← 0
Position ← 1
WHILE Position <= N
    Total ← Total + 2
    Position ← Position + 1
ENDWHILE
OUTPUT Total
~~~

## 5 — Trace and refine (8 marks)
(a) An algorithm initialises Total and Count to0, reads Value, and while Value<>-1 adds it to Total, increments Count and reads the next Value. Give Total/Count after each accepted data value from2,0,4,-1. [2]
(b) Explain what should happen when -1 is the first input, and how to avoid an invalid average calculation. [2]
(c) Refine 'determine full batches and leftovers' into implementable steps using repeated subtraction. Total is non-negative and Capacity is positive. [2]
(d) A version uses WHILE Remaining>Capacity. Trace Total12,Capacity4 far enough to show the error, and give the corrected condition. [2]

End of student paper. Total8+8+8+8+8=40.
