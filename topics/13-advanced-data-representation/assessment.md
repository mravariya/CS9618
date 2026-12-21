# Topic13 — Original 40-mark practice assessment

Independent Cambridge-style classroom practice, NOT a past paper or Cambridge publication.9618 2027–2029 version3, sections13.1–13.3; Paper3 Advanced Theory.60 minutes,40 marks; no calculator. Answer all questions and show workings. No Python execution. [Separate original marking guidance](mark-scheme.md) must not accompany a closed handout. Teacher should also remove public feedback, notes, solutions and tests.

For all floating-point questions use a5-bit TWO'S-COMPLEMENT mantissa with the point immediately after the sign bit, and a4-bit TWO'S-COMPLEMENT integer exponent. Value=M×2^E. Normalised nonzero mantissas begin01 or10. No subnormals; zero uses all-zero fields. Where rounding is requested, use nearest/ties-to-even.

## 1 — Type design [8]
A community workshop stores repair jobs. Each job has an integer identifier, one priority from Routine/Urgent, several distinct fault tags and a reference to a tool entry. Different jobs may refer to the same tool.
(a) Propose a record design, naming suitable types for identifier, priority, fault tags and tool reference. Give enough detail to identify element/target types. [4]
(b) Explain why the priority and fault tags need different type constructions. [2]
(c) Explain the difference between a Loan class and a Loan object, and give one reason to use a class with operations rather than only freely assignable data fields. [2]

## 2 — Layout and access [8]
A new arrival log receives keys18,4,25 in that order. A separate catalogue is maintained in ascending key order.
(a) State the order of these three records under serial and sequential organisation. Justify one use for EACH organisation, including a cost or limitation. [4]
(b) The ordered catalogue is on direct-access storage with a key→slot index. Records are fixed32 bytes with a16-byte header; slots start at0. Before insertion it contains keys4,18,25. Explain how25 is found directly, calculate its byte offset, and explain the index change required after inserting12. [4]

## 3 — Address rules and collisions [8]
A random file has seven slots numbered0–6. Rule A is k MOD7. Rule B sums decimal two-digit groups from the right, then takes MOD7. A leading one-digit group is allowed.
(a) Calculate the home slot for key345 under EACH rule, showing the grouping or remainder arithmetic. [4]
(b) Using Rule A and linear probing with wraparound, insert18,25,32,39 into an initially empty file. Give final slots for all four keys and the slot sequence used to find32. Explain why lookup must compare full keys and not simply accept the first occupied home slot. [4]

## 4 — Signed floating-point workings [10]
(a) Decode01100 1110 and10011 0011 into denary. Show mantissa, exponent and multiplication for each. [4]
(b) Convert0.1875 into the specified floating-point format, showing how its binary fraction is scaled. [2]
(c) Normalise00110 0100 and11000 0000. For EACH, give the new fields and demonstrate that the represented value is unchanged. [4]

## 5 — Precision, range and approximation [6]
(a) A format has twelve bits in total. Compare an8-bit mantissa/4-bit exponent with a6-bit mantissa/6-bit exponent. State the trade-off, not just which field has more bits. [2]
(b) Explain why1/10 cannot be exact in a finite binary fraction. It is rounded to13/128 in the5-bit mantissa model. Calculate the signed error (stored minus exact). [2]
(c) Give the maximum positive and smallest positive normalised values in the specified5+4 format. Use them to distinguish positive121 from positive1/1024 as representability failures. [2]

Total:8+8+8+10+6=40. This practice samples the topic; it does not assess every requirement in every question. Use the instructor component map and formative checks for further evidence.
