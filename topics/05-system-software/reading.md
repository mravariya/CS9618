# Topic 5 — Student reading

Original independent explanations for Cambridge 9618 (2027–2029 version 3), sections 5.1 then 5.2. Main assessment: Paper 1. Python models provide learning evidence, not an OS or general-purpose translator. Paper 3 is Advanced Theory; Paper 4 is the programming Practical.

## How to study
Read 1–6 before lesson 1, 7–13 before lesson 2, 14–19 before lesson 3, 20–25 before lesson 4, 26–30 before lesson 5 and 31–36 before lesson 6. Cover each worked answer before attempting its question. Draw one labelled mechanism and state one limitation per lesson.

## 1. Why an operating system? (5.1)

A library kiosk searches a catalogue, prints receipts and responds to a touch screen. The application should not need a new printer-control routine for every printer model. An operating system provides a managed environment between applications and hardware, together with services applications can request.

**Apply:** What happens if each application controls the printer independently?

**Worked reasoning:** Their output may conflict. The OS coordinates access and offers a consistent service; an appropriate driver handles device-specific communication.

## 2. Three layers, different responsibilities (5.1)

User → application → OS service → driver → peripheral is a useful request path. The application asks to print; the OS checks permission and queues work; the driver translates control requests for the device. Hardware performs the physical operation. A graphical interface is one way to interact with an OS, not the entire OS.

**Apply:** Can a computer use an OS without a graphical desktop?

**Worked reasoning:** Yes. A command-line or embedded system can use OS services without a desktop GUI.

## 3. Five management responsibilities (5.1)

For the kiosk, memory management tracks occupied storage in RAM; process management coordinates running work; file management organises persistent records; hardware management coordinates devices; security management controls access. These cooperate rather than acting as five separate operating systems.

**Apply:** Classify preventing one account from opening another account’s file.

**Worked reasoning:** Security management applies permissions, while file management locates and organises the file. Explain the primary role and interaction.

## 4. Memory: allocation and protection (5.1)

Suppose RAM has 24 model units. The OS reserves 6, catalogue work receives 10 and printing needs 4. There are 4 units left. Management records allocations, prevents conflicting ownership and reclaims memory when work finishes. A program must not treat another program’s region as its own.

**Apply:** Will a new request for 5 units fit in this simplified model?

**Worked reasoning:** No: only 4 are free. Releasing the 4-unit printing allocation would leave 8. Real allocation also depends on layout and policy.

## 5. Processes share processor time (5.1)

A process is a program in execution, with state such as its current instruction and data. On one processor core, the OS can switch between processes so the user experiences concurrent progress. A process waiting for device input need not occupy the processor while other work is ready.

**Apply:** Do three open applications prove three instructions execute simultaneously?

**Worked reasoning:** No. A single core may interleave their work. Multiple cores can additionally allow parallel execution.

## 6. Follow a simple execution trace (5.1)

In a classroom model, jobs A and B need 3 and 2 ticks. Give each unfinished job one tick per turn: A, B, A, B, A. B finishes at tick 4; A at tick 5. Saving each job’s remaining work makes resumption possible. This model illustrates management, not a required AS scheduling algorithm.

**Apply:** If B waits for input after its first tick, must A stop too?

**Worked reasoning:** No. If A is ready, the OS can let A progress while B waits. Exact decisions depend on policy.

## 7. Files: organisation and controlled operations (5.1)

File management maintains names, directories, locations and metadata, and supports creating, opening, reading, writing and deleting files. A path identifies a file within a directory structure. Persistent files remain after a process ends, unlike its temporary working state.

**Apply:** Why is saving to /reports/day1.txt not just a RAM operation?

**Worked reasoning:** The OS must locate or create a persistent file and arrange storage operations, not merely allocate working memory.

## 8. Security: identify, authorise, record (5.1)

