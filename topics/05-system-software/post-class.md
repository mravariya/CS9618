# Topic 5 — Consolidation and transfer

Complete after lessons2,4 and6, approximately20 minutes per set. Original tasks; no real maintenance actions. Use the separate quiz and practicals for additional retrieval. Answers below are for self-check after an independent attempt.

## Set A — OS evidence
A1. A process has permission to read a report and sends it to a busy printer. Explain memory, file, security, process and hardware management, each with a different mechanism.
A2. A full HDD has both valuable records and scattered fragments. Recommend a safe investigation/protection sequence; distinguish capacity from placement.
A3. Modify Lab1 predictions to total20, reserved4, requests[9,8,2]. Give decisions and free units after each.

## Set B — Translation choices
B1. Contrast assembly translation with a high-level-language build. Explain why a native executable may need a different build for another target.
B2. In the toy language SET2; PRINT; BAD, predict both modes and explain why this is only a model.
B3. Build cost9, native3/run, interpreted6/run: compare1,3,5 runs and state the crossover. Avoid universal performance claims.

## Set C — Debugging, recovery and dependencies
C1. Write a debugger plan for a receipt showing total9 at price5/quantity4, required20. Include expected/actual values, break, step, variables, expression and report evidence, then regression tests.
C2. A shared library update changes the meaning of a routine without changing its name. Explain a possible failure and two safeguards.
C3. In Lab4 a dictionary snapshot survives deletion of a live entry. Why does that not demonstrate survival of a power failure or failed storage device?
C4. Explain why passing27 reference test methods is useful but not a general correctness proof.

## Worked feedback
A1. File services locate/read stored bytes; security checks the requested read; memory allocates/protects working storage; process management gives the program CPU time and preserves state; hardware services/driver coordinate queued printer output. Categories can interact; credit the distinct mechanisms, not five synonyms for “manages”.
A2. Analyse usage, identify required data, create and verify a separate recoverable backup before changes, then consider justified HDD placement maintenance. Defrag does not shrink files; formatting risks data and is not the first response. Do not transfer this advice into routine manual SSD defragmentation.
A3. Initially16 free; accept9 ->7; reject8 ->7; accept2 ->5. Decisions[True,False,True], free5.
B1. Assembler accepts symbolic low-level source for an instruction set; compiler accepts high-level source and produces target code. Target instruction set/platform requirements can differ; a native binary is not automatically portable.
B2. Interpret outputs[2] then line3 error; build outputs[] with line3 error. Both are Python models over three toy statements, not native code generation or a general interpreter implementation.
B3. One run:12 vs6; three:18 vs18; five:24 vs30. Equality at3 under these assumptions. Changes/rebuilds, optimisations and runtime behaviour can alter the comparison.
C1. Break before the update, inspect price5/quantity4, step to actual9, watch multiplication20, capture report/test evidence, change the operation as required, rerun this case and quantity0 plus another ordinary case. Syntax checking alone does not know the intended formula.
C2. Caller may get a wrong result despite the routine still existing. Pin/manage compatible versions and test integration against expected behaviour before deployment; documented stable contracts also help. Do not claim any safeguard eliminates every risk.
C3. All model state is in one process's memory; no durable or off-device copy is created. Immutable bytes permit a shallow dict copy here; nested mutable data would need different treatment.
C4. They check selected predictions and boundary/error cases; unseen inputs, incorrect assumptions and real-world conditions remain. State the assumptions alongside results.

## Next learning target
Rewrite one weak answer as claim → mechanism → scenario evidence → limitation. Keep an error log distinguishing a missing term, incorrect mechanism and untested assumption.
