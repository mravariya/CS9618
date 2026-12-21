# Topic 5 — Pre-class work

Original preparation, approximately15 minutes before each lesson pair. Use reading.md and the linked offline slides. Do not open teacher answers until a prediction is written. No downloads of utilities or changes to computer settings are needed.

## Before lessons1–2: OS services (reading1–13)
1. Draw application → OS → hardware and annotate two requests.
2. Predict free units after total24, reserved6, allocations10 and4. Would5 more fit?
3. Explain why a valid login need not permit deletion of a shared file.
4. Select a first investigative action for a nearly full drive; state one action not to perform casually.

## Before lessons3–4: maintenance/reuse to translators (reading14–25)
5. Contrast contents analysis with file-system repair.
6. Explain why compressing the only copy is not a backup.
7. Give one benefit and one risk of a shared library.
8. Predict whether a compiler must reject a syntactically valid but wrong formula.

## Before lessons5–6: Java/IDE/debugging (reading26–36)
9. Draw source → bytecode → runtime, distinguishing bytecode from native code.
10. Predict total=price+quantity for7 and3 when the requirement is multiplication.
11. Name the evidence a breakpoint and a watch would provide.
12. State one thing a syntax check or prettyprint cannot prove.

## Brief answer guide — reveal after attempting
1. Example: read a report through file services; send print data through OS/driver coordination. Hardware performs the operation; applications request services.
2. 24−6−10−4=4;5 does not fit in the count-only model.
3. Identity and permissions are different: authorisation can deny deletion.
4. Analyse capacity and preserve required data; do not format a drive just to tidy it.
5. One locates space usage; the other checks/attempts repair of structural inconsistencies, with no recovery guarantee.
6. Drive failure can remove both original and compressed copy on that drive. A separate recoverable copy and restore test are needed.
7. Reuse/shared fixes can save effort; incompatible/missing versions can break callers, so integration tests remain necessary.
8. No. It may compile and produce the wrong result; test against the specification.
9. Java compiler normally makes JVM bytecode; a compatible JVM interprets and/or compiles it for host execution.
10. Actual10, required21: a logic defect.
11. Pause at the suspect location, inspect incoming values and compare a watch of price*quantity with the observed total after stepping.
12. They cannot establish algorithmic correctness. Folding is a view change, not a run/stop control.

Bring one uncertain claim to class as a question with a predicted answer, rather than merely saying “I do not understand”.
