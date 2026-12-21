# Topic 11 — Student reading
Original explanations and examples for 9618, 2027–2029 version 3, AS Paper 2. Read in order 11.1 → 11.2 → 11.3. Python laboratories support understanding; they do not replace Paper 2 pseudocode. Paper 3 is Advanced Theory; Paper 4 is the programming Practical. Official references and free extensions are in [resources](resources.md).

## 11.1 Programming basics: from a design to a program
A design specifies decisions before a programming language is chosen. Structured English might say: read two whole-number visitor counts, multiply adults by seven and children by four, add the charges, display the result. Preserve that order and each condition when translating. Do not invent an extra discount. A flowchart's input/output parallelogram becomes INPUT or OUTPUT; a processing rectangle becomes assignment; a decision diamond becomes a Boolean test; its labelled outgoing arrows determine branch direction. A back arrow requires a loop, not a repeated copy of the body.

Consider this text representation of a flowchart:

Start → INPUT Units → decision Units < 0?
- Yes → OUTPUT "invalid" → Stop.
- No → Charge ← Units * 4 → OUTPUT Charge → Stop.

A faithful translation declares Units and Charge as INTEGER, inputs Units, and uses IF Units < 0 THEN ... ELSE ... ENDIF. The multiplication belongs only in the non-negative branch. Trace Units=-2, 0 and 3: the outputs are invalid, 0 and 12. Those tests distinguish the branches and include equality. A translated design is not correct merely because the code runs: compare the operations, branch labels and outputs with the design.

### Names, constants and stored state
A variable names a location whose current value may change. A declaration records its type and identifier; initialisation supplies its first usable value. A constant names a value intended to remain fixed. Prefer ChildRate to an unexplained 4 repeated throughout a program. Python uppercase naming is a convention, not enforcement. Pseudocode makes the declaration and assignment roles explicit:

~~~text
CONSTANT AdultRate = 7
CONSTANT ChildRate = 4
DECLARE Adults, Children, Cost : INTEGER
INPUT Adults
INPUT Children
Cost ← Adults * AdultRate + Children * ChildRate
OUTPUT "Charge: ", Cost
~~~

Precondition: counts are non-negative integers. The separate Python model rejects invalid counts; this short algorithm assumes the design's precondition. A declaration is not an input operation. Cost has no usable value until assigned. For X ← X + 2, read the old X, evaluate the right side, then replace X; an initial X is necessary. The arrow is assignment, while = in a condition is comparison. In Python these become = and == respectively.

### Expressions and console input/output
Multiplication has priority over addition; parentheses communicate intended grouping. For A=11 and B=4: A DIV B is 2; A MOD B is 3; A / B is 2.75. This pack uses DIV/MOD examples with non-negative integers, avoiding language-specific negative rounding assumptions. Check a divisor before division. A Boolean expression produces TRUE or FALSE. Parenthesise compound conditions: (Age >= 12) AND (Age <= 17) means both limits must hold. Replacing AND by OR would admit every age. NOT reverses a Boolean result; it does not negate a numeric amount.

INPUT in pseudocode reads the named variable. Python input() returns a string, even when the user types digits. int(input()) attempts conversion and can fail; do not pretend a declared INTEGER automatically validates keyboard text in Python. Tests in this pack supply already-parsed values or simulated string attempts, so they never block on live input. OUTPUT can combine a label and a calculated result without changing stored values.

### Built-in functions and library routines
A supplied routine has an interface: its name, arguments, result and any preconditions. Read those before using it. For example, an original supplied function Clamp(Value, Low, High) returns Low below the interval, High above it, or Value inside it. It is not a request to memorise a new Cambridge routine. Clamp(12, 0, 9) gives 9. A library routine saves reimplementation but still needs appropriate inputs and tests.

String routines will be supplied in examinations; practise applying their contracts rather than memorising language spellings. For classroom examples here: LENGTH(S) counts characters; MID(S, Start, Count) uses a one-based start and returns Count characters; UCASE takes a character and returns its uppercase equivalent; & concatenates strings in pseudocode. For S="qr58", LENGTH(S)=4 and MID(S, 2, 2)="r5". Python len(s), s[1:3], s.upper() and + have related roles but not identical interfaces: the slice stop is exclusive and str.upper() works on a whole string. Do not translate MID(S,2,2) as s[2:2]. The lab deliberately restricts codes to ASCII A–Z followed by ASCII digits. Converting "07" to an integer discards its display-leading zero: preserve the original code separately if that formatting matters.

