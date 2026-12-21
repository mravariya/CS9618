# Topic13 — 20 formative checks

Attempt without feedback; show workings for numerical questions. These original checks diagnose understanding, not predicted grades. Default floating format is5-bit two's-complement fractional mantissa (point after sign) and4-bit two's-complement integer exponent. No subnormals. Paper3 Advanced Theory.

## Questions
1. Give one benefit of a user-defined type beyond shortening a variable declaration.
2. Contrast a ToolState enum variable and a set of ToolState values.
3. A pointer variable is copied. Explain why its target has not necessarily been duplicated.
4. Give one situation for each: record, class/object, set. Explain which cannot preserve repeated event order.
5. Design field types for a repair job with one priority, several distinct faults and a link to a tool. State one invariant.
6. Distinguish file organisation from file access. Can ordered data be read directly?
7. For arrivals18,4,25, how many sequential inspections locate4 in a serial file? Why is stopping at18 wrong?
8. Why can inserting12 into key-ordered4,18,25 affect a key→slot directory?
9. A sequential file has a16-byte header and32-byte fixed records, slots starting0. What is the offset of slot3? Is key25 necessarily slot25?
10. Compare remainder and two-digit folding for key345,N7. Specify the grouping convention.
11. In7 slots with linear probing, write18,25,32,39. Give the placement and read route for32.
12. Why must a missing-key search be bounded when the store is full? Why can clearing a collided slot break later reads?
13. Decode01101 0011 and10011 0011. Identify each field before multiplying.
14. Decode01100 1110. Explain why the negative exponent does not make the result negative.
15. Encode0.1875 in the default format. Include binary conversion and exponent.
16. Normalise00110 0100 and11000 0000. Check values before/after.
17. Explain the reason for normalisation and why zero needs its own rule.
18. With a12-bit budget, compare8+4 and6+6. Calculate mantissa spacing at E3 for m5 and m6.
19. Give maximum positive, most negative and smallest positive normalised values for5+4. Classify positive121 and1/1024 as range failures.
20. Why is1/10 not exact in finite binary? With nearest/ties-even, state its5-bit stored value/error; does one more mantissa bit necessarily change it?

---
## Feedback — public teacher answers
1. Makes domain choices/invariants/interfaces explicit; supports reuse and change. A type name alone may not validate every semantic condition.
2. One alternative versus distinct membership of multiple alternatives. Enum definition lists choices; a variable does not hold the whole list.
3. Both pointer values may refer to one target; changes to that mutable target can be seen through either. Copy semantics depend on language and operation.
4. Tool data fields→record; controlled issue/return behaviour→class, each tool/account→object; distinct fault tags→set. A set loses repetitions and order.
5. Integer JobID, enum Priority, set-of-FaultCode Faults, pointer-to-Tool ToolRef in a record. Require nonnegative unique ID or valid referenced tool/no-target handling.
6. Stored layout versus retrieval procedure. Yes, suitable addressable storage plus a maintained key→address index can support direct access to sequential data.
7. Two inspections;18 then4. Serial file has no ascending-key invariant, so passing the target's value proves nothing about later arrivals.
8. Later records move:25 changes slot2→3. Update/rebuild the directory; otherwise25→2 returns18 or triggers a stale-index check.
9.16+3×32=112. No; use the directory/defined mapping. Variable lengths need another location scheme.
10.345 MOD7=2; groups from right3 and45, sum48 MOD7=6. Both writer and reader need the same algorithm and N.
11.18→4,25→5,32→6,39→0. Read32 compares full keys at4,5,6. A matching home slot alone does not establish the key.
12. No empty sentinel exists in a full store, so stop after N probes. Clearing an intermediate slot can look like never-used space and terminate a later collided-key search; deletion needs extra policy.
13.13/16×8=6.5;−13/16×8=−6.5. Signed fraction, signed exponent, product.
14.3/4×2^(−2)=3/16. Mantissa sign controls number sign; exponent controls scale.
15.0.0011₂=0.1100₂×2^(−2), hence01100 1110.
16.01100 0011, value6 both ways.10000 1111, value−1/2 both ways. Decrement exponent when doubling mantissa.
17. Removes redundant sign bits to use significant positions effectively and gives a consistent nonzero form. It does not repair already lost digits. Zero never develops a differing leading pair.
18.8+4 finer precision;6+6 wider scale range. At E3: spacing1/2 for m5,1/4 for m6. Fixed total bits create a trade-off.
19.120,−128,1/512.121 exceeds positive maximum (overflow);1/1024 is below smallest positive normalised value (underflow). No subnormals in this model.
20. Reduced denominator10 contains factor5.5-bit stored13/128, signed error1/640.6-bit result can remain13/128;7 bits gives51/512. A capability improvement need not change every value.

Feedback action: for each missed check, name the assumption that failed, correct it with a worked counterexample, then answer a changed case. Suggested hinge sequence: Q2 before type design, Q6 before file choices, Q14 before negative exponents, Q16 before range/rounding.
