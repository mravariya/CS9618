# Topic 20 — Student reading

Original explanations for Cambridge 9618 (2027–2029 v3), §20.1 then §20.2. Paper 3 is Advanced Theory; Paper 4 is the programming Practical. Low-level and declarative programming are excluded from Paper 4. The official source is [syllabus printed p.38](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf); these notes are independent teaching material, not copied objectives. Complete [pre-class work](pre-class.md), then use [slides](slides.html) and [labs](practicals.md).

## 20.1 — A paradigm is a way to organise a solution

A paradigm emphasises particular ways to express data and computation. A language can support several paradigms. In an equipment-loan system, machine-level code manipulates values and addresses; a procedure describes checkout steps; objects hold loan state behind methods; a declarative rule relates members and available equipment. None of these labels by itself guarantees correctness. Choose representations, contracts and tests that suit the problem.

### Low-level code and operand meaning

The invented notation here has an accumulator, memory M, an index register IX and a program counter PC. LD loads a value, ADD adds a value to the accumulator, and ST stores the accumulator. Symbols are declared for these examples only; do not transfer them to a different instruction set without checking its specification.

| Mode | Our notation | Operand value / effective address (EA) |
|---|---|---|
| Immediate | LD #k | value k; no data-memory EA |
| Direct | LD @a | EA = a; value M[a] |
| Indirect | LD @@a | EA = M[a]; value M[M[a]] |
| Indexed | LD @b[IX] | EA = b + IX; value M[b+IX] |
| Relative | LD rel d | EA = PC + d; value M[PC+d] |

For relative addressing throughout this pack, PC means the address of the **next** instruction and displacement d is in words. Indexed examples are also word-addressed. Real byte-addressed machines may scale an array index according to the element width. Do not mix units.

Worked trace: M[4]=9, M[9]=27, M[12]=41, IX=3 and next PC=10. The five operand forms #4, @4, @@4, @9[IX] and rel +2 produce 4, 9, 27, 41 and 41. For indirect addressing the operand field is 4, the effective address is 9, and the operand value is 27. Those are three distinct things. For relative addressing, relocating the whole code by 100 words shifts both PC and target by 100 while preserving the displacement.

Write a small program in this notation: if M[10]=7, LD #4 / ADD @10 / ST @11 leaves 11 at address 11. A follow-up indexed loop might set IX=0, repeatedly load @20[IX], process it and increment IX until the length is reached. A branch instruction and its comparison/flag behaviour must be defined before pretending that sketch is executable machine code. Our Python operand() only models value resolution; it does not assemble or execute instructions. It rejects addresses outside the memory model instead of accepting Python negative indexing.

### Procedural programming

Procedural source explicitly sequences commands that change state. Structured programming uses sequence, selection and repetition together with decomposition into subprograms. Parameters make dependencies visible. A function can compute a result; a procedure-like Python function may perform an action and return None. Python does not have a separate PROCEDURE keyword.

For total_nonnegative(values), initialise total to zero, visit each input, reject anything that is not a nonnegative integer, add accepted values, and return the total. The invariant before each iteration is: total equals the sum of the accepted prefix. Empty input gives zero. Reject Boolean inputs explicitly: Python bool is a subclass of int, but the teaching contract requires ordinary integers. The function does not alter the caller's list.

Separate validation, fee calculation and file output instead of putting them into one giant loop. A pure calculation function is easier to test without creating files. A save function can then own its I/O contract. A global running total makes calls depend on hidden history, so avoid it when a parameter and return value will do.

### Designing objects, not just writing class syntax

An object has identity, state (attributes/properties) and behaviour (methods). A class describes a family of instances. The calls Item("A", 2) and Item("B", 5) create two objects with independent days values. Assigning a second name to an existing object creates an alias, not a new instance. A class attribute shared by all instances is unsuitable for independent per-loan days state.

Design responsibilities first:

| Class | Responsibility | State and interface |
|---|---|---|
| Item | Maintain a valid loan period and calculate a basic fee | code, days; get_code, get_days, set_days, fee |
| Kit | Behave as an Item with an extra handling fee | inherits construction; overrides fee |
| Basket | Collect existing Items and total their fees | a list of Item references; total_fee |