The guide's RAND(X) produces a real value from zero up to but excluding X. With positive integer X, INT(RAND(X))+1 selects a model integer in 1..X; do not claim equal outcomes from a single trial. INT discards the fractional part in the positive examples used here. Python's random APIs have different signatures; supply and explain the one used rather than guessing. Tests of random routines should check the interval, not demand one unpredictable result.

## 11.2 Constructs: make execution choices explicit
Sequence executes statements in order. Selection chooses a branch. Iteration repeats a body. An algorithm may nest these constructs while retaining a single understandable purpose for each block. Indentation helps the reader; matching end markers delimit pseudocode blocks.

### IF, ELSE and nesting
For dispatch, masses at most 2 kg cost 5 units, above 2 up to 5 cost 9, and above 5 cost 14. Express adds 3. Inputs are positive finite masses and a Boolean flag.

~~~text
DECLARE Base, Charge : INTEGER
DECLARE Weight : REAL
DECLARE Express : BOOLEAN
INPUT Weight
INPUT Express
IF Weight <= 2 THEN
    Base ← 5
ELSE
    IF Weight <= 5 THEN
        Base ← 9
    ELSE
        Base ← 14
    ENDIF
ENDIF
Charge ← Base
IF Express THEN
    Charge ← Charge + 3
ENDIF
OUTPUT Charge
~~~

The second weight test is reached only if Weight > 2. At exactly 2 the first branch applies; exactly 5 reaches the middle branch. Express is independent of the weight bands, so its test follows them. Two independent IF statements for the bands could overwrite Base. A Boolean flag need not be compared with the word "TRUE" as a string.

### CASE for alternatives of one selector
~~~text
DECLARE Choice : CHAR
INPUT Choice
CASE OF Choice
    'A' : OUTPUT "add"
    'V' : OUTPUT "view"
    'Q' : OUTPUT "quit"
    OTHERWISE : OUTPUT "invalid"
ENDCASE
~~~

CASE makes a fixed menu clear: one selected value chooses one action. OTHERWISE handles an unsupported choice. This example does not repeatedly display the menu; wrap the selection in a loop if the design requires that. Use IF for relationships involving different variables, such as weight and a flag. Python if/elif/else can implement this CASE behaviour without a literal CASE keyword. The supplied menu_action returns strings rather than actually performing any account or file action.

### Count-controlled repetition
Use a count-controlled loop when the number of iterations is established. For an integer N in 0..100:

~~~text
DECLARE N, I, Total : INTEGER
INPUT N
Total ← 0
FOR I ← 1 TO N
    Total ← Total + I
NEXT I
OUTPUT Total
~~~

N=4 gives successive totals 1,3,6,10; N=0 gives no body executions and Total stays zero. The pseudocode upper bound is inclusive. Python range(1,n+1) excludes its stop, so +1 preserves that meaning. Do not modify the control variable inside the body to force an exit. A STEP -1 loop can count down when required; its start/stop order must agree with that step.

### Pre-condition repetition and a sentinel
A WHILE checks before entry, so its body can execute zero times. Here -1 marks the end and is not included in the total. Other inputs are assumed non-negative integers.

~~~text
DECLARE Value, Total, Count : INTEGER
Total ← 0
Count ← 0
INPUT Value
WHILE Value <> -1
    Total ← Total + Value
    Count ← Count + 1
    INPUT Value
ENDWHILE
OUTPUT Total, Count
~~~

The first input is a priming read. Each body processes the current valid value and then reads the next. Omitting the final input repeats the same value indefinitely. For 4,0,6,-1 the final result is total 10 and count 3. For -1 first, the result is 0 and 0. The Python simulation instead checks positions in a supplied list and rejects a missing sentinel: that guard prevents a test from hanging and is not a claim that real keyboard input always ends.

### Post-condition repetition
A REPEAT checks after the body and stops when UNTIL becomes true. It fits asking for one choice before testing whether that choice is acceptable:

~~~text
DECLARE Choice : INTEGER
REPEAT
    INPUT Choice
UNTIL (Choice >= 1) AND (Choice <= 5)
OUTPUT Choice
~~~

This version assumes an integer was read. Python first_valid_attempt additionally handles arbitrary supplied strings, accepting only "1".."5". It uses while True and returns after acceptance because Python has no built-in REPEAT...UNTIL syntax. WHILE repeats while a condition is true; REPEAT stops when its condition is true. For a condition C, a post-condition implementation using WHILE normally repeats on NOT C after the first body.