Authentication establishes which account is requesting access. Authorisation decides what that account may do. A student might read a shared worksheet but be unable to overwrite it. Permission checks can protect files, devices and other resources. Security also involves updates and protective tools; an OS cannot guarantee perfect safety.

**Apply:** If a correct password is supplied, may the account edit every file?

**Worked reasoning:** No. Identity verification does not grant every permission. The requested operation still needs authorisation.

## 9. Hardware: drivers and coordination (5.1)

Devices differ in commands and speed. Drivers support device-specific communication; OS services present usable interfaces to applications. Buffering can hold data temporarily when producer and consumer speeds differ. A print queue can hold jobs while a printer deals with earlier work.

**Apply:** Why should a document editor not directly manage every printer’s mechanism?

**Worked reasoning:** Using OS printing services and a suitable driver avoids rebuilding device-specific control in every editor and allows shared access.

## 10. Utilities support maintenance (5.1)

A utility is software aimed at maintaining, analysing, protecting or managing the system and its data. Utilities may be bundled with an OS or supplied separately. A file manager supports ordinary file operations; a disk analyser helps identify where capacity is being used. Choose a tool from symptoms, not from a memorised name alone.

**Apply:** A drive is almost full. Must it be formatted?

**Worked reasoning:** No. Analyse usage first, review safe removal or archiving and preserve important data. Formatting is potentially destructive and not a first diagnostic step.

## 11. Formatting is preparation, not tidying (5.1)

A formatter prepares a storage volume for a file system by establishing required organisation and metadata. Existing files may become inaccessible. Formatting is different from deleting a few unwanted files, compression or arranging file fragments. A quick format is not a promise of secure erasure.

**Apply:** Which is safer before preparing a drive that contains needed work?

**Worked reasoning:** Make and verify a separate backup, confirm the correct device and obtain permission. A classroom exercise should use a model instead of a real drive.

## 12. Virus checks: detection has limits (5.1)

A virus-checking utility examines files or activity for signs of malicious code, using updated detection information and other techniques. It may report, quarantine or remove a suspected item. A clean scan reduces concern but is not proof that no malware exists. Do not test with real malware.

**Apply:** Why are updated detection data useful?

**Worked reasoning:** New malicious patterns appear; old detection data may not recognise them. Updates improve coverage without guaranteeing complete detection.

## 13. Defragmentation: match the storage medium (5.1)

On a magnetic hard disk, a file stored in separated fragments can require extra head movement. Defragmentation reorganises placement to reduce this cost. It does not make the file logically shorter or create capacity by compression. Do not recommend routine manual defragmentation for SSDs, whose access characteristics differ.

**Apply:** Does a 12 MB file become 6 MB because it is defragmented?

**Worked reasoning:** No. Placement changes, not the file’s logical contents or size.

## 14. Analyse capacity; diagnose structure (5.1)

A contents analyser summarises storage usage by file, folder or category. A disk repair tool checks relevant file-system structures and may try to fix inconsistencies. Repair may not recover all data and cannot promise to repair physically failed hardware. Back up important data before risky maintenance.

**Apply:** Which tool first helps explain why a videos folder uses most capacity?

**Worked reasoning:** A contents analyser. A structural file-system error instead suggests an appropriate checking or repair utility.

## 15. Compression and backup solve different problems (5.1)

Compression encodes data in a form that can use fewer bytes; lossless compression permits exact reconstruction. Backup creates an additional recoverable copy, ideally isolated from the original failure. Compressing a single copy on the same drive is not a backup strategy. Some data compress poorly or even grow due to overhead.

**Apply:** A learner compresses the only coursework folder on its original drive. Is it protected against drive failure?

**Worked reasoning:** No. Both the original and archive can be lost together. A separate verified recoverable copy is needed.

## 16. Select utilities from a scenario (5.1)

A kiosk has little free space, a fragmented HDD and valuable logs. First identify large files; make and verify a separate backup before changes; consider appropriate HDD maintenance if justified. A suspicious download calls for protective checking, not defragmentation. “Use all utilities” is not a reasoned recommendation.

