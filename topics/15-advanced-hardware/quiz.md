# Topic 15 — Twenty formative checks

Original questions, not Cambridge past-paper items. Ask for mechanisms/working, not just labels. One point per check is a local diagnostic convention, not an examination mark scheme. Complete before viewing the public answer section.

1. Name two typical instruction-set differences between RISC and CISC.

2. Why can general-purpose registers reduce memory traffic?

3. For four independent instructions and three equal stages, give ideal cycles and one assumption.

4. Distinguish latency from throughput in that pipeline.

5. Why is saving only PC generally inadequate for an interrupt?

6. Give the instruction/data stream counts for all four Flynn classes.

7. Are independent copies of the same program necessarily SIMD?

8. Give two reasons thousands of workers may not scale linearly.

9. Distinguish host, guest and hypervisor.

10. Give a VM benefit and a linked limitation for an OS trial.

11. Write half-adder equations and outputs for input11.

12. Give full-adder equations using P=A XOR B and evaluate111.

13. For an active-high NOR SR latch, state00,10,01,11.

14. Why must an SR state table include current state?

15. Starting Q=1, apply JK=11 on two active edges, then no edge.

16. Simplify AB+A¬B and name a rule.

17. Transform ¬(A+B) and give a counterexample to ¬A+¬B.

18. State three-variable K-map column order and why it matters.

19. Can K-map groups overlap, wrap, be diagonal or include zeros?

20. Simplify minterms0,2,8,10 on a four-variable Gray map and explain the benefit.

## Feedback — remove from closed handouts

1. RISC commonly uses regular formats and load/store register arithmetic; CISC commonly offers more complex/varied instructions and addressing modes. Qualify as tendencies.

2. Operands/intermediate values can stay local across operations instead of being repeatedly transferred to/from RAM.

3. 6; assume no stalls/resource conflicts/branch changes and equal stage durations.

4. One instruction crosses three stages; after filling, ideal completion rate is one per cycle.

5. Status and registers changed by the handler must also be preserved to resume correctly. Entry rules and latency depend on the design.

6. SISD single/single; SIMD single/multiple; MISD multiple/single; MIMD multiple/multiple.

7. No. Independently controlled instruction streams can be MIMD; shared source text is not shared control.

8. Any two: serial portions, communication, synchronisation, imbalance, memory/interconnect contention.

9. Host supplies physical resources; guest runs against virtual hardware; hypervisor manages guest access to host resources.

10. A separate guest/snapshot supports reversible experiments; host/resource failures still matter and snapshots need independent backup.

11. Sum=A XOR B, carry=AB; sum0/carry1. OR would give the wrong low bit.

12. Sum=P XOR C; carry=AB+PC; input111 gives sum1/carry1.

13. Hold,set,reset,forbidden respectively.11 drives both outputs0 and release may be indeterminate.

14. Hold can preserve either0 or1; control inputs alone do not determine next output.

15. Q0, then1, then holds1. The clock event and current state are essential.

16. A(B+¬B)=A; distributivity, complement and identity.

17. ¬A¬B. At A0/B1, original0 but wrong expression1.

18. BC=00,01,11,10; adjacent cells differ in one bit, exposing variable elimination.

19. Overlap/wrap allowed; diagonal-only adjacency and inclusion of zeros not allowed for these sum-of-products tasks.

20. The four corners group to ¬B¬D. K-maps make adjacency and eliminable variables visible, reducing algebraic trial.

For an incorrect response, add a counterexample or diagram and reattempt a related [post-class](post-class.md) task.
