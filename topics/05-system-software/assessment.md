# Topic 5 — Original classroom assessment

**System software: sections5.1–5.2** · Cambridge9618, 2027–2029 version3 · Main-paper alignment: Paper1. **40 marks; suggested50 minutes.** No calculator or internet. This is independently authored practice, not a Cambridge paper and not a grade prediction. Paper3 is Advanced Theory; Paper4 is the programming Practical.

Name: ____________________  Date: ____________________

Answer in complete, scenario-linked explanations where requested. Show working for arithmetic. For model questions use the stated assumptions, not assumptions about an actual OS. Teacher marking guidance and code solutions must not be included in the student handout. They are public in the repository, so declare any access and use supervised fresh variants when appropriate.

## 1. A museum information terminal [8]
A terminal reads a visitor guide from storage, searches it in working memory and prints a ticket. Two applications may request the printer. The visitor account may read the guide but must not change it.

(a) Explain one reason for providing an operating system rather than letting both applications independently control shared hardware. [1]

(b) Apply each of these management responsibilities to this terminal, giving a distinct mechanism for each: memory, files, security, processes, hardware. [5]

(c) In a count-only RAM model, total capacity is30 units; the OS reserves8 and the guide process has12. A new request for11 units arrives. Calculate free units and state whether it is accepted. [2]

## 2. Select maintenance actions safely [8]
A technician sees a nearly full storage volume, a file-system consistency warning and slow access to a fragmented magnetic HDD. Important records have not yet been backed up. No changes have been authorised.

(a) Distinguish what a contents analyser would establish from what a file-system checking/repair tool would investigate. [2]

(b) State why formatting is not a harmless first response to these symptoms. [1]

(c) Explain one reason a virus checker needs current detection information, without claiming it guarantees a clean system. [1]

(d) Explain how defragmentation may help the stated HDD and why it does not reduce the logical size of the records. [2]

(e) A colleague compresses the only records copy on its existing drive and calls this a backup. Explain the difference between the two purposes and the remaining failure risk. [2]

## 3. Reusing a receipt library [5]
Two applications call routines from the same dynamic-link library. A developer proposes writing all these routines again instead.

(a) Explain two development benefits of using suitable existing library routines. [2]

(b) Give one potential benefit of a shared dynamic library and one dependency risk. [2]

(c) Explain why the applications still require integration tests even if the routines were previously tested. [1]

## 4. Translation choices [9]
A team maintains assembly code for a controller and high-level source for an interactive analysis tool.

(a) Describe the assembler's input and intended output. [2]

(b) Contrast a traditional ahead-of-time compiler workflow with interpreted execution. Include a consequence for repeated unchanged runs. [3]

(c) The team wants to try small expressions and inspect results rapidly during exploration. Justify choosing an interactive interpreted environment and give a relevant drawback. [2]

(d) Describe how a Java program can pass through both a compilation stage and a runtime execution stage. Distinguish bytecode from host-native code. [2]

## 5. Evidence from an IDE [8]
A shop program contains total=price+quantity. The specification requires price multiplied by quantity. With price7 and quantity3 the program displays10 instead of21.

(a) Explain how context-sensitive prompts and dynamic syntax checking support coding in different ways. [2]

(b) Explain the purposes of prettyprint and code-block folding, without claiming they establish correctness or stop folded code executing. [2]

(c) Describe an evidence-led debugging sequence using a breakpoint, single stepping, variable inspection, a watched expression and report/output evidence. Include actual and expected values and a suitable post-fix check. [4]

## 6. Evaluate a classroom model [2]
A Python program simulates memory requests and all27 provided reference test methods pass.

(a) State one important feature of real memory management that a count-only allocation model does not implement. [1]

(b) Explain why the test result does not establish that the model is correct for every possible input or equivalent to a real OS. [1]

**Total:40.** Check that answers distinguish a named tool from how it solves the stated problem.

Scope reference only: [official syllabus,5.1–5.2](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf). Official assessment listings: [Cambridge past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/). No official question or mark scheme is reproduced.