Encapsulation groups state with the operations responsible for it and exposes a controlled interface. Our setter checks that days is an integer at least one before assigning. If set_days(0) fails, the previous valid state remains. A getter provides read access without requiring callers to know the internal representation. Python _days is a non-public naming convention, not language-enforced privacy or a security boundary. Even name mangling with two underscores is not cryptographic secrecy or access-control enforcement. Do not describe getters/setters as automatically protecting every design: their validation and permitted operations matter.

Inheritance expresses an **is-a** relationship. Kit inherits Item construction and the days invariant. Kit.fee calls super().fee() and adds three. With two days, Item costs four and Kit costs seven. Overriding supplies specialised behaviour through a shared method name. A loop calling x.fee() on an Item and a Kit gets different correct implementations: this is polymorphic use. It is not necessary to inspect type names in an if chain.

Aggregation expresses **has-a**. A Basket holds references to independently constructed Items, which can exist without it. Copying the outer list does not clone those objects. If a=Item("A",2), b=Kit("B",1), and basket=Basket([a,b]), the total is 9. After a.set_days(3), total_fee is 11 because the basket still refers to a. Basket is not an Item. Stronger ownership/lifetime relationships are sometimes called composition, but the required example here is aggregation; do not make every containment arrow inheritance.

Test separate instances, inherited validation, overriding, aggregation aliases, invalid state transitions and an empty basket. A design can use both objects and procedural functions: paradigms are not mutually exclusive teams.

### Declarative facts, rules and goals

In a small Prolog-style knowledge base, lowercase names are atoms and uppercase names are variables. A fact ends in a full stop. A rule's head is supported when its body can be satisfied. The comma below joins conditions; the shared variable Club makes it a relation between the same club in both facts.

    member(uma, art).
    member(sol, music).
    stock(art, brush).
    stock(art, easel).
    stock(music, drum).
    can_borrow(Person, Object) :-
        member(Person, Club),
        stock(Club, Object).

For the goal can_borrow(uma, X), matching member supplies Club=art. Matching stock(art, X) produces brush and, on seeking another solution, easel. The goal can_borrow(uma, drum) cannot be proved from these facts. That is failure within the given knowledge base, not evidence about all real-world borrowing. The goal can_borrow(P, drum) supplies P=sol.

A wrong rule using Club1 in the member goal and Club2 in the stock goal without linking them would let any member borrow any listed stock. Trace variable bindings before claiming a rule is correct. Facts describe the domain supplied in the question; never invent extra relationships to make a goal succeed. Rule/body order can affect search behaviour in actual Prolog even though the intended relationship is declarative.

The supplied Python eligible(members, stock) function returns a set of pairs from a fixed two-relation join. It deliberately collapses duplicate pairs. Actual Prolog may enumerate duplicate proofs; do not promise identical answer multiplicity or ordering. The helper is not a parser, unifier or general Prolog interpreter. Python laboratory work is runnable without extra installations; writing the small facts/rules/goals on paper remains essential Paper 3 preparation.

## 20.2 — Persistent files and robust failure behaviour

### Formats and modes

A record groups related fields. Our invented stock record is (key, quantity, label): a positive signed-32-bit key, a nonnegative signed-32-bit quantity and a 1–8 character printable ASCII label. Zero quantity is valid; zero key is reserved for an empty random slot. CSV serial/sequential files use UTF-8, no header and exactly three fields. The deliberately small ASCII label rule keeps text and binary examples compatible. General CSV can quote delimiters; csv.reader/writer should handle that rather than naive split(',').

| Mode | Existing file | Missing file | Use |
|---|---|---|---|
| r | reads, does not truncate | exception | load text |
| w | truncates immediately | creates | replace scratch output |
| a | writes at end | creates | serial arrival log |
| rb | reads bytes | exception | fixed-slot read |
| wb | truncates bytes | creates | initialise scratch slots |
| r+b | read/update without truncating | exception | fixed-slot overwrite |

A context manager with open(...) as f closes the file on normal completion and on an exception. Manual open/close also works if every path guarantees cleanup, usually using finally. Closing releases resources and flushes Python's buffers; it is not an automatic database transaction or a guarantee against power loss. Never run write-mode examples on personal or production files. Use temporary directories.

### Organisation is not the same as access

