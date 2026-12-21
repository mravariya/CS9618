# Topic13 — Six-lesson instructor manual

Original independent9618 teaching for2027–2029 version3, sections13.1→13.2→13.3. Official printed pp.32–33 and2027–2029 pseudocode guide section4 checked21 December2026. [Resources](resources.md). Paper3 is Advanced Theory; Paper4 is Practical. The five Python models provide experimental feedback, not a “Paper3 programming paper”. Six60-minute lessons are a local suggestion; the separate40-mark assessment takes another60 minutes.

## Preparation, access and pedagogy
Download/extract the complete repository ZIP; open ../../index.html locally. GitHub previews HTML source, not running slides. The deck has no external assets, packages or server requirement. Use Previous/Next, slide selector, arrows, Home/End, native feedback disclosures, teacher-note toggle and Show all. Answers and notes are in public source; closed handouts must exclude them, along with teacher code/tests and assessment guidance. Provide printed text/bit-weight tables and keyboard alternatives; colour carries no exclusive meaning.

Teach predict→explain→test→revise. Give individual thinking time before paired traces. Use card-sort type diagrams and slot boxes to separate representation from implementation. Keep one fixed small floating format visible until all students distinguish its two fields. Use exact Fraction arithmetic as an oracle, not a Python float. Never let executing a model replace justifying an invariant or showing a conversion. Maintain a vocabulary board: type/variable, class/object, pointer/target, organisation/access, key/slot/byte-offset, mantissa/exponent, range/precision.

Reference Python: standard library only,3.10-compatible syntax on a supported installation. Frozen dataclass is a record-like implementation; actual Python pointers are not exposed. Storage is in-memory; timing, persistence, deletion, concurrent updates and production indexing are not tested. The encoder is positive-only; signed decoder/manual conversion cover both signs. No IEEE754 assumptions, subnormals, infinities or NaNs. m3..16 and b2..8 are lab safety limits, not Cambridge format requirements. Use synthetic tools/tags, no personal data.

## Component evidence map
| Scope strand | Lesson and slides | Required learner evidence | Checks | Summative |
|---|---|---|---|---|
|13.1 rationale and non-composite enum/pointer definition/use|L1,1–4;L2,9|typed declarations, state assignment, pointer diagram, alias explanation;lab1|Q1–3|1(a–b)|
|13.1 set, record, class/object definition/use|L1,5–6;L2,7–9|set operations, record fields/values, class interface and two instance sketches|Q4–5|1(a–c)|
|13.1 select/design types for problem|L2,7–9|repair-job design with invariants and counterexamples|Q5|1|
|13.2 serial, sequential, random organisation and justified choice|L3,10–13;L4,19|layout/access comparison, workload argument|Q6–8|2(a)|
|13.2 sequential access for serial/sequential data|L3,11–14|two traces, ordering-based early-stop explanation;lab2|Q7|2(a)|
|13.2 direct access to sequential/random data|L3,15;L4,17–18|indexed byte-offset calculation, index update;random read route|Q8–9,11|2(b),3(b)|
|13.2 different address algorithms for read/write|L4,16–18|remainder/folding calculations, bounded collision write/read/update;lab3;hashed-index proposal|Q10–12|3|
|13.3 signed format and conversions both ways|L5,20–24|bit weights,positive/negative encode/decode,independent Fraction check;lab4|Q13–15|4(a–b)|
|13.3 normalisation and rationale|L5,25–27|positive/negative shifts,zero exception,value proof,underflow check|Q16–17|4(c)|
|13.3 mantissa/exponent allocation|L6,28–29|fixed-budget argument and spacing calculation|Q18|5(a)|
|13.3 approximation,range errors,rounding|L6,30–34|range derivation,exact error table,tie cases;lab5|Q19–20|5(b–c)|
|Synthesis and limitations|L6,35–36|design-to-evidence explanation,post-class reflection|all|all|

## L1 — Define meaningful values (60 minutes; slides1–6)
0–7 retrieve pre-class predictions individually; collect one wrong-type and one semantically invalid example.7–18 model a Tool record and why a type does not prove key uniqueness.18–28 sort enum/set cases: one current state versus several tags and repeated event counts.28–40 draw pointer/target boxes and two aliasing arrows; physically update a single target card, not both reference cards.40–52 compute union/intersection/difference and define a record with mixed field types.52–60 quiz1–4 and exit: explain one place an array is preferable to a set.

Hinge: if students say an enum variable “contains the whole list”, assign a single State value and contrast a set of states. Misconceptions: a new type name performs all validation; a pointer contains a copied record; a set is an ordered list without duplicates; any integer is a safe pointer. Support: supply field/type headings and bit-free domain examples. Extend: ask who enforces a catalogue-wide invariant. Success: definition/value distinction plus one counterexample per type, not memorised names.

## L2 — Design composite models (60 minutes; slides7–9, revisit4–6)
0–6 retrieve pointer versus target.6–18 contrast a record with a class interface that controls Issue/Return transitions; sketch two independent objects.18–31 pairs design RepairJob and swap designs to find a missing element type, target or no-target policy.31–48 lab1: Tool validation, shared_tags and checked dereference; require predicted invalid inputs before running.48–55 annotate which Python choices are models rather than language-neutral definitions.55–60 quiz5 and exit: explain why ordered repeated readings are not a set.

