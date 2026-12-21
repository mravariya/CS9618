# Topic 5 — Teacher marking guidance (separate from student paper)

Original independent guidance for assessment.md, /40. Do not bundle this file with the student handout. This is not an official Cambridge mark scheme or a grade boundary. Accept technically sound equivalent wording. Award each listed point once; do not double-credit the same mechanism. Where explanation is required a term alone earns no explanation point. Mark positively: an irrelevant extra sentence need not cancel a correct point unless it directly contradicts it.

## 1. Museum terminal /8
(a)/1: OS coordinates shared printer/resource access or supplies managed services so applications do not conflict over direct device control. A scenario-linked reason, not simply “needed to run”.

(b)/5, one per distinct applied responsibility:
- Memory: allocate/track/protect working RAM for guide/search or reclaim it when a process ends.
- Files: locate/open/read the guide, organise its persistent name/path/metadata or save output through controlled file operations.
- Security: check account permission so visitor may read but not overwrite the guide. Mere mention of a password without access control is insufficient here.
- Processes: assign processor time/preserve execution state so runnable applications make progress; do not require simultaneous multicore execution.
- Hardware: coordinate printer/device input-output through a suitable driver/queue/interface, handling shared requests.
A justified overlap is acceptable only with genuinely different mechanisms; do not count one generic “manages data” statement five times.

(c)/2: free=30−8−12=10 /1; reject request11 because it exceeds10 /1. Apply consistent follow-through for a single arithmetic slip if the acceptance decision follows the learner's computed free value and comparison is explicit; do not award the calculation point for a wrong value. A bare correct reject without working can earn only the decision point.

## 2. Maintenance /8
(a)/2: contents analysis reports where space is used (sizes/folders/categories) /1; file-system checking/repair investigates structural inconsistencies and may try to correct them /1. Physical failed hardware is not guaranteed repairable by software.
(b)/1: formatting prepares file-system organisation and can make needed files inaccessible; not a harmless cleanup/first diagnostic step. Credit risk linked to needed records.
(c)/1: updated detection information improves recognition of newly identified malicious patterns, while detection remains incomplete. Do not credit “guarantees no viruses”.
(d)/2: reorganise scattered HDD file placement to reduce relevant head movement/access cost /1; the same logical contents/byte count remain, unlike compression /1. Do not transfer the advice into routine manual SSD defragmentation.
(e)/2: compression seeks a more compact encoding, whereas backup is an additional recoverable copy /1; only copy/same-drive failure can lose the archive too, so this does not provide adequate recovery from that failure /1. Separate backup/restore verification is a suitable elaboration, not a third mark.
Safety feedback: before changes preserve important data, verify recovery, confirm target and authorisation. This paper does not authorise real maintenance.

## 3. Libraries /5
(a)/2: any two distinct explained benefits, e.g. reduced implementation time by calling existing routines; reduced routine-level testing effort from established code; use of specialist/maintained functionality; consistent reuse across components. Do not award “saves time” and “faster to write” separately. Do not accept elimination of all tests.
(b)/2: shared dynamic implementation may reduce duplicated code/storage/memory in suitable systems or allow a compatible shared fix /1; missing/incompatible version/interface/behaviour can break dependent applications /1. Benefits are conditional, not guarantees for every deployment.
(c)/1: caller may supply unsuitable arguments, depend on wrong behaviour or interact incorrectly with other components/version, so end-to-end behaviour still needs tests against the application's requirements.

## 4. Translation /9
(a)/2: assembly/symbolic low-level source for an instruction set /1; machine-code representation for the target /1. “Code into code” is insufficient.
(b)/3: compiler translates ahead of execution into target code (traditionally followed by linking/building executable) /1; interpreter performs execution through its environment, translating/handling source or intermediate work at runtime /1; once built, repeated unchanged native runs avoid repeating the whole source translation, at the cost of a build step and target-specific deployment, whereas interpreted execution needs its runtime and may repeat overhead /1. Do not require the false absolute “every interpreter reads exactly one physical line”. Do not accept “all compiled code is always faster”.
(c)/2: interactive evaluation offers rapid small-expression trials/immediate feedback for exploration /1; relevant drawback such as runtime requirement or repeated execution overhead /1. Do not award “easy” alone. Other justified workflow-specific drawbacks are acceptable.
(d)/2: Java source compiled to intermediate JVM bytecode /1; compatible JVM executes it, potentially interpreting and JIT-compiling, so bytecode is not normally the host's native instruction set /1. The answer need not claim every JVM uses the same strategy. Do not award a portability guarantee without a compatible runtime/dependencies.

## 5. IDE /8
(a)/2: context-sensitive prompt suggests relevant names/members/parameters at editing location /1; dynamic syntax checking flags suspected grammatical errors while editing /1. Neither establishes correct algorithm. In this scenario addition itself may be valid syntax.
(b)/2: prettyprint improves consistent readable layout/indentation /1; folding hides/reveals editor blocks to manage visual complexity without disabling their execution /1. Do not credit deleting hidden source as folding.
(c)/4, grouped evidence points:
1. Set breakpoint before suspect update and inspect incoming price7/quantity3 /1.
2. Single-step assignment and observe total10 /1.
3. Watch price*quantity to compare expected21 with actual10, using report/output or diagnostic/test evidence to record the mismatch /1.
4. Correct operation to multiplication, rerun original case plus a suitable boundary/regression case (e.g. quantity0 expects0), checking output/report against expected behaviour /1.
Equivalent ordered plans with all the same evidence earn full credit. Naming controls without what is observed earns no grouped point. If evidence is partly correct within a group, give targeted feedback but not half marks. Syntax errors/report diagnostics alone do not explain this logic defect.

## 6. Model evaluation /2
(a)/1: specific missing feature such as address-space layout/protection, allocation ownership/release, fragmentation, paging/virtual memory. “Not real” alone is insufficient.
(b)/1: finite tests cover selected cases/assumptions and can miss unseen inputs or incorrect specification/model assumptions; they cannot prove universal correctness or equivalence to a complete OS.

## Totals and feedback
Q1=8, Q2=8, Q3=5, Q4=9, Q5=8, Q6=2 ->40. Use per-question feedback, not unofficial grade boundaries. Separate missing terminology from missing mechanisms. Ask learners to correct one OS scenario and one translator/debugger explanation without this guidance open. Public answers make this unsuitable for an unmodified high-stakes take-home assessment.

[Official scope5.1–5.2](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) · [Official past-paper listing](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/)
