# Topic 13 — Student reading

Original independent notes for 9618 2027–2029 version 3, sections 13.1–13.3 (official printed pp.32–33). Paper 3 is Advanced Theory; Paper 4 is the Practical. Read in order. [Official sources and further study](resources.md). The Python models are feedback tools, not a substitute for written reasoning or examination notation.

## 13.1 — Types describe the problem

A workshop catalogue should not let an arbitrary string decide whether a tool is available. A user-defined type gives an application concept a name and makes its intended values visible. The benefit is not merely shorter typing: field groups, permitted states and interfaces become easier to discuss, reuse and check. A language may enforce these rules at compile time, at run time, or only by convention. In particular, Python annotations alone do not reject the wrong type. Our reference record performs explicit checks.

### One value or a composite?
An enumerated variable holds one named alternative from a declared list. A pointer holds a reference to a location containing a target of a stated type. These are non-composite in the syllabus classification. A set, record or class/object groups data and is composite. An enumeration's declaration lists alternatives; that does not mean a variable of that type contains all of them at once.

Original pseudocode example (declarations/field use follow the linked guide):

```text
TYPE ToolState = (Available, Loaned, Repair)
TYPE ToolEntry
    DECLARE Key : INTEGER
    DECLARE Label : STRING
    DECLARE State : ToolState
ENDTYPE
TYPE ToolPointer = ^ToolEntry
TYPE TagSet = SET OF STRING
DECLARE BenchTool : ToolEntry
DECLARE LinkToTool : ToolPointer
BenchTool.Key ← 18
BenchTool.Label ← "Clamp"
BenchTool.State ← Available
LinkToTool ← ^BenchTool
// LinkToTool^ denotes the target record; test a no-target condition before use.
```

A record definition is not a record value. BenchTool is one value whose fields can differ from another tool's fields. Using three parallel arrays could represent the same data, but all three must stay aligned after every insertion or deletion. A record makes that relationship structural. Keys must still be checked for uniqueness across the catalogue; the record declaration alone cannot establish it.

### References and aliasing
Draw a box for a target and an arrow for each reference. Two pointers can identify the same mutable target: a write through one is then visible through the other. Copying a pointer is not copying the target. A no-target/null value must be handled before dereferencing; an invalid or outdated reference is not automatically a safe empty record. Lab 1 uses a checked integer index into a list to model this idea without real memory addresses. Negative Python indices are deliberately rejected because they are not our pointer contract.

### Sets, records, classes and objects
A set is about membership: duplicates collapse and order is not part of the mathematical meaning. For A={cut,grip} and B={grip,hold}, intersection is {grip}, union is {cut,grip,hold}, and A−B is {cut}. A list of ordered readings is not interchangeable with a set of distinct tags. Choose an element type, not just the word SET.

A class describes attributes and methods; an object is an instance of that class. A class can expose operations that preserve rules rather than allowing arbitrary field writes. For example, a loan object could expose Issue and Return methods and refuse Issue when already loaned. Conceptual design: attributes ToolRef:pointer-to-ToolEntry and State:ToolState; Issue requires State=Available, then changes it to Loaned; Return requires Loaned, then changes to Available. Two loan objects share the class interface, not automatically the same attribute values. A record is a good data grouping when no such behaviour is needed. Python dataclasses are still classes; we use a frozen one as a record-like implementation, not as proof that all languages equate these concepts.

**Design checkpoint:** a repair job needs an integer identifier, one priority from a fixed vocabulary, distinct fault labels and a reference to a tool. Propose a record using an enum, a set and a typed pointer. State what happens if the tool is missing. Explain why a changing catalogue of tool names is not naturally one giant enumeration.

## 13.2 — Layout and retrieval are separate decisions

Serial organisation keeps arrival order. It suits appending event records and processing them later in order, but searching by an unrelated key can require a full scan. Sequential organisation maintains key order, so a batch report is already in the desired sequence. Maintaining that invariant has a cost: inserting key12 between4 and18 may require moving records, buffering a rewrite or maintaining additional storage structures. Do not claim that key order appears without work.