**Apply:** Why check a restore rather than just seeing a backup file exist?

**Worked reasoning:** The copy might be incomplete, damaged or unusable. A restore check gives evidence that recovery works.

## 17. Program libraries: reuse an interface (5.1)

A program library supplies existing routines through a documented interface. A developer can call a tested routine rather than reimplementing it, saving development and testing effort. The caller must still meet its input contract, handle errors and test integration. Reuse does not automatically make a whole application correct.

**Apply:** Does importing a library remove the need to test your own application?

**Worked reasoning:** No. It may be misused, have unsuitable behaviour or change between versions. Integration still needs tests.

## 18. Dynamic libraries: shared code, dependencies (5.1)

A dynamic-link library can provide routines loaded or linked for a program at load time or during execution. Several programs can use a shared library implementation, reducing duplicated distribution or memory in suitable systems. A shared update can fix multiple callers, but missing or incompatible versions can break them.

**Apply:** Why can replacing a DLL fix one problem and create another?

**Worked reasoning:** Programs depend on its interface and behaviour. An incompatible update can violate a caller’s expectations. Version and deployment management matter.

## 19. Operating-systems checkpoint (5.1)

Explain the path from opening a report to printing it: permission check, file lookup and read, working-memory allocation, processor time, queued output and driver communication. Then distinguish a backup, a capacity report and file-system repair. These are connected services with different purposes.

**Apply:** What is missing from “the OS prints the document”?

**Worked reasoning:** It lacks an explanation of access control, file and memory handling, coordination and device-specific communication. An answer needs mechanisms applied to the task.

## 20. Why translate a program? (5.2)

A processor executes instructions in its machine-code instruction set. Human-readable assembly and high-level source require suitable translation or execution software. A translator does not convert every programming language into every machine language automatically. Target architecture, language and implementation matter.

**Apply:** Can an executable built for one architecture always run natively on another?

**Worked reasoning:** No. Its instruction set and platform requirements may differ. An emulator or different build may be needed.

## 21. Assemblers translate symbolic low-level source (5.2)

An assembler converts assembly instructions and symbolic operands into machine-code representation for an instruction set. It can resolve labels and report invalid instructions or undefined symbols. A mnemonic is not itself the binary instruction fetched by the processor.

**Apply:** Why does a label help the programmer?

**Worked reasoning:** It names a location so references can be resolved by the assembler instead of the programmer manually recalculating numeric addresses.

## 22. Compilers translate before execution (5.2)

A compiler translates source into target code, reporting detected translation errors. A traditional ahead-of-time toolchain produces an executable after any required linking. Once successfully built, the executable can be run repeatedly without translating the same unchanged source each time. A compiler can also target intermediate code.

**Apply:** Does successful compilation prove the bill total is correct?

**Worked reasoning:** No. A logically wrong formula can be valid source. Execution and suitable tests are still necessary.

## 23. Interpreters translate and execute work (5.2)

An interpreter carries out a high-level program through an execution environment, handling source or an intermediate representation during execution. In a simple classroom model it deals with one statement at a time and stops when an error is reached. Real implementations may parse or compile internally, so “one physical line at a time” is not a universal definition.

**Apply:** Why is an interactive interpreter convenient for exploration?

**Worked reasoning:** It allows small pieces of work to be tried quickly and feedback inspected without a separate manual build-and-run cycle.

## 24. Compare build and run costs fairly (5.2)

Ahead-of-time compilation has a build cost but often produces efficient target code for repeated use. Interpreted execution needs a suitable runtime and may repeat execution overhead, while offering interactive feedback. Actual performance depends on implementation and workload: “compiled is always faster” is too strong.

**Apply:** For an unchanged computation run thousands of times, which cost can be spread across runs?

**Worked reasoning:** The one-off build cost. Compare total build plus execution time, not an isolated label.

