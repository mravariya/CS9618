# Topic 11 — Original marking guidance (teacher only)
40 marks. This is locally authored guidance, not a Cambridge mark scheme. Accept equivalent correct algorithms and explanations. Award each stated criterion once; do not penalise the same notation slip repeatedly where intent is unambiguous. Where an algorithm changes the specified domain or termination, do not award the affected correctness point merely because a normal example works. Assess Python laboratories separately from this Paper2-style paper.

## Q1 [8]
a. invalid for-2 [1];12 for3 [1].
b. Named constant4 [1]; Units and Charge declared INTEGER [1]; INPUT Units before decision [1]; IF Units<0 outputs invalid with ELSE (or equivalent exclusive branch) [1]; valid branch computes Charge←Units*rate then outputs it and closes the structure [1]. Full exemplar:
~~~text
CONSTANT Rate = 4
DECLARE Units, Charge : INTEGER
INPUT Units
IF Units < 0 THEN
    OUTPUT "invalid"
ELSE
    Charge ← Units * Rate
    OUTPUT Charge
ENDIF
~~~
c. ← replaces stored value while = compares values/produces a Boolean [1]. Both roles needed.

## Q2 [5]
a. quotient4 [1]; remainder3 [1]. b."t6" [1]. c.18 [1]; Clamp returns upper endpoint9 because14 exceeds9, then the caller multiplies by2 [1]. Do not award the explanation for saying14 is returned.

## Q3 [7]
a. First comparison Weight<=2 [1]; first branch Base←5 [1]; otherwise nested comparison Weight<=5 assigning9 [1]; final ELSE assigns14 with proper exclusive closure [1]. Equivalent reversed threshold order earns full credit if equality cases remain correct.
b. CASE OF Choice and corresponding 'A' action [1]; correct 'V' and 'Q' alternatives [1]; OTHERWISE invalid with ENDCASE [1]. A missing OTHERWISE loses its criterion, not every other action point. Q3 explicitly asks CASE; separate IFs alone cannot earn the CASE-structure criterion.

## Q4 [8]
a.Total10 [1]; four executions [1]. b. declarations and Total←0 [1]; priming INPUT Value and WHILE Value<>-1 [1]; Total←Total+Value plus advancing INPUT inside body [1]; ENDWHILE then OUTPUT Total, not including sentinel [1]. Equivalent algorithms that meet the requested pre-condition/priming-read structure are accepted. c.REPEAT INPUT Choice UNTIL (Choice>=2) AND (Choice<=6) [1]; explains mandatory first attempt precedes condition check [1]. Validity is termination condition, not continuation condition.

## Q5 [8]
a.Wallet14 [1]; Bonus4 [1]; BYREF Balance accesses/changes Wallet's storage [1]; BYVAL Extra is a separate value so Extra←0 leaves Bonus unchanged [1]. b. Any one of Balance/Extra as formal parameter [1]; Wallet/Bonus as actual argument [1]; identifies the PROCEDURE RaiseCredit(...) line as header [1]. If learner uses the word Extra for the caller's Bonus, ask for a labelled trace in feedback rather than obscuring the two namespaces. c.Function returns a value replacing its call in an expression; a procedure does not supply that function result [1].

## Q6 [4]
a.Correct FUNCTION UnitCharge(Count:INTEGER) RETURNS INTEGER with RETURN Count*6 and ENDFUNCTION [1]; assignment such as Cost←UnitCharge(3), assuming Cost declared, or includes its declaration [1]. OUTPUT inside a function without RETURN does not satisfy the first point. b.Compute sum and count in one pass over accepted values [1]; only divide for positive count, otherwise report no readings/undefined mean [1]. Merely using a shorter variable name is not an efficiency improvement.

## Moderation and follow-up
Suggested local targets, not grade boundaries: below20, re-model state/termination;20–29, targeted boundary/interface work;30+, transfer to an unseen design with explicit justification. Keep raw marks and misconception notes. Sample both a sentinel-first script and a reversed-threshold solution during moderation. A valid alternative should be rewarded by its behaviour, not rejected for differing from the exemplar's identifier names. End of teacher guidance.
