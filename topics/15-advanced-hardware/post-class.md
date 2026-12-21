# Topic 15 — Retrieval, application and correction

Original independent tasks, 35–50 minutes. Use no answers on first attempt. Draw complete labelled circuits on paper. Then run the labs and use the feedback to correct a reason, not only a final value.

1. Explain the roles of regular decoding and registers in a RISC pipeline, including one reason a stall may still occur.
2. Calculate ideal cycles for nine instructions and four equal stages, and compare with serial stage-cycles. Explain why this is not a benchmark.
3. Contrast interrupt request arrival with acceptance. Explain why “RISC always handles an interrupt faster” is not a valid general law.
4. Classify: one control adds a constant to eight elements; eight independently controlled workers process separate files; two different algorithms examine one shared stream. Give both stream counts.
5. A grid simulation uses thousands of workers. Explain two non-compute costs and one condition for correct combination of results.
6. In the strict RAM lab, host=12000 MiB, reserve=3000, requests=[6000,4000,2500]. Predict admissions and free memory. Give two omitted deployment factors.
7. Recommend a reversible OS test environment for a school; connect two benefits and one limitation to the scenario.
8. Derive the full-adder outputs for all eight rows, draw the two-half-adder circuit and check the arithmetic invariant.
9. Draw a cross-coupled active-high NOR SR latch. Starting Q=0 apply (S,R)=10,00,01,00. Explain why active11 is forbidden.
10. Starting Q=1 apply JK=11 on four active edges. Draw a clock-qualified master–slave block design or explain the next-state equation. State behaviour between edges.
11. Simplify ¬(A+B¬C) with De Morgan and show a truth-table check.
12. Map Y=1 at minterms 0,2,4,6 using A rows and BC Gray columns; group and draw the simplest circuit. Then group the four corners on a four-variable map and explain which variables remain.

## Feedback and self-correction
1. Regular boundaries/simple decoding help stage organisation; registers keep operands local. Dependencies, memory delay, structural conflicts or branches can still stall/redirect work.
2. 9+4−1=12 cycles; serial36; ideal speed-up3. Fill/drain, equal stage times, no hazards and no overhead are assumptions; no real hardware was measured.
3. A request can wait because of masks/current work. Acceptance preserves a resumable state and transfers control. Instruction complexity, pipeline and context rules are design-dependent; both styles can provide precise interrupts.
4. SIMD: single/multiple. MIMD: multiple/multiple. Conceptual MISD: multiple/single; uncommon and dependent on the stated organisation.
5. Boundary exchanges, synchronisation, imbalance or contention. Every item must be counted exactly once and the combination must preserve the intended result.
6. [True,False,True], remaining500 MiB. CPU scheduling, disk/devices and overhead variation are omitted. A rejected request is followed by the next request, not an early stop.
7. A system VM supports a separate guest and snapshots for reverting tests without replacing the main OS. Host failure/resource sharing remain; keep separate backups and verify special hardware requirements.
8. In 000..111 order: (sum,carry)=(0,0),(1,0),(1,0),(0,1),(1,0),(0,1),(0,1),(1,1). Two XOR sums, two AND carries, OR carries. Each row satisfies 2×carry+sum=A+B+C.
9. Q=1,1,0,0. Q=¬(R+Qbar), Qbar=¬(S+Q). With11 both outputs0; simultaneous release cannot promise a known state. No safe toggle claim.
10. Q=0,1,0,1. Qnext=J¬Q+¬KQ at the active edge; hold between edges. A transparent gate-only feedback sketch is not a complete edge-triggered circuit. See reading for master/slave enables and feedback from the slave.
11. ¬A·¬(B¬C)=¬A(¬B+C). Compare all eight rows; changing only the operation without complementing each operand is wrong.
12. All minterms have C=0, hence ¬C, implemented by NOT C. Four-variable corners in the stated Gray map are m0,m2,m8,m10: ¬B¬D. Edges wrap and A/C change inside the group.

## Correction log
Record: original claim → counterexample or missing assumption → corrected mechanism → a new test case. A passing program does not replace a labelled diagram or an explanation. Reattempt the related [quiz](quiz.md) checks a day later. Paper 3 is theory; Python is a supporting model.