## 25. Errors: detection is not correctness (5.2)

A syntax error violates grammar, such as an incomplete expression. A runtime error occurs during execution, such as an attempted division by zero. A logic error is a valid execution producing the wrong result. Translation may detect syntax problems, but cannot guarantee freedom from every runtime or logic error.

**Apply:** total = price - quantity runs, but multiplication was intended. Which kind of error?

**Worked reasoning:** Logic error. The expression can be syntactically valid and executable yet fail the specification.

## 26. Choose a translator with a reason (5.2)

For distributing a repeatedly run native desktop tool, an ahead-of-time build may suit performance and source distribution goals, subject to target compatibility. For trying expressions while investigating a problem, an interactive interpreter may suit rapid feedback. Justify both the advantage and its cost in the given situation.

**Apply:** Is “interpreter is easier” a complete justification?

**Worked reasoning:** No. Explain a relevant workflow benefit, such as immediate small-step trials, and acknowledge runtime requirements or overhead.

## 27. Hybrid systems: Java as a case (5.2)

A Java compiler can translate .java source into .class bytecode. A Java Virtual Machine runs that intermediate code on a compatible platform. A JVM may interpret bytecode and compile frequently executed parts to native code at runtime. Bytecode portability requires a suitable runtime and compatible dependencies.

**Apply:** Is a .class file necessarily native machine code for the current CPU?

**Worked reasoning:** No. It normally contains JVM bytecode. The runtime bridges that representation to execution on the host.

## 28. An IDE integrates development tools (5.2)

An Integrated Development Environment combines tools such as a source editor, build or run controls and debugging facilities. It may invoke a separately installed compiler or interpreter. The IDE is not itself synonymous with the translator, and a translator can be used without an IDE.

**Apply:** If the IDE changes but the program uses the same compiler, must its language change?

**Worked reasoning:** No. The editor environment and the translation implementation are different components.

## 29. Coding prompts and live syntax feedback (5.2)

Context-sensitive prompts suggest names, members or arguments relevant to the cursor location. Dynamic syntax checks flag suspected grammatical problems while editing. Suggestions save typing and feedback shortens the correction cycle, but a plausible completion can still be the wrong operation.

**Apply:** Does a prompt that offers subtract prove subtraction matches the specification?

**Worked reasoning:** No. The programmer must choose behaviour from the requirements and test it.

## 30. Presentation supports human inspection (5.2)

Prettyprinting applies consistent layout and indentation to make structure readable. Expanding and collapsing code blocks hides or reveals sections to manage visual complexity without deleting them. Neither feature proves correctness. In indentation-sensitive languages, the intended block structure must still be preserved.

**Apply:** Does collapsing a function prevent it running?

**Worked reasoning:** No. It changes the editor view, not the program’s execution semantics.

## 31. Breakpoints pause at useful places (5.2)

A breakpoint asks the debugger to pause at a selected source location when execution reaches it. The developer can inspect the current state before continuing. A conditional breakpoint pauses only when an associated condition holds, if supported. A breakpoint is not a line of output and does not repair a bug automatically.

**Apply:** Why place a breakpoint just before total is updated?

**Worked reasoning:** It reveals the incoming values and allows the update to be stepped through, testing the current hypothesis.

## 32. Single-step and observe state (5.2)

Single stepping advances execution in controlled small steps so changes can be related to statements. A variables view shows current values; a watched expression evaluates selected state, such as price * quantity. The exact meaning of step-into and step-over depends on the debugger’s controls.

**Apply:** At price=7 and quantity=3, what should a watch of price*quantity show?

**Worked reasoning:** 21. Compare this expected value with total after the suspect statement.

## 33. Report windows preserve evidence (5.2)

A report or output window displays build messages, diagnostics or execution output. Record the relevant message and source location instead of repeatedly changing random lines. A syntax warning may be a symptom of an earlier missing delimiter. Diagnose the cause, correct it and rerun suitable tests.

