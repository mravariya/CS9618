# Teacher marking guidance — Topic 9 original paper

40 marks, five questions of8. This is original guidance, not a Cambridge mark scheme. Keep outside independent student handouts. Credit equivalent correct reasoning/representations; diagram quality is judged by control meaning, not drawing artistry. Harmless formatting differences should not lose repeated marks, but Python assignment/equality syntax alone does not satisfy a request for current-guide pseudocode. No grade boundaries are provided.

## 1 — Model the task (8)
(a)1: selecting essential detail/omitting irrelevant detail for a specified purpose;1: preserves kits/priority because they determine charge while reducing detail/complexity to reason about. 'Make it shorter' without purpose is insufficient.
(b)1: a genuinely omitted feature, e.g. label colour;1: a changed purpose makes that feature necessary, e.g. printing the coloured label. A mere statement 'it might matter' is not enough.
(c)2: coherent decomposition into at least four responsibilities (e.g. acquire, validate, calculate base/surcharge, display), awarding1 for two useful responsibilities and2 for four;1: a clear hand-off such as checked Kits/Priority into calculation returning integer Charge;1: decomposition splits subproblems/responsibilities, while abstraction selects relevant detail. Accept sensible module boundaries, not one unique hierarchy. Validation may be part of the full system even though question2 assumes valid inputs.

## 2 — Pseudocode (8)
(a)1 each for identifier with correct type and role: Kits INTEGER input0..15; Priority BOOLEAN input; Charge INTEGER calculated output. Meaningful alternative identifiers accepted if used consistently. Do not insist on constant rows not requested.
(b)5 points: input both variables1; base charge Kits*4 assigned1; condition Priority AND Kits>0 inclusive of the zero exception1; add3 only on that condition1; output final Charge1. Declarations/consistent types expected; award semantic points where the design is clear. Example:
~~~text
DECLARE Kits : INTEGER
DECLARE Priority : BOOLEAN
DECLARE Charge : INTEGER
INPUT Kits
INPUT Priority
Charge ← Kits * 4
IF (Kits > 0) AND Priority THEN
    Charge ← Charge + 3
ENDIF
OUTPUT Charge
~~~
A correct ELSE formulation or explicit zero case is accepted. Fixed literals can be meaningful CONSTANT declarations, but constants must not depend on input expressions. Check0/TRUE→0 and3/TRUE→15 as diagnostic examples, not extra requested outputs.

## 3 — Logic (8)
(a)4: one mark per two fully correct rows; all eight distinct combinations required for full credit. In AgeOK,Member,GuestPass order:
~~~text
F F F -> F
F F T -> F
F T F -> F
F T T -> F
T F F -> F
T F T -> T
T T F -> T
T T T -> T
~~~
Do not double-count duplicated input combinations. Accept a different row ordering if complete.
(b)1: AgeOKFALSE,GuestPassTRUE (either Member value), e.g. age11,not member,pass;1: intended result FALSE while proposal TRUE, so the proposal wrongly lets a pass override age. Both a case and differing outcomes are needed.
(c)2: outer age test prevents all younger cases1; inner Member OR GuestPass selection plus correct outputs on all paths1. Example:
~~~text
IF Age >= 12 THEN
    IF Member OR GuestPass THEN
        OUTPUT "Permitted"
    ELSE
        OUTPUT "Not permitted"
    ENDIF
ELSE
    OUTPUT "Not permitted"
ENDIF
~~~
Equivalent nested tests of flags accepted; an un-nested expression alone does not meet the requested nested representation, though relevant correct logic can earn the first point.

## 4 — Translation (8)
(a)4: INPUT Value1; IF Value<0 THEN1; output Negative on TRUE1; ELSE output Nonnegative with correct ENDIF1. Declarations accepted/encouraged; zero must follow FALSE/nonnegative route.
~~~text
DECLARE Value : INTEGER
INPUT Value
IF Value < 0 THEN
    OUTPUT "Negative"
ELSE
    OUTPUT "Nonnegative"
ENDIF
~~~
(b)4: initialisations Total0/Position1 and terminal entry1; diamond Position<=N with labelled true/false exits1; TRUE path performs both increments and returns to decision1; FALSE path outputs Total using I/O then reaches end1. Processes in rectangles; output in parallelogram; start/end terminals. A correct loop that reverses condition/labels consistently is equivalent. A node table may support explanation but the task requests a drawn flowchart. N=0 must output0 without entering body.

## 5 — Trace/refinement (8)
(a)2: successive(Total,Count) states(2,1),(2,2),(6,3). Award1 if at least two accepted-data states correct;2 if all three and sentinel excluded. A separate sentinel row may show unchanged(6,3), not an extra count.
(b)1: no data processed, Total=0,Count=0, output an appropriate No data indication;1: calculate Total/Count only when Count>0 (avoid division by zero). Zero TOTAL alone is not a sufficient test.
(c)2: initialise Full0/RemainingTotal then repeated subtraction/increment while a full batch remains1; use Remaining>=Capacity and output both count/remainder1. Require enough precision to implement; just 'divide into batches' is not the requested refinement. Declarations/input can be stated from supplied assumptions.
(d)1: with >, states(Full,Remaining)=(0,12),(1,8),(2,4), then stops incorrectly with one full batch still present;1: use Remaining>=Capacity, yielding(3,0). Positive Capacity makes progress possible; accept this as helpful explanation but it does not replace the requested correction.

## Feedback and follow-up
Record error category: relevance, interfaces, identifier/type, Boolean grouping, translation, iteration or refinement/progress. Give one fresh case after correction. Mark written representations separately from Python results:28 passing reference methods do not assess every diagram or prove all algorithms correct. Preserve the original attempt and prediction so improvement is visible.
