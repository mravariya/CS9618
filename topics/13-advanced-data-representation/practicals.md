# Topic13 — Five Python labs and challenges

Standard library only; Python3.10-compatible syntax on a supported installation. The models use synthetic tool records, in-memory lists and exact Fraction arithmetic. They do not implement real pointers, persistent storage, production indexing or IEEE754. Topic13 is Paper3 theory; Paper4 programming is a different assessment. Keep [reading](reading.md) and [contracts below](#contracts-and-running) open.

Predict → implement → test → explain. Hand in a trace/expected-result table BEFORE the run, student code, actual results, one correction and one limitation for each lab. Passing tests alone does not demonstrate written understanding. Reference answers are in solutions.py and are public.

## Lab1 — Make invalid states visible (13.1, 35 minutes)
1. Use the supplied State enumeration. Complete Tool validation: a nonnegative integer key (not bool), nonblank label string and a State member. Frozen record instances model data grouping; do not remove frozen to bypass validation.
2. Implement shared_tags(left,right) as a new intersection set without mutating either iterable.
3. Implement dereference(cells,pointer) as a checked index model: integer0 through len(cells)−1 only. Reject None, bool, negative and out-of-bounds references with ValueError.
4. Predict Tool(7,'Vice'), Tool(True,'Vice'), shared_tags(['cut','cut'],['cut']) and dereference([Tool(1,'A')],−1). Explain why Python's usual negative indexing is NOT this model's rule.
5. Draw a repair-job type using enum, set, record and typed pointer. Contrast a LoanAccount class with two instance objects and describe an Issue method precondition.

Challenge: show aliasing with two variables referring to one ordinary mutable list, then distinguish it from our frozen Tool. No unsafe memory operations. Written evidence: one field/type/invariant table, one pointer diagram and why a set would lose repeated event counts. Tests01–04.

## Lab2 — Organise, search and index (13.2, 40 minutes)
Implement serial_find, sequential_insert, make_index and indexed_find. A serial search preserves arrival order. sequential_insert returns a NEW list, requires unique ascending source keys, rejects a duplicate and does not mutate the input. Build a key→zero-based slot directory; reject duplicate keys. Indexed reads return None for absent keys, but reject an indexed slot that does not hold that key.

Predict before running: arrivals [18,4,25]; ordered [4,18,25]; insert12; read25 using an old directory. Explain the stale-directory failure, rebuild the directory, then read25 again. Use only Tool records. Calculate byte offsets for a16-byte header and32-byte fixed record size: slot0→16, slot2→80. Distinguish a slot index from a key and from a byte offset. A list access is a model of a direct file read, not evidence of real disk timing.

Challenge: propose a hashed address index for key-ordered data and explain why the data file is still sequential-organised. Extension on paper: variable-length records need stored offsets rather than slot×constant. Tests05–10.

## Lab3 — Read what was written (13.2, 45 minutes)
Implement both address functions for strict nonnegative integer keys and positive integer sizes. remainder_address(k,N)=k%N. folded_address groups decimal digits into base100 chunks from the right, sums them and takes%N. Zero maps to0. Reject invalid inputs with ValueError.

Implement RandomStore with fixed slots and linear probing. put inserts or replaces the same key and returns its slot. get returns a matching Tool or None. The address callback is used for BOTH paths; reject an out-of-range/noninteger callback result. Probe at most N times, wrapping with modulo; a new insertion into a full store raises OverflowError. No deletion.

Trace N7, writes18,25,32,39: home4 for all; final4,5,6,0. Read32 and absent46. Update25 with a new label without consuming a slot. Then fill a one-slot store and demonstrate both missing lookup termination and failed new insertion. Compare folding and remainder on345; do not infer that equal outputs for123456 make the functions identical.

Challenge: explain why deleting a slot by setting it toNone can lose a later collided record. Propose tombstones or reinsertion on paper, NOT an untested patch. These address rules are not cryptographic algorithms or data protection. Tests11–18.

## Lab4 — Decode and normalise exactly (13.3, 45 minutes)
Complete signed(bits) for strings of at least two binary digits, rejecting malformed input. Decode M as signed integer/2^(m−1), E as signed integer, and return an exact Fraction for M×2^E. Both fields use two's complement; point is just after the mantissa sign.

normalise(n,e,m=5,b=4) takes the SIGNED mantissa integer n, not the bits or fraction. Validate m3..16, b2..8, strict integer n/e inside their signed widths. For nonzero values, double n and decrement e until the leading two mantissa bits differ. Zero returns(0,0). If normalisation would take e below minimum, raise ArithmeticError; there are no subnormals here. Existing legal pairs do not require rounding.

Predict decode('10011','0011')=−13/2; decode('01100','1110')=3/16; normalise(6,4)=(12,3); normalise(−4,5)=(−16,3); normalise(−8,0)=(−16,−1). Check preservation with pair_value. Investigate normalise(1,−8) and explain why losing a sign bit is safe here but arbitrary left shifts are not generally safe.

Challenge: enumerate all5-bit mantissas and classify positive/negative normalised, non-normalised and zero. Explain the different handling of negative exact powers of two. Tests19–23.

## Lab5 — Measure approximation, do not guess (13.3, 45 minutes)
Implement encode_positive(x,m=5,b=4) for nonnegative int or exact Fraction only, not float/bool. Return(n,e) in the above normalised model, zero(0,0). Reject exact nonzero inputs below the smallest positive normalised value with ArithmeticError, or above maximum positive with OverflowError BEFORE rounding. This out-of-range policy is an explicit teaching choice. Inside the range use nearest/ties-to-even, and renormalise when rounding produces1. The encoder is deliberately positive-only; manual conversion and decoder cover negative numbers.

Derive E so1/2≤x/2^E<1, scale the mantissa by2^(m−1), round the resulting Fraction, and check exponent range. Expected anchors:6.5→(13,3),1/512→(8,−8),120→(15,7),1/10→(13,−3). For25/32 choose(12,0),27/32→(14,0),31/32→(8,1). Do not use a host float as the independent oracle.

Measure exact signed error pair_value(n,e,m)−x and absolute error for1/10 with m5,6,7 at fixed b4. Expected stored values13/128,13/128,51/512: extra precision capability does not strictly improve every individual result. Predict what changing only b does. Test1/1024 and121 as out-of-range cases, not ordinary rounding cases.

Challenge: quantise the exact sum1+1/32 in the5-bit model; explain why it rounds to1. Compare round-after-each-add versus exact-sum-then-round for a short repeated sequence and report the policy. Avoid claiming all evaluation orders are numerically identical. Tests24–28.

## Contracts and running
- Use a separate student working folder. Copy starter.py as solutions.py beside a copy of test_solutions.py, then replace TODOs. Never overwrite the repository's teacher reference.
- From this topic directory run: python -m unittest -v test_solutions.py. From repository root use: python -m unittest discover -s topics/13-advanced-data-representation -p 'test_*.py' -v.
- The reference contains28 test METHODS, some with multiple subcases. Starter TODO failures are intentional. Tests are not a secure exam, a performance benchmark, a proof of all values or a grade for diagrams/prose.
- Models assume lists of valid Tool values, deterministic address functions and a directory from make_index. Manually corrupting Python objects beyond the demonstrated stale-index check is outside the contract. No deletion, concurrency, persistent files or actual memory addresses.
- Decode accepts nonnormalised bit pairs intentionally; normalise has finite width limits; pair_value is an exact arithmetic oracle, not an input validator. Different systems may support denormals, biased exponents or different rounding: state the format before comparing.