Random organisation uses a record key to derive a home address. It supports individual record retrieval/update on addressable storage, but needs a collision policy and often spare capacity. Random does not mean unpredictable. Both writing and reading must reproduce the same address calculation.

### Sequential access
Read one record at a time until a match or end. For a key-ordered ascending file it is also safe to stop once the current key exceeds the target; no later key can be smaller. That shortcut is invalid for arbitrary arrival order. With arrivals18,4,25, a search for4 must not stop at18. State the ordering precondition whenever using it in an argument.

### Direct access is possible with ordered data
A sequential file on suitable storage can have an index mapping keys to record addresses. For keys4,18,25, a slot directory is {4:0,18:1,25:2}. A header of16 bytes and fixed record length32 bytes put slot2 at byte offset16+2×32=80. These are zero-based slots. A key is not automatically a record number. For variable-length records, multiplying by a common length is not valid; an offset index or another location scheme is needed.

An insertion that shifts records must also update the index. A stale directory can return the wrong tool. Lab2 checks the full key at the indexed slot before returning the record. A hashed index can map a key to the address of sorted records: this does not make the underlying ordered data into a random file. Keep the index's organisation and the data file's organisation distinct. Direct access also requires an addressable medium/API; a sequential-only medium cannot jump merely because a formula exists.

### Two address rules, explicitly specified
1. Remainder: h(k)=k MOD N, for nonnegative integer key k and N positive slots numbered0..N−1.
2. Folding: split decimal digits from the right into two-digit groups, sum the groups, then take MOD N. Leading short groups are permitted. For123456 and N7, (12+34+56) MOD7=4. For345 the result is(3+45) MOD7=6, whereas345 MOD7=2.

Neither mapping promises a different address for every different key. They are pedagogic file-address functions, not encryption. Changing the key interpretation, group width, N or collision policy without rebuilding stored placement breaks reads. For a key-ordered sequential data file, these algorithms can be used for an address index instead of rearranging the sorted records themselves.

### Collisions: follow the same route twice
Use linear probing in a seven-slot random store. Write keys18,25,32,39 in order. Each has home4. Their final slots are4,5,6,0. To read32: inspect4 (key18),5 (key25),6 (key32). Compare full keys, not only home slots. To read absent46, inspect4,5,6,0 then empty1. A full store requires at most seven probes before reporting absence or rejecting a new insertion; otherwise a loop can run forever. Updating an existing key replaces its record in place, even if the store is full.

Our model has **no deletion**. If slot5 were cleared after a collision, a read for32 might stop there incorrectly. A deletion design needs a tombstone or reinsertion policy. Chaining is an alternative collision strategy illustrated in a linked optional lecture; it is not what the lab's linear-probing code implements.

**Decision checkpoint:** defend a serial arrival log, a sorted batch report and a direct key-lookup service. For each, name organisation, access, advantage and maintenance/storage cost. A random store may require sorting for a report; an ordered file may require an extra index for quick lookups. No one method dominates every workload.

## 13.3 — Floating-point numbers use a stated format

A bit string has no numerical meaning until its convention is stated. In this pack a value is M×2^E. M is an m-bit two's-complement fraction with the binary point after its sign bit; E is a b-bit two's-complement integer. Our default is5+4 bits. This is a small signed model, **not IEEE754**: there is no biased exponent, hidden leading bit, NaN, infinity or subnormal support. Zero has canonical pair(0,0). Other systems can use different conventions.

### Decode independently, then scale
For five mantissa bits, the weights are−1,1/2,1/4,1/8,1/16. Exponent weights for four bits are−8,4,2,1. Mantissa01101 is13/16; exponent0011 is3; hence the value is6.5. Mantissa10011 is−1+1/8+1/16=−13/16, giving−6.5 with the same exponent. A negative exponent changes scale, not the sign of the number:01100 1110 gives(3/4)×2^(−2)=3/16.

A useful equivalent calculation: decode the m-bit mantissa as signed integer n, then divide it by2^(m−1). The complete value is n×2^(E−(m−1)). This is why reading the mantissa as an unscaled integer is wrong by a factor16 in the5-bit case. Decode the two fields separately rather than concatenating them.

