# Topic 16 — Five Python modelling labs and challenges

Original, bounded, standard-library-only activities for Python 3.10+. These are theory experiments, not a real kernel, compiler or memory stress test. They use only supplied synthetic data. Never allocate huge arrays, launch busy loops/processes to simulate load, edit OS settings, or pass untrusted code to eval/exec. Save a prediction, trace, implementation/test evidence and a limitations paragraph for each lab.

## Setup and contract
Copy [starter.py](starter.py) to a separate working folder as solutions.py and put [test_solutions.py](test_solutions.py) alongside it. Fill the functions there. Keep the repository's [reference solutions](solutions.py) separate until after an attempt. From that working folder run python -m unittest -v test_solutions.py. From the unchanged repository root run python -m unittest discover -s topics/16-advanced-system-software -p 'test_*.py' -v to check the reference. No packages/network required. The starter intentionally raises NotImplementedError; it is not a passing implementation.

Use exceptions as specified below. Inputs outside the stated contract need not mimic a real OS. The supplied suite has 28 methods, including bounded enumerations; passing tests is evidence, not a proof for every input.

## Lab 1 — Explain four schedulers (55–70 min)
**Aim:** model CPU allocation and distinguish a trace from a performance claim.

**Contract:** schedule(jobs, policy='FCFS', quantum=2), where each job is (unique non-empty name, nonnegative integer arrival, positive integer burst). IDLE is reserved. Policies FCFS, SJF (non-pre-emptive), SRT and RR only. One CPU, no I/O, no priorities, zero overhead. Ties use arrival then input order; an SRT tie therefore retains an earlier-arrived job. RR queues arrivals at the slice endpoint before requeuing the expired job. Return (name,start,end) slices; represent idle intervals explicitly. Adjacent RR dispatches remain separate, even for the same job. SRT adjacent same-job units are merged.

1. On paper trace [('A',0,5),('B',1,2),('C',2,1)] for all policies before coding.
2. Build ready/pending structures and remaining-time records. When no work is ready, advance to the next arrival rather than using an unbounded busy loop.
3. For SJF/SRT select only arrived jobs; for RR preserve queue order. Validate names, arrival, burst, policy and positive integer quantum; invalid values raise ValueError.
4. Implement metrics(jobs,trace) for a valid generated trace: completion=last end, turnaround=completion-arrival, waiting=turnaround-burst. The last formula assumes one CPU burst and no I/O.
5. Verify CPU-time conservation and no execution before arrival. Run tests 1–11, inspect a failing assertion before changing code.

**Expected trace checkpoints:** FCFS A0–5 B5–7 C7–8; SJF A0–5 C5–6 B6–8; SRT A0–1 B1–3 C3–4 A4–8; RR2 A0–2 B2–4 C4–5 A5–7 A7–8. FCFS waiting times 0,4,5; RR waiting 3,1,2. A lone X(3,1) starts with IDLE0–3. Empty input returns [].

**Challenge:** compare RR quanta 1,2,20 for the same jobs; explain first-response versus waiting and a switching cost the model omits. Design a continuous-arrival scenario suggesting SJF/SRT starvation, but simulate only a small finite prefix. **Evidence:** all traces, metric definitions, one boundary test and a workload-specific recommendation. **Limits:** no real CPU, blocking, burst prediction or context-switch overhead.

## Lab 2 — Translate and reject addresses (40–50 min)
**Aim:** use page/frame mappings and segment base/limit checks correctly.

**Contract:** page_address(address,page_size,table) uses nonnegative integer byte addresses and positive integer page size. table maps virtual page to nonnegative frame or None. Unknown page is invalid (ValueError); None is a valid non-resident page (LookupError modelling a page fault). The function does not fetch a disk page. segment_address(segment,offset,table) uses a segment table mapping to (nonnegative base, positive length); require integer 0 <= offset < length and an existing segment, otherwise ValueError.

1. Split 900 by 256 into page 3 and offset 132; table {3:7} should yield 1924.
2. Implement quotient/remainder translation, then check addresses 0 and 255 under {0:4}; expect 1024 and 1279.
3. Contrast page 1 mapped to None with page 1 absent from the table. Explain why non-resident and illegal differ.
4. Implement segment checks before addition. For {2:(4000,600)}, offset 140 gives 4140; 599 gives 4599; 600 must be rejected.
5. Run tests 12–17. Create one new first/last-offset test and annotate the state changes a real page-fault handler would need beyond this function.

**Challenge:** add a separate, explicitly tested read/write permission check in your working copy. Do not claim arithmetic translation alone provides protection. **Evidence:** labelled page/frame picture, segment boundary table and error explanations. **Limits:** no TLB, actual RAM, storage transfer, compaction or access rights in the reference.