Choose a loop by the design, not by habit: exactly six readings suggests FOR; a possibly empty sentinel stream suggests WHILE; a prompt that must occur once suggests REPEAT. Any can often be rewritten using another form, but clarity and fewer artificial flags are reasons to prefer one. Nested loops repeat an inner loop for each outer iteration. With two shelves and three positions, the body executes six times. Place an accumulator reset at the level that matches its purpose: a per-shelf total resets once per shelf, not once per item or only once for the whole room.

## 11.3 Structured programming: communicate through interfaces
Decomposition turns a large task into purposeful units that can be understood and tested separately. A procedure performs a task such as displaying a heading or updating caller state; it does not supply a function result to an expression. A function computes and returns a value used by its caller. Choose a function for a charge calculation and a procedure for a console report. Separation of calculation and input/output makes testing easier.

~~~text
PROCEDURE ShowHeading()
    OUTPUT "Club session"
ENDPROCEDURE

FUNCTION Charge(Adults : INTEGER, Children : INTEGER) RETURNS INTEGER
    RETURN Adults * 7 + Children * 4
ENDFUNCTION

CALL ShowHeading()
Cost ← Charge(3, 2)
OUTPUT Cost
~~~

The function call is replaced by its returned value, 29. OUTPUT is not RETURN: a printed 29 is not available to another calculation. A function should return an appropriate value on every reachable path. A zero-parameter procedure is still useful when it represents a meaningful repeated task.

### Vocabulary and parameter modes
The header identifies the routine and its formal parameters; a function header also declares the returned type. An interface includes that information plus the meaning, valid input domain and effects expected by the caller. In Charge(3,2), 3 and 2 are arguments (actual values); Adults and Children are parameters (formal names). Argument order matters when the interface is positional. Charge(2,3) is 26, not 29.

By value gives a routine its own parameter value. Assigning a new value to that parameter does not replace the caller's variable. By reference connects a parameter to caller storage; assigning through the parameter changes the caller's value.

~~~text
PROCEDURE AddCredit(BYREF Balance : INTEGER, BYVAL Amount : INTEGER)
    Balance ← Balance + Amount
    Amount ← 0
ENDPROCEDURE

DECLARE Credit, Extra : INTEGER
Credit ← 8
Extra ← 3
CALL AddCredit(Credit, Extra)
OUTPUT Credit, Extra
~~~

The output is 11,3. Balance aliases Credit; Amount is a local value initially copied from Extra. Setting Amount to zero does not change Extra. In this model the BYREF argument must identify writable storage, not a literal such as 8+3. Default passing in the guide is by value; functions should not take reference parameters. Local names belong to the routine invocation; using a shared global variable instead of a parameter hides a dependency and complicates tests. Recursion and object-oriented techniques belong to later content, not this topic's required solution.

Python uses assignment of object references to parameter names, not Cambridge's selectable BYVAL/BYREF modes. Rebinding an integer parameter does not rebind the caller's name. Mutating a shared list changes that list. add_to_box([value], amount) demonstrates a visible storage update; it is explicitly an analogy, not a direct translation of integer BYREF. In normal Python design prefer returning a new balance when mutation is unnecessary.

### Efficient pseudocode without obscurity
Efficiency includes avoiding needless work while preserving correctness. Compute an unchanged rate once outside a loop. Accumulate total and count in one pass rather than traversing the same readings twice. Do not replace a readable single test with several redundant branches. A shorter expression that divides by zero for an empty stream is worse, not better. For the empty session report, return/display "no readings" rather than calculate Total/0. The Python report uses None for an undefined mean; its caller decides a human-readable label.

Before submission, trace each branch and boundary, verify loop progress and termination, check every identifier is declared and initialised before use, and ensure routine calls respect types and parameter order. A test suite checks selected executable behaviours. A teacher must still mark the quality of the written justification, flowchart translation and interface explanation.

## Retrieval and transfer
Without looking back: draw a two-branch flowchart for the dispatch bands, translate it to nested IF, and annotate which comparisons occur for weight 5. Then write a REPEAT prompt and its equivalent WHILE version; explain the inverted condition. Finally trace AddCredit twice with different caller variable names to show that parameters are not tied to a particular spelling. Compare with [post-class](post-class.md) feedback after attempting the tasks.
