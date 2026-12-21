# Topic 16 — Original summative assessment (40 marks)

Cambridge 9618 §§16.1–16.2, 2027–2029 version 3. Original classroom questions in an exam-style format; not a Cambridge paper, past-paper reproduction or grade prediction. Suggested time: 65 minutes. No calculator. Answer with explanations and workings. Topic 16 is Paper 3 Advanced Theory; Paper 4 is the programming Practical. Public teacher guidance is separate at [mark-scheme.md](mark-scheme.md); use a controlled copy for a closed assessment.

## 1. A shared media workstation [8]
(a) Several students' jobs need the processor and a printer. Explain two ways an OS can improve useful resource use without upgrading the hardware. [2]
(b) A user selects a file by name in a graphical interface. Explain how software hides hardware complexity in this operation, and identify a failure that this abstraction does not remove. [2]
(c) State the state transition when a running process requests input that is not yet available, and the transition when that input completes. [2]
(d) Explain the kernel's role when a timer interrupt leads to selection of another ready process. Include how the interrupted process can later resume correctly. [2]

## 2. Scheduling a small workload [8]
Jobs D,E,F have (arrival, CPU burst) values D(0,4), E(1,1), F(2,2). Assume one CPU, one burst per job, no I/O, zero overhead. For ties use earlier arrival then the order D,E,F. Represent the trace with labelled start/end times.
(a) Trace non-pre-emptive first come first served. [3]
(b) Trace pre-emptive shortest remaining time. Reconsider at arrivals. [3]
(c) Compare E's waiting time in the two traces and give one reason why the policy with the lower wait here is not automatically best for every workload. [2]

## 3. Managing memory [10]
(a) Pages contain 512 bytes. Logical address1667 belongs to a page mapped to physical frame5. Find its page number, offset and physical address, showing the calculation. [3]
(b) Segment4 has base7000 and length300 bytes. Decide whether offset300 is valid and justify the decision. [1]
(c) Explain two differences between paging and segmentation, including the allocation units and a fragmentation implication. [2]
(d) Two initially empty frames receive references 1,2,1,3. State which page is evicted at the final reference under FIFO and under LRU. [2]
(e) Explain how an overloaded virtual-memory system can enter disk thrashing, and why simply starting more processes may worsen useful throughput. [2]

## 4. Translation decisions [6]
The toy language recognises letter-starting identifiers, decimal integers, :=, +, -, *, ( and ).
(a) A fragment contains @; another contains 7 + * 2. Identify the translation stage that would reject each and explain the difference. [2]
(b) Explain code generation and optimisation using an example of each for x := 4 * 5. State the behaviour-preservation condition. [2]
(c) Explain how an interpreter can execute a program without first saving a separately translated whole-program executable. Give one conditional development benefit or repeated-execution cost compared with compiling a reusable target. [2]

## 5. Grammar and paths [4]
Use this BNF, with terminals A,B,0,1:

    <letter> ::= A | B
    <tail> ::= <letter> | 0 | 1
    <name> ::= <letter> | <name><tail>

(a) Give a complete derivation of A01, and explain why 0A is not admitted. [2]
(b) Draw or precisely describe an equivalent syntax diagram, including entry, exit, the mandatory first symbol and a repetition route. Explain why an entry-to-exit bypass would be incorrect. [2]

## 6. RPN evaluation [4]
A numeric evaluator supports whitespace-separated integers and binary + - * /. Stacks are written bottom to top, left to right.
(a) Evaluate 18 7 4 - /, showing the stack after each token and the operand order for subtraction and division. [3]
(b) Explain why 5 + must be rejected rather than returning a partial answer. [1]

**Total: 40 marks.** Review each answer for declared assumptions, correct layer of responsibility and justified boundary checks.