## Lab 3 — Compare replacement and explain thrashing (45–60 min)
**Contract:** replace_pages(references,frames,policy='FIFO') accepts finite nonnegative integer page IDs, a positive integer frame count and FIFO or LRU. Returns (faults,log); each log row is (page,hit,resident_tuple). Tuple order is oldest-load first for FIFO and least-recent-use first for LRU, not physical frame numbering. Invalid page/count/policy raises ValueError.

1. With three empty frames trace 1,2,3,1,4. FIFO evicts 1; LRU evicts 2. Both have four faults so far.
2. Implement miss/eviction and distinguish hit handling. FIFO hits do not move an item; LRU hits move it to most recent.
3. Append reference 2. FIFO still totals four faults; LRU now totals five. Explain why one finite example does not prove FIFO universally better.
4. Model 1,2,1,2,1,2 with one frame, then two. Expect six faults versus two. Explain the working-set pressure represented, without stressing the computer.
5. Run tests 18–21 and check resident count never exceeds capacity in your own examples.

**Challenge:** log a synthetic dirty flag and writeback count in a separate function. Explain why equal fault counts may still imply different I/O costs. **Evidence:** every resident set/hit, totals, one counterexample to an overgeneralisation, and a remedy linked to evidence. **Limits:** fixed frame allocation, no concurrent process interaction, real disk time or dirty pages in the reference.

## Lab 4 — Lexemes, grammar and diagrams (45–60 min)
**Aim:** keep lexical recognition separate from syntax, and connect BNF to paths.

**Contract:** tokens(source) returns lexeme strings for whitespace-separated or adjacent toy-language symbols: identifiers start with an ASCII letter and continue with letters/digits, integer literals use digits, assignment is :=, and operators/delimiters are + - * ( ). Whitespace is ignored; unknown characters raise ValueError. This is not Python tokenisation, a comment/string lexer or a parser. valid_name(text) recognises exactly the slide name language: initial A/B, followed by zero or more A/B/0/1. It is deliberately narrower than the lexer identifier rule.

1. Tokenise total := count + 12 and (8-3)*2 by hand, then implement left-to-right longest-pattern matching. Preserve := as one lexeme.
2. Show that 7 + * 2 tokenises but cannot fit an ordinary arithmetic expression grammar. Show that A @ 2 fails lexically in the toy language.
3. Use <letter> ::= A | B; <tail> ::= <letter> | 0 | 1; <name> ::= <letter> | <name><tail>. Derive AB10 and reject 0A, A_1 and empty input.
4. Draw a syntax diagram: ENTRY→LETTER→junction→EXIT, with junction→LETTER-or-DIGIT→junction. State LETTER=A/B and DIGIT=0/1. Narrate each symbol's path.
5. Implement the name recogniser without eval, then run tests 22–24. Test 24 checks all strings of lengths 0–4 over A,B,0,1,_ against a separately stated property.

**Challenge:** design a different grammar admitting only names with an even number of tail digits and explain how the diagram must change. A recogniser alone is not a derivation. **Evidence:** token list/classes, a complete derivation, a labelled diagram and accepted/rejected examples. **Limits:** no general parser, symbol table or code generation in the reference; extend these only with explicit grammar rules.

## Lab 5 — Safe RPN evaluator (40–55 min)
**Contract:** rpn(expression) accepts whitespace-separated signed integer operands and binary + - * /. Push values; for an operator pop right first, then left. Return one numeric result. Stack underflow, extra/missing final operands and unknown tokens raise ValueError; division by zero raises ZeroDivisionError. / follows Python numeric division, so results can be floating point. Empty input is invalid. Never use eval/exec.

1. Predict stacks for 8 3 - 2 *; implement 10 as the result using the correct pop order.
2. Compare 7 2 + 3 * (27) and 7 2 3 * + (13). Explain how RPN expresses grouping without parentheses.
3. Add tests before handling errors: 2 +, 2 3, cat, 9 0 /. Explain which invariant fails in each.
4. Run tests 25–28. Add your own division/subtraction order case and a signed operand example.
5. Connect tokens→structure/evaluation to lesson 4, but do not call this evaluator a whole compiler.

**Challenge:** extend a separate copy with named variables using a supplied dictionary, rejecting missing names. Do not allow Python expressions, function calls or arbitrary source. **Evidence:** full stack trace, error tests, operand-order explanation and a numerical-limit note. **Limits:** no unary operators except signs inside integer tokens, no general floating-point input syntax, no variables in the reference, no arbitrary-precision rational division.

## Finish and reflect
Review the reference only after prediction and testing. For each discrepancy record input, expected result, actual result, violated rule, fix and rerun. Then complete [post-class retrieval](post-class.md). Passing tests does not demonstrate all theory components: retain your state diagrams, compiler explanations and BNF/diagram derivations too.
