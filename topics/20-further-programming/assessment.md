# Topic 20 — Original 40-mark assessment

Independent Cambridge-style practice written for this pack; not an official paper or past-paper extract. Cambridge 9618 2027–2029 v3, §20.1–20.2. Suggested 75 minutes after the six lessons: about 45 minutes theory/design and 30 minutes implementation/evidence. This mixed local assessment has no official weighting/grade boundaries. Paper 3 is Advanced Theory; low-level and declarative programming below are P3-only preparation, not Paper 4 tasks. OOP, procedural and file/exception code develops P3/P4 competence.

Use invented data and scratch files only. No internet or external packages needed. For code items, write Python 3 or an equivalent clearly declared solution; teacher may require runnable Python for practical evidence. Give expected and actual tests where asked. Do not open public solutions, tests or marking guidance during an assessed attempt. Total: 8+4+10+6+8+4 = 40.

## Q1 — Addressing in a toy machine [8]
The machine uses word addresses and an accumulator. LD loads, ADD adds, ST stores. #k is immediate, @a direct, @@a indirect, @b[IX] indexed. Relative addressing uses the **next-instruction PC** as base. Given M[6]=14, M[14]=25, M[16]=31, IX=2, next PC=20:

(a) Give the loaded value for #6, @6 and @@6. [3]
(b) For @14[IX], give the effective address and loaded value. [2]
(c) Give the effective address for relative displacement -4. [1]
(d) Write a three-instruction sequence to store literal 9 plus M[14] at location 18. [2]

## Q2 — Procedural contract [4]
Write a function that accepts a sequence of quantities, returns the sum of ordinary nonnegative integers, and rejects a negative quantity with ValueError before adding it. Use a local accumulator and a loop. State the expected output for an empty sequence and an invariant for the loop. For this question inputs other than ordinary integers need not be handled. [4]

## Q3 — Design and implement objects [10]
A workshop lends Item objects. Every Item has a code and a positive integer days value. The basic fee is two units per day. A Kit is an Item with an additional three-unit fee. A Basket holds references to independently created Items and totals their fees.

(a) Sketch the classes, state and relationships. Distinguish is-a from has-a. [2]
(b) Write Item's constructor and days getter/setter so a rejected zero-day update leaves valid state unchanged. Include a fee method. For this question code is supplied as a valid string. [3]
(c) Write Kit's fee override and Basket.total_fee using polymorphic calls, not type-name branching. The Basket constructor may be assumed to retain a list of Items. [3]
(d) For a=Item("A",2), b=Kit("B",1), basket=Basket([a,b]), give total_fee before and after a.set_days(3); explain why the latter changes without rebuilding Basket. [2]

## Q4 — Declarative source and goals [6]
A fictitious domain says Ren is a member of science and Tia is a member of art. Science owns a lens and a stand; art owns a brush. A person can borrow an object owned by that person's club.

(a) Write the five facts using predicates member and stock. [2]
(b) Write a can_borrow(Person,Object) rule joining the facts correctly. [2]
(c) Write a goal to find what Ren can borrow and give all bindings. Explain whether can_borrow(ren,brush) succeeds from these facts. [2]

## Q5 — File organisation and records [8]
Use scratch stock records with positive unique keys, quantities and short ASCII labels. The serial version keeps arrival order 8,2,5; the sequential version must keep ascending keys. A random version reserves one 16-byte slot for each key starting at 1.

(a) Explain why a serial search for 2 cannot stop after seeing 8, while an ordered search for 4 can stop at 5. [2]
(b) State a suitable text mode for appending an arrival record and describe how to insert key 3 into sequential keys 2,5,8 without breaking order. [2]
(c) Calculate key 5's random byte offset and name the mode for updating an existing binary file without truncating. [2]
(d) Write the core seek/write code for one random update using a supplied struct object SLOT of size 16 and validated key, quantity and label_bytes. Assume the file already exists and the key is within capacity. Show automatic cleanup. [2]

## Q6 — Exceptions and test evidence [4]
A loader must distinguish missing files, malformed integer fields and successful empty data.

(a) Write or outline a try/except structure with specific failure responses for missing file and invalid integer conversion; no silent success. [2]
(b) State how file closure is guaranteed on either route and why a wrong offset formula still needs testing even if it raises no exception. [1]
(c) Give one normal and one invalid loader test with explicit expected outcomes; run them if the teacher is using practical evidence and record actual observations separately. [1]

Use [post-class](post-class.md) for later corrections, not during this attempt. Marking guidance is separate in mark-scheme.md.
