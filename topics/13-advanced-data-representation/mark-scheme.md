# Topic13 — Separate original marking guidance

40 marks; for assessment.md only. Original independent guidance, not an official Cambridge scheme. Credit equivalent accurate explanations and consistent alternative notation. Do not award the same idea twice. Award indicated method credit when the numerical finish has an arithmetic slip; do not repeatedly penalise one carried-forward error unless it hides the skill being assessed. No marks for unsupported code output. Suggested60 minutes is local planning, not official timing. Feedback should distinguish conceptual errors from arithmetic slips; do not infer a Cambridge grade from this short practice.

## 1 — Type design [8]
(a)1 each: integer JobID; enum Priority=(Routine,Urgent); set with stated tag element type (e.g.STRING or enumerated FaultCode); pointer/reference to a defined ToolEntry record/class. Group the four fields into a record; if not grouped, cap at3. A bare INTEGER reference without target meaning does not earn the pointer mark. [4]
(b) Priority is one from a finite named list [1]; tags can include multiple distinct members, duplicates irrelevant/order not required [1]. Do not credit “set is bigger” without semantics. [2]
(c) Class is definition/interface, object is instance [1]; operations can protect an invariant (e.g.issue only if available) rather than arbitrary assignment [1]. Naming an attribute alone is not an operations rationale. [2]

## 2 — Layout and access [8]
(a) Serial18,4,25 plus a contextual append/log use or trade-off [2:one order,one reason/cost]; sequential4,18,25 plus sorted report or maintenance-cost argument [2]. Across the reasons expect the requested limitation/cost; if both are only benefits and no cost is given, cap part(a) at3. Serial does not automatically mean key-sorted. [4]
(b) Index25→slot2 and direct read at mapped slot [1]; offset16+2×32=80, not25×32 [1]; insertion yields4,12,18,25 [1]; rebuild/update directory,25 now→slot3, so old mapping is stale [1]. A correctly described byte-offset index is equivalent. [4]

## 3 — Address rules and collisions [8]
(a) Rule A:345=49×7+2, so2 [2:method/remainder and result]; B:groups3,45, sum48 then48 MOD7=6 [2:group/sum and result]. [4]
(b)18→4 and25→5 [1];32→6 and39→0 with wrap [1]; read route4,5,6 [1]; different keys share a home slot, so only equality of the full key identifies a match [1]. If placement has one slip, allow route credit for a correctly followed consistent probe chain. [4]

## 4 — Floating point [10]
(a)01100=3/4,1110=−2 [1], product3/16=0.1875 [1].10011=−13/16,0011=3 [1], product−13/2=−6.5 [1]. Unsigned1110 is a conceptual error, not a decimal arithmetic slip. [4]
(b)0.0011₂=0.1100₂×2^(−2) or equivalent exact scaling [1];01100 1110 [1]. The leading mantissa sign bit is required. [2]
(c) First:01100 0011 [1], both evaluate6 by0.375×16=0.75×8 [1]. Second:10000 1111 [1], both evaluate−1/2 by−0.5×1=−1×1/2 [1]. Do not call a negative mantissa starting11 normalised. Correct exponent adjustment is part of the new-fields mark. [4]

## 5 — Precision and range [6]
(a)8+4 finer mantissa resolution/significant precision [1];6+6 wider exponent scale/range with reduced precision [1]. No credit for claiming the total stored bits increased. [2]
(b) Reduced denominator10 includes a factor other than2 / repeating binary expansion with an explanation [1];13/128−1/10=(130−128)/1280=1/640 [1]. If absolute error is given only, it equals the positive signed error here; require the subtraction direction in feedback. [2]
(c) Maximum positive120=(15/16)×2^7 and121 exceeds it (overflow) [1]; minimum positive1/512=(1/2)×2^(−8) and1/1024 is too close to zero (underflow) [1]. No implicit IEEE subnormals in the stated model. [2]

## Diagnosis and follow-up
- Enum versus set: redo quiz2 and4 with a repeated event sequence; test membership versus counts.
- Pointer versus integer/index: draw shared target arrows and state the checked-index model's limits.
- Serial/sequential/access confusion: annotate organisation and lookup procedure separately; use the stale-directory counterexample.
- Collision omission: read an absent key after a wrapped chain and explain the no-deletion assumption.
- Wrong sign/point/exponent: list bit weights first, then product. Re-test a negative mantissa with a negative exponent.
- Normalisation without compensation: calculate both products before accepting a shift.
- Precision versus range: hold one width fixed in an experiment. Extra mantissa bits need not change every stored value; extra exponent bits alone do not solve a repeating fraction.

Scope not fully sampled by this40-mark paper includes a detailed bounded full-store algorithm, most-negative/negative close-to-zero endpoints, rounding ties, zero canonicalisation and explicit student class/set operations. Use labs and quiz, not extra invented marks on this paper, for those requirements. Public solutions/tests/reveals mean these materials are practice, not secure assessment content.
