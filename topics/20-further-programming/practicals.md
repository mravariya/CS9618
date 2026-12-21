# Topic 20 — Five Python labs and challenges

Original fictitious makerspace tasks, §20.1 then §20.2. Python 3.10+, standard library only; no network/accounts. Work in a disposable directory. Modes w/wb erase existing files: do not use personal paths. Starter stubs deliberately fail. [Reference](solutions.py) and [28 test methods](test_solutions.py) are public learning support, not secure assessment answers.

## How to work and test

For each lab: write input/output/error contracts; predict normal/boundary/invalid cases; implement; record actual results; explain a correction. Save evidence as a small text table with test purpose, input, expected result, actual result and explanation. To test a personal implementation without editing repository reference code, copy starter.py into a separate scratch folder as solutions.py, copy test_solutions.py beside it, and run python -m unittest -v. Fill all required names before running the full suite: incomplete stubs are expected to fail. Run the reference suite from repository root with:

    python -m unittest discover -s topics/20-further-programming -p "test_*.py" -v

The helper APIs below define the exercise, not official language syntax. Do not alter Topics 1–19.

## Lab 1 — Addressing model and procedural total (35 minutes)

**20.1; low-level portion P3 only.** Implement operand(mode,arg,memory,ix=0,pc=0) with keyword-only ix/pc. memory is a small list of integer cells. Immediate returns arg; direct reads memory[arg]; indirect reads memory[memory[arg]]; indexed reads memory[arg+ix]; relative reads memory[pc+arg]. PC is the next-instruction address, offsets are word units. Reject unknown modes with ValueError and every invalid address (including negative or bool) with IndexError. Immediate needs no memory lookup. This is a resolver, not an instruction-set emulator.

Use M[4]=9, M[9]=27, M[12]=41, IX=3, PC=10; predict the five forms on slide 7. On paper write LD #4 / ADD @10 / ST @11 with M[10]=7, then trace accumulator and output. Declare notation before extending a program. Implement total_nonnegative(values): sum ordinary nonnegative integers, empty sum zero, reject negative/non-integer/bool with ValueError, do not mutate input. Explain sequence/selection/iteration and parameters/return.

Evidence: five effective-address/value traces, one toy program trace, three total tests, plus reference tests 1–7. Challenge: explain how a relative target changes when the program relocates by 100 words; separately reason about a four-byte element array in a byte-addressed machine. Do not change the toy unit convention silently.

## Lab 2 — Objects with responsibilities (50 minutes)

**20.1; P3/P4.** Design a class diagram first. Item(code,days) requires a nonblank string code and ordinary integer days >=1. Store per-instance state; get_code/get_days read it; set_days rejects invalid input before assignment. Item.fee returns days*2. Kit inherits Item and overrides fee to add 3, using super(). Basket(items=()) copies the input iterable into a list of Item references; reject non-Items with TypeError. total_fee calls each object's fee and sums; empty total is zero.

Trace a=Item("A",2), b=Kit("B",1), basket=Basket([a,b]): total 9. Then a.set_days(3): total 11. After invalid set_days(0), a remains 3. Explain is-a versus has-a and why list copying does not clone the Item. _days is conventionally non-public, not enforced privacy.

Evidence: diagram, independent-instance test, invalid setter test and polymorphic loop, reference tests 8–12. Challenge: create Camera(Item) with another justified fee override without editing Basket.total_fee. Show inherited validation still holds. Avoid a chain of type-name tests.

## Lab 3 — Facts, rules, goals and a relational model (35 minutes)

**20.1; P3 only for declarative programming.** Write these fictitious facts in Prolog-style notation: Uma belongs to art; Sol belongs to music; art owns brush and easel; music owns drum. Write can_borrow(Person,Object) using a shared Club variable and show answers to can_borrow(uma,X), can_borrow(P,drum), and can_borrow(uma,drum). A failure is no proof from these facts, not a universal real-world assertion.

In Python implement eligible(members,stock), where members contains (person,club) and stock contains (club,object). Return a set of (person,object) pairs joined on the same club. Empty relations give an empty set. Duplicate proof paths collapse because this API returns a set; do not promise Prolog solution order/multiplicity. It is not a general logic interpreter. No Prolog installation is required to complete the lab.