A serial file stores records in arrival order. Reading the entire file is sequential access, but that does not make its organisation key-ordered. Searching an arbitrary key may inspect every record. find_serial returns the first match, and the serial writer permits duplicate keys to model an arrival log.

In this pack a sequential file maintains strictly increasing **unique** keys. A scan for key 2 through keys 1,3,7 can stop at 3. A scan for 9 still reaches the end, so worst-case inspections remain O(n). The early-stop algorithm is wrong if the ordering precondition is broken. Our read/write helpers check this invariant when sequential=True. They reject append=True with sequential=True rather than silently corrupting order.

To insert key 2 into 1,3,7, compare the next old key with the new key, write the smaller into new output, write the inserted record once, and copy the rest. If the old key equals the new one, reject or apply an explicitly chosen replacement policy. Do not overwrite a variable-length source while streaming it: output can destroy unread records. A production design would write a temporary file and replace only on success, with suitable durability/concurrency controls. The provided CSV writer validates all rows before opening w, but a disk-write failure can still leave incomplete output; it is not transaction-safe. Reading all rows and sorting in memory is a possible small-data method, not a streaming merge implementation.

### Random fixed-slot processing

Random access retrieves or changes a selected record without scanning all earlier records. This pack reserves capacity slots for integer keys 1..capacity, with maximum capacity 1000 for safe classroom files. It uses a direct map rather than hashing:

    offset_bytes = (key - 1) * 16

For key 3 the offset is 32 bytes. struct.Struct('<ii8s') specifies little-endian, two standard four-byte signed integers and eight label bytes: 16 bytes total, without guessed platform padding. Labels are NUL padded. All-zero bytes mean an empty slot. Nonzero data with key zero is rejected as corruption. An empty slot is not the same as a record with quantity zero.

Initialise with wb once, creating exactly capacity * 16 zero bytes. To update an existing file, use r+b, validate record and key range, seek to the calculated offset, and write exactly 16 bytes. To read, use rb, check the file size is a permitted positive multiple of 16, seek, read one slot, verify its stored key and decode the label. A corrupt or truncated file is an error, not an invitation to invent data. Text file positions must not be treated as general byte offsets for arbitrary variable-length encodings.

Direct addressing has a bounded number of record operations per lookup, but do not equate that with constant wall-clock time on every device. It reserves space even for absent keys and is unsuitable for a few very large sparse identifiers. A general random file may instead use an index or hashing with collision handling; neither is implemented here. Random overwrite does not use append mode, because append writes at the end rather than the desired slot.

### Exceptions and the right recovery layer

A syntax error prevents valid parsing. A runtime exception reports an exceptional event during execution, such as invalid integer conversion or a missing file. A logic error such as the wrong offset formula may produce a wrong answer without an exception. Testing and invariants are therefore still necessary.

Catch a failure where the program can make a meaningful decision: a UI can display an error and ask for a new path; a record parser can add record context and re-raise; an object setter should reject invalid state before mutation. Handle specific expected exceptions, not bare except over the whole program. Silently using pass can leave an empty display that looks like a successful load. Avoid broad catches that also hide programming bugs or cancellation.

    try:
        records = read_records(path)
    except FileNotFoundError:
        report_missing()
    except ValueError:
        report_bad_record()
    else:
        show_records(records)
    finally:
        report_attempt_finished()

else runs only when the try body completes normally; finally performs an action as the construct is left on either route. Prefer with for file cleanup. Avoid a return in finally because it can hide another return or exception. Raising an exception lets the caller decide how to recover. Exception handling does not repair a wrong algorithm or roll back a partly completed file write.

safe_load returns (records, None) on success or ([], error_class_name) for an expected file/format/decode failure. A valid empty file therefore gives ([], None), not the same result as a failed load. This is a small UI-boundary model; a real interface should provide suitable context without exposing sensitive paths. All examples here use invented data, no network and scratch storage.

## Retrieval and transfer

Without notes: derive five operand values; design a two-class inheritance example plus a separate aggregation; write a rule and show two bindings; explain serial versus sequential organisation; calculate byte offset; justify r+b rather than a; and distinguish cleanup, validation and recovery. Then attempt the [20 formative checks](quiz.md), [five labs](practicals.md), [post-class tasks](post-class.md) and [original 40-mark assessment](assessment.md). Public solutions and tests are learning resources, not secure examination material.
