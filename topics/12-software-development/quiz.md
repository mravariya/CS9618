# Topic 12 — 20 formative checks

Original low-stakes questions; use across the six lessons. No Cambridge grade prediction. Explain a reason, not just a label.

1. A workshop says “make group quotes reliable”. Give one measurable replacement.

2. Match an agreed input domain, a module chart and a failed test log to stages.

3. A reporting rule is stable and requires formal sign-off. Give a waterfall advantage and drawback.

4. Why might an uncertain booking display benefit from iteration?

5. Why does RAD need available users?

6. What does a structure chart show that a single routine listing may hide?

7. Name the data passed to Charge and its returned result, including types/units.

8. Count=0 arrives at MakeQuote. Which routine must not be called?

9. Why can pay have different effects in AVAILABLE and HELD?

10. Trace hold, hold, expire from AVAILABLE, including initial state.

11. Classify a missing colon, Count+750 and division by zero during execution.

12. Why should [] and [0] have different mean results?

13. Distinguish dry run and walkthrough.

14. Why can input 0 support both black-box and white-box reasoning?

15. A stub returns 123 for three seats. What does a successful quote test not prove?

16. Who/what distinguishes alpha, beta and acceptance in this workshop?

17. Name two strategy contents and four concrete case fields.

18. Give a normal case, both valid extremes and just-outside cases for 1–12.

19. Classify fixing rejection of 12, coping with a platform format change, and adding member pricing.

20. What regression property should enhanced_charge retain for old callers?

---
## Teacher feedback — remove from closed handouts

1. For an exact integer count 1–12, charge 750 minor units each; counts outside the domain reject. Use a specific input/outcome as evidence.

2. Analysis, design and testing respectively; artefacts may be refined later.

3. Clear staged approval/milestones help; misunderstood requirements may be discovered late and cause rework.

4. Users can react to an early working version, informing the next cycle; control scope and repeated rework.

5. Frequent prototype review and prompt decisions are central; absent users undermine rapid feedback.

6. Hierarchical decomposition and module interfaces; it is not a full flow of control.

7. Count INTEGER in 1–12 in; Total INTEGER minor units out.

8. Charge, because its valid-count precondition has not been met.

9. The current state is part of the transition rule; pay only confirms a held booking.

10. AVAILABLE, HELD, HELD, AVAILABLE.

11. Syntax; logic when multiplication was required; run-time failure. State the underlying causes too.

12. No observations has no mean (None); a single zero observation has mean 0.0.

13. Manual tracing of values for chosen data versus stepwise human review/explanation, possibly using a trace.

14. It is outside the specified domain and exercises an internal rejection branch; the reason determines perspective.

15. It does not prove the real Charge tariff; replace the stub for an integration check.

16. Developer organisation in controlled testing; representative external pre-release users; customer against agreed acceptance criteria.

17. Strategy: risk/scope, methods, roles, environment or exit criteria. Case: requirement, input, independent expected result, actual result/verdict/version.

18. 6→4500; 1→750 and 12→9000; 0/13 reject. State validity rather than using “boundary” ambiguously.

19. Corrective, adaptive, perfective respectively, given the stated baseline.

20. For every valid count with omitted/False membership, the result equals charge(count); invalid counts must still reject.