**Apply:** Why should “it now runs” not be the only post-fix check?

**Worked reasoning:** Running is weaker than meeting the specification. Recheck the original failing case and other important cases for regressions.

## 34. Worked debugging session (5.2)

Specification: cost is unit price times quantity. Source sets total = price + quantity. For price=7, quantity=3, a breakpoint before assignment shows 7 and 3. Single stepping gives total=10; a watch of price*quantity gives 21. Change + to *, then rerun ordinary and zero-quantity cases.

**Apply:** Why was a syntax checker unable to settle this defect?

**Worked reasoning:** Addition is grammatically valid. The failure is a mismatch between program behaviour and the required calculation.

## 35. Practical synthesis and limitations (5.2)

Model memory requests, interleaved jobs, compression, backup and translation costs in five Python labs. Each lab states its inputs, outputs and limitations. Standard-library reuse is real; the OS and translator simulations do not implement a kernel, file-system repair tool or general-purpose compiler.

**Apply:** Which evidence supports a claim that the compression function preserves input?

**Worked reasoning:** A decompression round trip equal to the original bytes, tested on empty, repeated and less repetitive data. Ratio alone is insufficient.

## 36. Explain, apply, evaluate (5.2)

Exit challenge: a developer builds a Java kiosk application using a shared library and debugs an incorrect receipt total. Explain OS responsibilities, select a protective maintenance action, trace the translation route, and use debugger evidence to locate the faulty expression. Link every claimed benefit to this scenario.

**Apply:** What remains true even if every test supplied here passes?

**Worked reasoning:** The tests cover selected cases, not every possible behaviour. Models have assumptions, real systems vary and tests cannot establish universal correctness.

## Two extended worked examples

### 5.1: From a request to a safe service
A receipt process needs 4 units in a model with 24 total, 6 reserved and 10 allocated. Free = 24 - 6 - 10 = 8, so the request fits; the remaining 4 are recorded as free. A second request of 5 fails until an allocation is released. This arithmetic model does not model fragmentation or virtual memory. When the receipt is saved, file services find the directory and maintain metadata; security checks the account’s write permission; hardware services pass storage requests to the appropriate driver. CPU time and memory are needed even though the final file is persistent.

A capacity report shows 80 units of video, 15 of reports and 5 of configuration. Video is 80% of 100 units. That tells us where to investigate, not that every video may safely be deleted. Backup must protect required data before maintenance. Moving fragments together does not alter the sum of file lengths. Copying a backup to the same physical device does not protect against loss of that device.

### 5.2: Translation cost is a model, not a benchmark
Suppose a build takes 12 time units, a native run takes 2 and an interpreted run takes 5. For n runs the totals are 12 + 2n and 5n. They are equal at n = 4; for n = 5 the totals are 22 and 25. This supports an argument about repeated unchanged work under these assumptions, not a universal claim about all languages. Real timings depend on optimisation, runtime warm-up, workload and target. A change to source requires the build to be repeated.

The executable can still contain a wrong formula. Break before the update, inspect price=7 and quantity=3, single-step total=price+quantity and observe 10. A watch of price*quantity shows the expected 21. Correct the expression, rerun this case and test quantity=0 (expected 0). The report window may show test failures; its existence does not itself locate the defect.

## Retrieval without notes
1. Connect each of five OS responsibilities to the receipt example.
2. Distinguish analysis, repair, formatting, defragmentation, checking for viruses, compression and backup.
3. Give two reuse benefits and two dependency risks of a library/DLL.
4. Compare assembler, compiler and interpreter by input, operation and result.
5. Draw the Java route and explain a compatible runtime.
6. Explain the evidence from prompts, syntax checks, prettyprint, folding, breakpoints, stepping, variables, expressions and report windows.

[Official scope, 5.1–5.2](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) · [Official past-paper listing](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/). These explanations and questions are original; consult official materials for authoritative assessment requirements.
