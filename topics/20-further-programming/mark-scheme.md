# Topic 20 — Original marking guidance (40 marks)

Teacher reference, publicly visible; not Cambridge marking material. Award whole marks for the listed distinct ideas; accept equivalent correct code, names and clearly declared notation. Do not double-credit repeated points or penalise the same carried-forward arithmetic error repeatedly when a later method is correct. A code syntax slip may lose only the affected code point if the intended algorithm is unambiguous, but runnable practical evidence must actually run. No official grade boundaries or predicted grades. Total checked: 8+4+10+6+8+4=40.

## Q1 [8]
(a) #6 -> 6; @6 ->14; @@6 ->25: one each, max3.
(b) EA=14+2=16 [1]; value M[16]=31 [1].
(c) next PC20-4=16 [1]. Do not accept a different unstated PC convention.
(d) LD #9 then ADD @14 in correct order (or an equivalent declared accumulator sequence) [1]; ST @18 stores the computed result [1]. Expected stored value34 is useful checking evidence but not a third mark. Address and contents must not be conflated.

## Q2 [4]
Initialise local total=0 and return the final total (empty input zero) [1]; iterate across quantities and add accepted values [1]; reject negative before adding, with ValueError [1]; state prefix-sum invariant correctly [1]. Inputs other than ordinary integers were excluded in the question, so do not require the reference's extra bool/type checks here.

Example structure, not mandatory spelling:

    def total(values):
        answer = 0
        for value in values:
            if value < 0:
                raise ValueError("negative")
            answer += value
        return answer

Invariant: before an iteration, answer is the sum of the quantities already processed. An unconditional formula or hard-coded fixture result does not demonstrate iteration.

## Q3 [10]
(a) Item with code/days and Kit is-a Item [1]; Basket has/aggregates Items, with independent object lifetimes, not inheritance from Item [1].
(b) Constructor stores per-instance code and establishes days via validation [1]; getter and setter enforce positive integer days and validate before assignment [1]; fee returns days*2 [1]. Accept type(days) is int or equivalent bool-excluding validation; if bool is not discussed, use ordinary integer intent rather than turning the item into a Python trick question. Do not demand code validation excluded by the question.
(c) Kit inherits Item and overrides fee to use parent fee +3 [1]; Basket iterates retained items and calls their shared fee interface without type-name branching [1]; correctly accumulates/returns sum, including empty case0 [1].
(d) totals9 then11 [1 for both]; retained reference points to a whose days changed, so later polymorphic calls see updated state [1]. A copied outer list still refers to a. Do not credit “Basket inherits all new values” as an explanation.

The reference solutions.py supplies one full runnable implementation. Equivalent explicit loops are valid instead of sum/comprehensions. Underscore privacy is a convention, not an enforced access boundary.

## Q4 [6]
(a) member(ren,science) and member(tia,art), correct fact syntax [1]; stock(science,lens), stock(science,stand), stock(art,brush), correct [1]. Full stops expected in Prolog-style source; allow equivalent explicitly declared declarative notation.
(b) Head can_borrow(P,O) supported by member(P,C) and stock(C,O) [1]; same shared C plus correct variable usage/body conjunction [1]. An unlinked C1/C2 rule cannot receive the join point.
(c) Goal can_borrow(ren,X), with X=lens and X=stand [1]; brush goal fails because no matching art membership for Ren is supplied [1]. No mark for inventing extra facts. Answer order is immaterial. Failure means unprovable in this knowledge base, not a universal real-world negative. Python eligible() is not an acceptable substitute for writing the requested declarative rule.

## Q5 [8]
(a) Serial later records may be smaller, including2 [1]; sequential order implies after5 no4 can follow [1].
(b) a for appending text [1]; merge/rewrite into new ordered output2,3,5,8 (with an explicit duplicate/replacement policy when relevant), not simple append [1].
(c) (5-1)*16=64 bytes [1]; r+b (or equivalent non-truncating binary update mode) [1]. Do not credit wb/a for an in-place update.
(d) seek((key-1)*SLOT.size) to correct slot [1]; pack/write exactly one fixed-size record within with open(path,'r+b') as f (or guaranteed finally-close equivalent) [1]. The question supplies validation, so do not require repeating all bounds/format checks for these two points.

Example core:

    with open(path, "r+b") as f:
        f.seek((key - 1) * SLOT.size)
        f.write(SLOT.pack(key, quantity, label_bytes))

Variable-length text offsets or append writes do not implement this fixed-slot update. Record quantity0 is valid; key0 is the empty-slot sentinel only in the specified binary format.

## Q6 [4]
(a) try around load/parse, specific FileNotFoundError handler with explicit missing-file response [1]; ValueError handler with explicit invalid-record response [1]. Accept propagating an explicitly contextualised error to a designated UI boundary, not silent pass or empty-success output.
(b) Guaranteed closure via with or finally, AND an explanation that logic errors can return wrong results without raising, so tests/invariants are needed [1 for both].
(c) One normal and one invalid test with explicit expected outcomes [1 for both], for example valid empty file -> success empty collection, malformed integer -> explicit ValueError/error status. If runnable evidence is requested, actual observations must be recorded honestly; do not turn an expected output into a claimed execution. A missing-file case is also a valid invalid/environmental case if its expected response is specific.

## Feedback use

Map lost marks to the instructor strand table. Require a corrected trace/design and a new independent test, not a copied mark-scheme sentence. Distinguish wrong assumptions about the model from arithmetic slips. All scenarios and schemes are newly written; link official past-paper listings for separate practice rather than reproducing any paper or scheme here.
