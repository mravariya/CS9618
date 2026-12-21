# Topic 5 — Twenty formative checks

Original retrieval/application checks in syllabus order (5.1 then5.2). Use1–6 after lesson1/2,7–13 after lesson3,14–17 after lessons4/5 and18–20 after lesson6. These are not official exam questions. Cover the answer section during the attempt; request a mechanism as well as a term.

## Student questions
1. A catalogue app and printing app share one printer. Explain why an OS is useful.

2. RAM24, reserved6, existing allocation10. Does a request for9 fit? Show working.

3. Jobs A3/B2, one tick per turn, all ready. Give the trace.

4. Distinguish a file path from a process working value.

5. An account logs in correctly but cannot overwrite a worksheet. Explain.

6. Why can a new printer need a driver but not a newly written editor?

7. A learner proposes formatting a full coursework drive. Give a safer first step and the formatter’s actual purpose.

8. Does a clean virus scan establish that no malicious software exists?

9. How does HDD defragmentation differ from compression?

10. A folder uses most space; another volume reports structural inconsistencies. Match utilities.

11. Why is a compressed archive on the only original drive not adequate protection against that drive failing?

12. State a library benefit and an integration obligation.

13. Give one DLL benefit and one deployment risk.

14. Which translator accepts assembly source? What does it produce?

15. Successful compilation, wrong total: explain.

16. Build12, native2/run, interpreted5/run. Compare five runs.

17. Draw the Java route and identify where interpretation may occur.

18. How do a context prompt and a live syntax checker help differently?

19. Do prettyprint or folded blocks prove correctness or stop hidden code running?

20. total=price+quantity gives10 for7 and3; required21. Describe debugger evidence.

## Teacher answers and feedback
1. It offers managed services and coordinates device access so applications need not independently conflict over hardware.

2. 24−6−10=8 free;9 does not fit in the stated count-only model.

3. A,B,A,B,A. B finishes tick4, A tick5.

4. A path locates a named persistent file; a working value belongs to current execution state and need not persist after the process ends.

5. Authentication established identity; authorisation still denies the write operation under its permissions.

6. The editor uses OS printing services while the driver handles device-specific communication.

7. Analyse usage and preserve important data first. Formatting prepares file-system organisation and may make existing files inaccessible; it is not ordinary cleanup.

8. No. Detection has coverage and update limits; a clean report is not a guarantee.

9. Defrag reorganises placement to reduce relevant access costs; compression changes encoding/byte count. Defrag does not logically shrink the file; do not generalise it to routine SSD maintenance.

10. Contents analyser identifies space usage; an appropriate disk checking/repair utility investigates file-system inconsistencies, without guaranteed recovery or physical-hardware repair.

11. Both copies can fail together. A separate recoverable backup and restore check are needed.

12. Reuse can save development/testing effort; callers must obey contracts, handle errors and test the integrated application.

13. Shared implementation may reduce duplication/ease shared updates; a missing or incompatible library can break callers.

14. An assembler translates symbolic assembly into machine-code representation for the target instruction set.

15. A logic error can be valid syntax and executable. Test behaviour against requirements; compilation is not a correctness proof.

16. Ahead-of-time model:12+2×5=22; interpreted:5×5=25. Result depends on these assumptions and is not a universal benchmark.

17. Java source → compiler → bytecode → compatible JVM → host execution. JVM may interpret bytecode and JIT-compile parts; bytecode is not normally native host code.

18. Prompt suggests relevant names/arguments; syntax check flags suspected grammatical problems during editing. Neither ensures the intended algorithm.

19. No. Layout and folded editor views aid human reading; folding alone does not change program execution.

20. Break before assignment; inspect price7 and quantity3; step and observe total10; watch price*quantity=21; use report/output diagnostics as evidence; correct to multiplication and rerun the case plus quantity0.

**Action:** classify each response as secure, partial or revisit. For partial/revisit, draw the mechanism and answer a changed-input version. No grade prediction is implied.