### Convert denary to binary floating point
For exact6.5: integer6 is110₂ and fraction0.5 is.1₂, so110.1₂=0.1101₂×2³. Add the mantissa sign bit and encode E as a signed integer:01101 0011. For0.1875:0.0011₂=0.1100₂×2^(−2), giving01100 1110.

For−6.5 with the same exponent, take the fixed-width two's complement of the positive mantissa01101: invert to10010, add1 to10011. Check by weights before accepting the result. Exact powers of two need care on the negative side:−4 is represented normally as10000 0010 (−1×4), not11000 0011 (−0.5×8). Both have the same value, but only the first is normalised.

### Normalisation preserves value
A nonzero normalised mantissa has different first two bits:01 for positive,10 for negative. If the first two match, shift the mantissa left, discarding a redundant sign bit, and decrement the exponent by1. Doubling M and halving2^E preserves their product. Example:00110 0100 →01100 0011; both equal6. Negative example:11100 0101 →11000 0100 →10000 0011; all equal−8. The step starting11000 is still necessary:−0.5 has redundant sign bits under this rule.

Normalisation uses the finite significant positions effectively and gives a consistent nonzero encoding. It does not recover previously discarded information. Zero cannot be made to start01 or10; special-case it. A required exponent below its minimum means the normalised representation cannot be produced in this model. Lab4 raises an error rather than silently manufacturing a subnormal value.

### Bit allocation controls precision and range
At fixed E, adjacent mantissas differ by2^(−(m−1)), so adjacent values differ by2^(E−(m−1)). With E3 and m5, spacing is1/2; with m6 it is1/4. Larger exponent width extends the scale range. If the total bit budget is fixed, giving bits to E takes bits from M. In a12-bit comparison,8+4 gives finer significant precision;6+6 permits much larger and much smaller scales.

For5+4, E ranges−8..7. Maximum positive is(15/16)×2^7=120; most negative is−1×2^7=−128; smallest positive normalised is(1/2)×2^(−8)=1/512. Endpoints are asymmetric. As an extension, the negative normalised mantissa closest to zero is−9/16, not−8/16 (which begins11). Its closest-to-zero negative value at E−8 is−9/4096. Always clarify whether “smallest negative” means most negative or closest to zero.

Overflow occurs when a required result is outside the supported upper magnitude/scale; positive128 would require E8. Underflow occurs when a nonzero result is too close to zero for this normalised format; positive1/1024 needs E−9. Negative exponents by themselves are not underflow. Error handling, rounding, subnormals or saturation are system policies; do not assume them without a stated contract.

### Approximation, rounding and arithmetic
In lowest terms, a rational number has a finite binary fraction only if its denominator is a power of2. Thus1/8 terminates while1/10 repeats. Retaining finite bits cannot make1/10 exact. A display such as0.1 can conceal the stored approximation; output formatting does not change it.

For1/10, the normalised binary form begins0.110011…×2^(−3). With m5 and nearest rounding it becomes0.1101×2^(−3)=13/128. Signed error (stored minus exact) is13/128−1/10=1/640. Truncating instead gives12/128=3/32, a different error. Our lab uses nearest/ties-to-even: a halfway case chooses the mantissa integer that is even.25/32 lies between12/16 and13/16, so rounds to12/16;27/32 rounds to14/16.31/32 rounds up to1, requiring renormalisation as0.5×2^1.

More mantissa bits improve available resolution, not necessarily the value of every individual approximation. Six mantissa bits still round1/10 to13/128; seven give51/512 with smaller absolute error. More exponent bits alone do not resolve repeating digits. In our5-bit model,1+1/32 rounds back to1 under ties-to-even, so a small increment disappears. Repeated rounded operations and cancellation can expose numerical error; adding parentheses is not a universal cure. Python float is a different implementation: use Fraction(1,10), not Fraction(0.1), for an independent exact target.

**Final self-check:** give a type choice with an invariant, a collision read trace, an indexed address calculation, signed conversions, a normalisation value proof and a numerical precision/range trade-off. Compare with [quiz feedback](quiz.md) only after attempting each explanation.
