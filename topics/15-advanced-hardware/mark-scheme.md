# Topic 15 — Original marking guidance (40 marks)

Independent classroom guidance, not an official Cambridge mark scheme. Accept technically equivalent wording and correctly labelled alternative diagrams. Award each credit once; no negative marking. Do not require a brand-specific claim where the question asks typical design differences. Written reasoning/diagrams must be marked by a teacher; Python tests do not grade this assessment.

## Q1 [9]
a [4]: two developed comparisons,2 each: one valid typical difference1 and linked explanation1. Examples: RISC regular instruction formats versus more varied CISC formats, affecting decoding/stage organisation; load/store register arithmetic versus richer memory-operand/complex instructions, affecting number/type of operations needed; fewer/simple addressing modes versus richer modes, affecting decode/address work. Maximum2 for a list without explanation. Reject absolute faster/one-cycle/no-pipeline claims as the explanation.
b [3]:8 cycles1; n+k−1=6+3−1 or correct timeline1; steady ideal throughput one completed instruction/cycle after fill but each instruction still spans three cycles/stages1. No speed measurement is implied.
c [2]: accumulator/relevant changed registers must be preserved1; status/flags and a consistent resumable context as well as the return location are needed1. Accept explanation of a lost partial result and restoring the saved state. Merely “save PC” earns no credit here.

## Q2 [9]
a [3]: SIMD single control/multiple data1; MIMD independent instruction streams/multiple data1; conceptual MISD multiple instruction streams/single shared data stream1. Require the stream justification with each label; no automatic equivalence of same program text and SIMD.
b [2]: any two explained factors,1 each: serial work remains; communication/boundary exchange overhead; synchronisation waits; uneven distribution/slowest worker; resource contention. Do not credit two restatements of the same factor.
c [4]: hypervisor manages guest access to physical host resources/presents virtual interfaces1; scenario benefit such as separate guest/snapshot supports reversible tests1; limitation such as contention, special-device mismatch, overhead or host failure affecting guests1; [accept,reject,accept], free500 MiB1. Reserve leaves9000, then3000, reject4000, accept2500. Snapshot alone is not an independent backup; do not credit absolute isolation claims.

## Q3 [6]
a [2]: Sum=A XOR B1; Carry=AB1.
b [2]: HA1(A,B) produces P and C1; HA2(P,Cin) produces Sum and C2, correctly connected1; OR(C1,C2) gives Carry-out, all outputs labelled1. Accept equivalent gate-level circuit. Directly joining outputs is not an OR gate.
c [2]: Sum0/Carry1, both correct1; arithmetic check 2×1+0=1+0+1=2 (or binary10), showing meaning of the pair1.

## Q4 [8]
a [2]: two NOR gates with S on the gate producing Qbar and R on the gate producing Q1; each output cross-coupled into the other gate, with Q/Qbar labels1. Equations Q=¬(R+Qbar), Qbar=¬(S+Q) make wiring clear; a drawing is requested, so equations alone receive at most1.
b [2]: states1,1,0 all correct1;11 drives both NOR outputs0 (not complementary) and release can be indeterminate/unsafe1. “Toggles” is wrong for this SR latch.
c [2]:00→Q and01→0 both1;10→1 and11→¬Q both1. Equivalent eight-row current/next-state table accepted.
d [2]: states1,0,1 all correct1; holds between edges, changing once per active edge in the ideal model1. Do not accept continuous toggling throughout an active level for this question.

## Q5 [8]
a [2]: ¬A+¬(B+C)1; final ¬A+¬B¬C1.
b [2]: factor A(B+¬B)+BC1; complement/identity gives A+BC, naming relevant law(s)1. Valid alternative derivations accepted.
c [4]: axes A0,1 and BC00,01,11,10 with rows[0,1,1,0] and[1,1,1,1]1; valid four-cell groups m1,m3,m5,m7 and m4,m5,m7,m6, overlap allowed1; result A+C1; benefit: Gray adjacency reveals changing/eliminable variables or makes systematic visual simplification easier than trial algebra1. Binary-order map without a consistent adjacency correction loses coordinate/group credit. Do not credit a group that includes a zero.

## Total and response plan
Q1 9 + Q2 9 + Q3 6 + Q4 8 + Q5 8 =40. Report section strengths separately: processor/parallel/VM reasoning versus logic/state/algebra. This local mark total has no official Cambridge grade boundary. For reteaching, link errors to [instructor guidance](instructor.md) and [post-class corrections](post-class.md). Invite a fresh diagram/counterexample before showing a reference answer.
