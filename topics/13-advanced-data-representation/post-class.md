# Topic13 — Post-class consolidation

After L2 (25 minutes): finish lab1; design a repair-job type with one enum value, one set, one record and one typed pointer. Explain where a class with controlled operations would be preferable. Submit a diagram and two invalid examples.

After L3 (25 minutes): finish lab2 and draw both the old and rebuilt slot directory after insertion. Write an80-word recommendation for a growing event log versus a monthly key-ordered report. Include one drawback per choice.

After L4 (30 minutes): finish lab3. Trace keys18,25,32,39 through7 slots, then lookup46 and update25. Design a failing deletion example; explain the missing policy without implementing an unverified solution.

After L5 (25 minutes): finish lab4. Decode01100 1110, encode−6.5 in5+4 and normalise11100 0101. Prove preservation by calculating both values. Explain why zero must not loop through the nonzero rule.

After L6 (35 minutes): finish lab5 and the20 formative checks. Compare5-,6- and7-bit mantissas for exact1/10, with4-bit exponents throughout. Write an error table and explain the plateau from5 to6 bits. Then compare8+4 with6+6 for a12-bit budget, distinguishing capability from one observation.

Longer transfer challenge (optional,30 minutes): design a tool sensor archive. Specify a record schema and invariant, choose organisation and access separately, and justify a numeric format for measurements that may cover a large range. No real personal information. State what a fixed-format pointer, stale index or numerical range error could invalidate. Link each design decision to one test and one unresolved limitation.

---
## Feedback and expected anchors — teacher/public answers
- Type design: use an enum for a fixed priority, set-of-fault-code for distinct faults, record for a job grouping, pointer-to-Tool for a reference. Require a defined no-target policy. A class can make Issue/Return operations protect state rules; an object is an instance, not the class declaration itself.
- Inserting12 into4,18,25 yields4,12,18,25. Directory becomes{4:0,12:1,18:2,25:3}. Old25→2 now points at18; direct reads need an updated directory. Serial append log avoids sorted insertion cost; sequential report avoids sorting on every read. Neither is universally better.
- Random store final slots:0:39,4:18,5:25,6:32. Lookup46 checks4,5,6,0,1(empty), then absent. Updating25 keeps slot5. Clearing5 could prematurely terminate a lookup for32; use a tombstone/reinsert policy in a real deletion design.
- Floating anchors:01100 1110=(3/4)×(1/4)=3/16.−6.5=10011 0011.11100 0101→10000 0011, both−8. Zero has no different leading bits, so canonicalise directly.
-1/10 stores as13/128 with m5 and m6, signed error+1/640. With m7 it stores51/512, error−1/2560. Absolute error falls only at the latter step in this sample.8+4 offers finer significant precision;6+6 offers wider range.
- Transfer: accept justified alternatives, not unexplained labels. Require separate organisation/access, full keys in collision checks and explicit signed-fraction/exponent convention. No Python timing claim follows from the list model.

Assessment is a separate60-minute40-mark practice session. Public notes, answers, solutions and test cases must be removed from any closed handout. Reflect: identify the original mistaken assumption, the evidence that changed it and the next boundary test to try.