Misconceptions: class and object are synonyms; two objects share all state automatically; Python annotations validate every value; frozen dataclass proves all languages treat records identically. Ask students to demonstrate one permitted operation and one refused operation in their design. Support: give the five domain needs, not ready-made type labels. Extend: separate immutable record data from a mutable service object and explain reference aliasing. Success: full field/element/target types, one invariant, one instance, one operation. Finish implementation after class if needed.

## L3 — Separate layout from access (60 minutes; slides10–15)
0–7 place arrival cards18,4,25 into serial order and key order.7–20 model sequential searches, requiring a stopping argument rather than just counts.20–33 derive index25→slot2 and byte offset80; insert12 and force students to repair stale entries.33–48 lab2 implementation and traces on new/old directories.48–55 compare arrival log and sorted report with one downside each.55–60 quiz6–9; exit: explain how sequential-organised data can still be accessed directly.

Misconceptions: sequential organisation means only sequential access; “random” is an unpredictable choice; key25 always means record25; sorted insertion has no cost; variable-length records use the same constant offset formula. Support: draw separate key,slot,offset columns. Extend: propose a hashed index to sorted records and distinguish its layout from data-file layout. Success: organisation and access separately named, insertion/index maintenance explained. Direct read is an in-memory model, not measured disk performance.

## L4 — Reproduce the address on reading (60 minutes; slides16–19)
0–6 retrieve key/slot/offset.6–17 calculate remainder and two-digit folding, including345 where outputs differ.17–30 students write18,25,32,39 into seven physical slot cards and explain every collision/wrap.30–44 begin lab3, bound reads/writes, compare full keys and update an existing key.44–53 test missing lookup in a full one-slot store and discuss unsafe deletion.53–60 quiz10–12 and defend an organisation/access choice for a mixed report/lookup workload.

Misconceptions: hash address is unique; matching home means matching record; read can use a different rule; an empty slot after deletion is always safe; “faster” needs no workload. Ask what happens after N changes. Support: give probe trace columns home/step/slot/stored-key/action. Extend: compare chaining from optional MIT listing, clearly distinguishing it from our implementation. Success: both write and read traces, full-store termination and a stated no-deletion limitation. These are file-address functions, not cryptographic work or security claims.

## L5 — Decode, encode, preserve value (60 minutes; slides20–27)
0–8 retrieve signed integer weights; introduce fractional sign weight−1.8–20 decode positive,negative and negative-exponent examples, always separate fields.20–31 convert0.1875 and−6.5 back to bits and check products.31–43 normalise positive and negative pairs with an invariant column M×2^E; handle−0.5 and zero explicitly.43–54 begin lab4 using exact Fraction oracles; explain underflow when normalisation cannot fit.54–60 quiz13–17 and exit: why shifting mantissa alone is wrong.

Misconceptions: mantissa is an integer; negative exponent makes number negative; negative leading11 is normalised; zero eventually becomes01; normalisation repairs lost precision. Support: print separate mantissa and exponent weight rows and allow signed-integer/16 as an equivalent method. Extend: explain why−4 normalises with M−1, not−0.5. Success: both conversion directions/signs and value-preserving shifts, not a lucky bit pattern.

## L6 — Evaluate finite precision (60 minutes; slides28–36)
0–7 retrieve normalisation/zero.7–18 derive range endpoints and adjacent spacing, distinguishing most-negative from closest-to-zero negative.18–29 compare12-bit allocations and identify supported/out-of-range boundary pairs.29–44 lab5 prediction and exact error measurements, including5→6-bit plateau and7-bit improvement for1/10.44–51 round tie/renormalisation cases and discuss disappearing increments.51–57 synthesis: type choice,read/write evidence,numeric compromise.57–60 quiz18–20 and reflection; schedule the40-mark assessment separately.

Misconceptions: more exponent bits cure rounding; every extra mantissa bit halves each individual error; printing0.1 means exact0.1; underflow means any negative exponent; host float matches our toy format. Use counterexamples rather than only definitions. Support: provide exact Fraction targets and one computed range endpoint, ask for the other. Extend: negative near-zero asymmetry and different operation rounding orders. Success: explicit format/rule, exact expected result,error direction and a defensible precision/range recommendation.

## Checking work and feedback
Run reference28 methods using the practicals.md command. Reference suite checks selected contracts and representative bit cases; it does not grade diagrams,justify choices or prove every input/sequence. Student starter intentionally fails until completed. Capture predicted/actual/correction and retest evidence. Do not change an expected value merely to match a faulty implementation. Mark the40-mark paper with separate guidance; record conceptual versus arithmetic errors. Re-teach with changed data, not a repeat of a memorised answer.

No secure assessment content is hidden in this public repository. Primary/video listing availability is not playback/caption verification. Use reading and teacher-drawn traces if an external resource is unavailable. Completion evidence and remaining limitations belong in README.md; do not turn an untested feature into a completion claim.