Evidence: source facts/rule, substitution trace with two Uma answers, a failing goal, reference tests 13–15. Challenge: diagnose a rule using two unrelated club variables and provide a concrete wrong result it permits. Optional SWI-Prolog use can check the written facts/rules, but the core lab remains offline Python plus paper.

## Lab 4 — Serial and sequential CSV records (55 minutes)

**20.2; P3/P4.** Define frozen dataclass Record(key,quantity,label). validate(record) returns the record or raises: wrong object type TypeError; invalid fields ValueError. key is ordinary int 1..2147483647; quantity ordinary int 0..2147483647; label 1..8 printable ASCII characters (codes 32..126). This small shared schema supports both CSV and fixed slots. Boolean is not an allowed integer here.

Implement write_records(path,records,append=False,sequential=False): validate all supplied rows before opening; write UTF-8 CSV without a header, exactly three fields; w replaces, a appends; with closes the file. sequential=True requires strictly increasing unique keys. Reject append and sequential together: an ordered merge/rewrite is a separate challenge, not a silent sort. Implement read_records(path,sequential=False): parse with csv.reader, convert integers, validate every row and check ordering when requested. Invalid field count/conversion/order must raise ValueError, not return a partial success list. Syntax-level CSV errors may propagate as csv.Error; safe_load in Lab 5 handles them.

Implement find_serial(records,key): first matching Record or None, no order assumption. find_sequential has a validated ascending-key precondition and can stop when current key exceeds the target. Both scan worst-case O(n). Test arrival keys 3,1,7 versus ordered 1,3,7; search for 2 and explain the difference.

Evidence: write/read equality, append preservation, w truncation using only scratch data, malformed/duplicate/out-of-order records, reference tests 16–23. Challenge: merge one new record into an ordered scratch file, rejecting duplicate keys and writing a new output file. Document partial-write risk and a possible temp-file/replacement design. Reference write_records validates input first but is not transactional.

## Lab 5 — Direct-address random slots and exception boundaries (60 minutes)

**20.2; P3/P4.** Import struct and define SLOT=struct.Struct('<ii8s'), exactly 16 bytes. Use signed 4-byte key, signed 4-byte quantity, ASCII label padded to 8 bytes. Empty slot is all-zero bytes; quantity zero in a real record is valid. Limit capacity to ordinary integer 1..1000. create_random(path,capacity) creates/truncates scratch file to capacity*16 zero bytes with wb. slot_offset(key,capacity) rejects non-int/bool/out-of-range keys with ValueError and returns (key-1)*16.

put_random(path,record) validates the record, opens existing file r+b without truncating, checks positive size divisible by 16 and at most 1000 slots, validates the key against that capacity, seeks and writes one packed slot. get_random(path,key) opens rb, performs size/range checks, seeks and reads exactly a slot. Return None only for a genuinely all-zero empty slot; reject key-zero/nonzero-data corruption, wrong stored key, invalid fields/ASCII and truncated layout. A lookup of key 3 in a five-slot file uses byte offset 32 and leaves other slots alone. This is direct addressing, NOT hashing or a general sparse-key database.

safe_load(path) calls read_records and returns (rows,None), or ([],type(exc).__name__) on expected OSError/ValueError/csv.Error/UnicodeError. Do not catch every possible BaseException or silently return an empty success. Demonstrate missing file, malformed record and successful empty file as three different observations. Explain exception/logic/syntax error, why with is still needed and the difference between except/else/finally.

Evidence: size 80 for capacity five; empty slot; write/update/read; neighbour unchanged; key 0 and capacity+1 rejected; short/corrupt file; reference tests 24–28. Challenge: create an independent corrupt-label test and design a recovery message/retry strategy. No claim of crash-safe, concurrent or secure database processing is made.

## Review rubric for each lab

Correct contract and preconditions; readable implementation; normal/boundary/invalid predicted tests; correct actual evidence; explanation of one misconception; no personal-file changes. Use [post-class](post-class.md) for spaced transfer and the [40-mark assessment](assessment.md) after feedback. Passing tests is evidence for specified cases, not proof for every possible input.
