# Topic 12 — Design, test, improve

Original student reading. 9618 2027–2029 version 3; AS Paper 2. Read in order 12.1 → 12.2 → 12.3. Python is an executable model, not a substitute for Paper 2 pseudocode. [Official scope and resources](resources.md).

## 1. 12.1 — From a request to evidence

A community workshop needs seat quotations and a booking-status display. “Make it easy” is not testable. Agree observable behaviour before choosing code.

Ask who uses the result, what must be rejected and how success will be observed. A requirement describes the needed outcome, not a particular implementation. R1 will mean strict integer counts 1–12 inclusive; R2 will mean 750 minor units per seat. Use synthetic bookings only.

**Self-explanation:** Rewrite “handle groups correctly” as a requirement.

## 2. 12.1 — Stages leave different evidence

Analysis: agreed requirements. Design: module interfaces, algorithms and data. Coding: implementation. Testing: expected/actual evidence. Maintenance: controlled changes after use.

These are related activities, not isolated job titles. Discovering that “12” was meant to include the organiser may send work back to analysis. A test plan should start from requirements during design, not be invented from the finished program’s output. Retain decisions and their reasons so later changes can be evaluated.

**Self-explanation:** Where does an agreed rejection rule belong?

## 3. 12.1 — Waterfall: planned handovers

A largely staged sequence uses agreed deliverables before moving onward. Stable requirements and formal sign-off can suit it; late requirement changes can require costly rework.

Waterfall is not a claim that feedback never occurs. It emphasises planned phases and handovers. Its clear milestones support budgeting and documentation, but users may not see working software until late. Justification must name a feature of the problem rather than treating one model as universally best.

**Self-explanation:** Would fixed statutory report fields favour this model? Explain a condition.

## 4. 12.1 — Iterative: learn from versions

Produce an initial usable version, collect feedback, revise requirements/design/code/tests, and repeat. Early feedback reduces misunderstanding, but scope and repeated rework need control.

An iteration revisits work using evidence. It is not simply running the same program again, and it need not mean abandoning documentation. Give each cycle a goal, acceptance criteria and a review point. Preserve a working baseline so experimental changes do not silently replace the last agreed behaviour.

**Self-explanation:** Users cannot yet agree the booking display. Why iterate?

## 5. 12.1 — RAD: rapid prototypes with users

Rapid application development uses close user involvement, prototypes, reusable components and short time boxes. It can accelerate a small interface-led system; unavailable users or unsuitable components are risks.

A prototype demonstrates ideas; it is not automatically production-quality software. RAD needs people able to make prompt decisions and skills to integrate reused parts. Compare the speed of learning with limitations in architecture, scale and assurance. Explain why a small workshop display differs from a tightly controlled safety system.

**Self-explanation:** The only user is unavailable for six weeks. What is the RAD risk?

## 6. 12.1 — Choose, then justify trade-offs

For the workshop, trial a small quotation screen with staff before expanding. Record the scope of each cycle and test criteria. A life cycle organises risk, communication and evidence; it does not guarantee correctness.

Evaluate waterfall, iterative and RAD against requirement stability, user access, time, reuse, scale and consequences of failure. Several justified choices may be defensible. Never award marks just for naming a fashionable method. Link a drawback to a mitigation that can actually be applied in the stated context.

**Self-explanation:** Name one reason for the choice and one control for its drawback.

## 7. 12.2 — Structure chart: hierarchy, not flow

Decompose MakeQuote into ReadCount, ValidCount, Charge and DisplayQuote. Lines show subordinate module relationships; they do not show every decision or execution path.

A structure chart helps divide a problem into manageable responsibilities and communicate interfaces. Put the coordinating module above its submodules. Avoid one box per statement and avoid modules named vaguely such as DoStuff. Check that every responsibility in the requirements appears somewhere in the decomposition.

**Self-explanation:** Does placing Charge left of DisplayQuote prove execution order?

## 8. 12.2 — Draw the information crossing a boundary

ReadCount returns Count to MakeQuote. MakeQuote passes Count to ValidCount and receives Valid. For a valid count it passes Count to Charge, receives Total, then passes Count and Total to DisplayQuote.

Use named arrows for data passed, with direction and a legend. A Boolean validity signal is control information because it influences a decision; Count and Total are data. If using distinct data/control-couple symbols, explain the convention. Parameter names and types must match the routine headers used in the equivalent algorithm.

### Our structure-chart interface list

```text
MakeQuote (coordinator)
  ReadCount: returns Count upwards
  ValidCount: receives Count; returns Valid upwards
  Charge: receives Count; returns Total upwards
  DisplayQuote: receives Count and Total; no return
```

This textual hierarchy uses named directions instead of a silent arrow convention. The deck supplies a graphical layout. Count/Total are data; Valid carries control information.

**Self-explanation:** What is missing if a chart shows Charge but no Count?

## 9. 12.2 — Specify small routine contracts

ValidCount(Count: INTEGER) returns BOOLEAN. Charge(Count: INTEGER) returns INTEGER minor units and requires 1–12. DisplayQuote takes Count and Total; it displays output and returns no value.

A contract identifies inputs, outputs, valid domains and side effects. An algorithm can assume a precondition only if its caller establishes it. The Python teaching functions defensively reject invalid types as well as values. Python bool is a subclass of int, so the reference checks exact type deliberately; this is an implementation detail, not new exam syntax.

**Self-explanation:** Why is integer Total preferable here?

## 10. 12.2 — Translate hierarchy into calls

MakeQuote obtains Count, uses ValidCount, and calls Charge and DisplayQuote only on the valid branch. Invalid input produces a clear error instead of a charge.

Write procedure/function headers first, then the coordinator’s selection. Every chart box should correspond to a responsibility in the pseudocode, and every parameter crossing an interface should be visible in a call or return. The chart does not replace details such as validation branches, repetition and output messages.

### Equivalent coordinator and price routine

```text
PROCEDURE MakeQuote()
   DECLARE Count, Total : INTEGER
   Count ← ReadCount()
   IF ValidCount(Count) THEN
      Total ← Charge(Count)
      CALL DisplayQuote(Count, Total)
   ELSE
      OUTPUT "Invalid count"
   ENDIF
ENDPROCEDURE

FUNCTION Charge(Count : INTEGER) RETURNS INTEGER
   // Precondition: 1 <= Count <= 12
   RETURN Count * 750
ENDFUNCTION
```

ReadCount returns an integer, ValidCount returns whether 1 <= Count <= 12, and DisplayQuote displays its two arguments. These are our own defined routines, not assumed library functions. For a textual interface, specify conversion/rejection separately.

**Self-explanation:** Where must the validation decision occur?

## 11. 12.2 — Trace the equivalent algorithm

For Count = 4, ValidCount returns TRUE; Charge returns 4 × 750 = 3000; DisplayQuote receives 4 and 3000. For Count = 0, Charge must not be called.

Make a trace table with module, argument, result and next action. Do not put the function’s name into a result cell when a value is required. Compare the trace with both the structure chart and the requirements: consistency of representations is valuable evidence, but two equally wrong representations still fail the requirement.

**Self-explanation:** Which trace tests the rejection path?

## 12. 12.2 — Design review before implementation

Ask: Are responsibilities complete? Do inputs and returns match? Is invalid data stopped? Are units defined? Can a module be checked independently?

Reviewing the design can expose omissions before code makes them expensive. A short routine with a clear purpose is easier to test and maintain. Do not assume decomposition alone proves correctness: errors can exist inside a module and in interactions between modules. Keep the interface specification beside the chart.

**Self-explanation:** A routine returns pounds but the caller expects minor units. What kind of design fault is this?

## 13. 12.2 — State captures what can happen next

One booking starts AVAILABLE. Holding it makes it HELD; paying a held booking makes it CONFIRMED. The same pay event in AVAILABLE does not confirm anything.

A state-transition diagram documents behaviour that depends on history. Nodes represent states, arrows represent changes labelled by triggering events and, where needed, conditions or actions. It is not a structure chart: a state is a condition of one system, not a subroutine. Make the initial state explicit.

**Self-explanation:** Why is event name alone insufficient to predict the outcome?

## 14. 12.2 — Read the labelled transitions

AVAILABLE —hold→ HELD —pay→ CONFIRMED. HELD —cancel or expire→ AVAILABLE. CONFIRMED —cancel→ AVAILABLE. This classroom model releases a booking; it models no money or refunds.

A diagram is incomplete unless unshown events have a stated meaning. Here every known but disallowed event leaves the state unchanged; unknown event/state names are invalid. A real booking system would require more rules for time, payment and refunds. Do not infer those from this small model.

**Self-explanation:** What follows hold, expire from AVAILABLE?

## 15. 12.2 — Build a transition table

Rows are current states; columns are hold, pay, cancel, expire. Fill five changing transitions and seven self-transitions. A table makes omissions easier to see.

Work from the diagram rather than guessing from ordinary language. AVAILABLE has three self-transitions; HELD has one; CONFIRMED has three. Together with five changing transitions there are twelve state/event pairs. The separate invalid-name rule is outside this table’s known domain.

| Current state | hold | pay | cancel | expire |
|---|---|---|---|---|
| AVAILABLE | HELD | AVAILABLE | AVAILABLE | AVAILABLE |
| HELD | HELD | CONFIRMED | AVAILABLE | AVAILABLE |
| CONFIRMED | CONFIRMED | CONFIRMED | AVAILABLE | CONFIRMED |

Initial state is AVAILABLE. Known disallowed events retain state; unknown names are errors.

**Self-explanation:** What is CONFIRMED with expire?

## 16. 12.2 — Trace history, not just final state

Start AVAILABLE; hold, pay, cancel produces AVAILABLE, HELD, CONFIRMED, AVAILABLE. Record the initial state plus one state per event.

A final state can conceal a missing intermediate transition. Compare the whole history when testing a sequence. Include disallowed events such as pay before hold and repeated hold; these expose assumptions that a happy-path sequence may miss. Tests for individual transitions and tests for sequences answer different questions.

**Self-explanation:** How many history entries for three events?

## 17. 12.2 — State model to algorithm

Store CurrentState. For each event, choose the matching transition for CurrentState; if no permitted transition exists for a known event, retain it. Record the new state.

Nested selection or a transition table can both implement the model. Keep state and event separate. In Paper 2, write an explicit algorithm rather than relying on a Python dictionary method that has not been supplied. Lab 3 uses a dictionary as a convenient implementation, not as required examination notation.

**Self-explanation:** What fault results from always mapping pay to CONFIRMED?

## 18. 12.2 — Two views of the same system

The structure chart shows what routines collaborate. The state diagram shows how booking condition changes after events. Neither tells the whole story on its own.

Use the chart to find interfaces needing integration checks and the state model to derive transition and sequence tests. Models can disagree; resolve the conflict against requirements before coding. Design is a tool for reasoning, not decoration added after the implementation.

**Self-explanation:** Which design view helps test pay-before-hold?

## 19. 12.3 — Prevent faults and classify symptoms

Clear contracts, meaningful names, indentation, modular review and test planning reduce faults. Syntax violates language grammar; logic implements the wrong rule; run-time failure occurs during execution.

Distinguish fault from symptom. A program may run successfully and still return a wrong amount, which is a logic error. A division by zero at execution is a run-time error; an omitted empty-input check can be the underlying design/logic fault. In answers identify the observed category and explain the cause without treating categories as interchangeable.

**Self-explanation:** A missing colon in Python is which fault?

## 20. 12.3 — Locate and correct faults

Wrong: Total ← Count + 750. It executes but four seats become 754 instead of 3000. Replace addition with multiplication; retain the failing case as a regression test.

Reproduce the symptom, minimise the case, predict the expected value independently, inspect the relevant expression, correct it and rerun tests. Changing an expected result to match a wrong implementation hides the fault. A fix is not complete until evidence shows the original failure is resolved without damaging other behaviour.

**Self-explanation:** What correction is required, and why is this not syntax?

## 21. 12.3 — Run-time failure: the empty mean

sum(waits)/len(waits) divides by zero for an empty list. Requirement: no observations means no mean, represented by None in Python. Zero is a valid mean for [0], not for absence of data.

The routine accepts non-negative exact integer waits. Validate before calculating. For [2,4,9] the total is 15 and count is 3, giving 5.0. Replacing len(waits) with len(waits)-1 is a logic fault for many lists and a run-time failure for a singleton. Use tests that expose both symptoms.

**Self-explanation:** Which two inputs distinguish zero from no data?

## 22. 12.3 — Dry run and walkthrough

A dry run manually traces chosen input through an algorithm. A walkthrough has people review/explain the algorithm step by step to uncover omissions or misunderstandings. Neither requires executing the finished program.

Use a trace table recording updates rather than skipping directly to the answer. A walkthrough can inspect a dry-run trace, but group review and manual tracing are not synonyms. Have the author explain the intended contract while another learner challenges a boundary assumption. Record faults found and the resulting amendments.

**Self-explanation:** For [2,4,9], what total and divisor should a dry run show?

## 23. 12.3 — Black-box and white-box perspectives

Black-box cases come from the interface and requirements without relying on internal code. White-box cases use structure such as branches to select inputs. Both can use the same input for different reasons.

For black-box planning, partition valid, out-of-range and wrong-type inputs. For white-box planning, inspect validation and tariff branches and select cases to exercise them. Executing every branch does not prove all inputs correct. State the chosen coverage target and justify data instead of merely attaching a testing label.

**Self-explanation:** Why might both approaches choose Count = 0?

## 24. 12.3 — Stubs isolate missing modules

A stub has the intended interface but returns a controlled result. Test quote(3, stub) with a stub returning 123: expect “3 seats: 123 units” and one call with 3.

Use a stub when a subordinate module is unavailable or when you want to isolate the caller. The price 123 is intentionally not the real tariff. Record which module was substituted. Later replace the stub with Charge and perform integration testing; otherwise a successful isolated test may conceal a real mismatch.

**Self-explanation:** Does a passing stub test prove the tariff is right?

## 25. 12.3 — Integration checks the seam

Test MakeQuote/quote with the real Charge: two seats must produce 1500 units. This can expose wrong argument order, type, return format or units even if each module passed in isolation.

Start with agreed interface contracts and integrate in a controlled order. If a failure occurs only after combination, inspect assumptions at the seam rather than immediately rewriting every module. A unit can be internally consistent with the wrong unit convention. The caller and callee must agree with each other and with the requirement.

**Self-explanation:** Why retain both real-module and stub tests?

## 26. 12.3 — Alpha, beta and acceptance

Alpha: controlled testing by the developer’s organisation. Beta: representative external users try a pre-release in realistic use. Acceptance: customer checks agreed criteria before deciding whether to accept.

These labels describe context and purpose rather than mutually exclusive test data categories. Beta feedback may reveal usability and environment issues; alpha can expose faults before external release. Acceptance is not a promise that no defects remain. Agree criteria early and do not use unrelated new wishes to rewrite a completed acceptance result.

**Self-explanation:** Staff compare every agreed quotation rule with observed outputs before sign-off. Which test purpose?

## 27. 12.3 — Strategy versus detailed plan

A strategy states scope, risks, levels/methods, responsibilities, environment and completion criteria. A plan turns these into specific cases with requirement, input, expected result, actual result, pass/fail and retest evidence.

For this workshop, prioritise incorrect charges and illegal state changes. Use manual design reviews, automated module tests, integration and staff acceptance. State what remains untested, including real payment, multi-user races and persistent storage: they are outside the classroom model, not proven safe by its tests.

**Self-explanation:** Where does “Count 12 → 9000” belong?

## 28. 12.3 — Record evidence, not optimism

Predict before running: R1/R2, input 12, expected 9000; then record actual and verdict. If actual is 9750, fail and link the defect, correction and retest. Leave actual blank until observed.

A test plan is a reproducible investigation, not a list of screenshots without context. Include software version, environment and test identifier. Preserve the failed observation as well as the retest so a maintainer can see what changed. Automated assertions provide selected repeatable checks, not evidence of every written or graphical skill.

**Self-explanation:** Can “expected: whatever the program returns” be a test oracle?

## 29. 12.3 — Choose normal, abnormal and boundary data

Normal: 6 → 4500. Valid extremes: 1 → 750 and 12 → 9000. Just outside: 0 and 13 → reject. Wrong type: “two” → reject. State clearly which are valid and invalid.

Boundary terminology can vary; remove ambiguity by writing the value, validity and expected outcome. Test both sides of a boundary. One mid-range case cannot expose an off-by-one limit. In the Python API even 2.0 and True are invalid under the strict type contract; at a user interface the parsing rules would need a separate specification.

**Self-explanation:** Is 13 a valid extreme in the specified 1–12 domain?

## 30. 12.3 — Design a test that can fail

Faulty validation uses Count > 1 AND Count < 12. Normal input 6 passes; the valid endpoints 1 and 12 fail. A useful plan selects data that distinguish plausible faults from the intended rule.

Mutation thinking asks what small wrong implementation could survive the present tests. You need not run deliberate faults in the reference code: reason on paper, then add cases that would reject them. Keep expected results based on requirements rather than copying the reference output. This is an extension technique supporting effective test selection, not a new syllabus testing-method label.

**Self-explanation:** Which two tests reveal both incorrect comparisons?

## 31. 12.3 — Corrective maintenance

After release, users report that twelve seats were rejected. If the agreed rule always allowed 12, changing < 12 to <= 12 corrects a fault. Add a failing boundary test before the fix.

Corrective maintenance addresses defects discovered in use. Identify the violated requirement and reproduce it on the old version. Review related boundaries, not only the reported input. Document the cause, amendment and retest; a new feature should not be smuggled into a narrowly scoped defect repair.

**Self-explanation:** Does the date of the change alone make it perfective?

## 32. 12.3 — Adaptive and perfective maintenance

Adaptive: respond to an environment change, such as a new platform or input-file format. Perfective: improve functionality, performance or usability, such as adding a member tariff. Classify by reason.

A practical change can have several effects; state the main motivation and allow a justified classification. Adding a previously absent discount is not correcting a fault if it was never part of the agreed baseline. Optimisation should retain existing required behaviour unless a change to that behaviour has been agreed.

**Self-explanation:** The operating system changes a supported file path convention. Which type?

## 33. 12.3 — Enhance without breaking the baseline

R3 adds members at 700 minor units per seat. Existing non-members remain at 750. enhanced_charge(3, True) is 2100; enhanced_charge(3) remains 2250. Preserve the count domain.

Analyse the existing validation and tariff responsibilities before editing. Localise the rate selection; do not duplicate inconsistent validation. Update contracts, documentation, design and tests together. The new Boolean parameter defaults to False so old callers retain their meaning. A production membership check is outside this synthetic model.

**Self-explanation:** What must regression tests retain?

## 34. 12.3 — Regression is repeated evidence

Rerun unchanged relevant tests after any amendment, then add tests for new behaviour. Compare both results and interfaces. “It runs” does not establish that callers still receive the correct type or units.

Exhaustive testing of twelve non-member counts does not make the whole program exhaustive: event sequences, dependency behaviours, invalid objects and written design reasoning remain. Preserve the original Charge as an independent baseline for the no-discount rule. Review test oracles so the same defect is not duplicated in implementation and expected result.

**Self-explanation:** Why test every valid non-member count here?

## 35. 12.3 — Review the whole evidence chain

Trace R1 to validation design, pseudocode, Python, boundary cases and acceptance. Trace state rules to diagram, table and histories. A complete pack connects decisions to evidence instead of treating artefacts as unrelated files.

Peer-review one other group’s evidence chain. Look for missing requirements and unsupported claims, not only formatting errors. Use the original assessment to practise contextual reasoning and pseudocode. Public teacher files and slide reveals are not secure assessment storage; remove them from closed handouts.

**Self-explanation:** What should accompany a change request?

## 36. 12.3 — Exit: defend a development decision

Explain a life-cycle choice, repair a mismatched interface, trace a state sequence, choose revealing data and justify a maintenance amendment. Topic 12 is AS Paper 2; Paper 3 is Advanced Theory and Paper 4 is the Practical.

Return to the official syllabus sections 12.1–12.3 and the 2027–2029 pseudocode guide for authoritative scope and notation. These are independent original classroom materials, not Cambridge questions. A successful unit-test run does not replace judgement of model choice, chart construction, test rationale or maintenance analysis.

**Self-explanation:** Why practise Python if Paper 2 requires pseudocode?

## Using the evidence

Complete the [five practicals](practicals.md), then revisit a design decision using the evidence. The reference tests check selected Python behaviours, not prose, life-cycle justification or chart quality. Public answer files and deck reveals must be removed from closed-assessment copies. No payment, personal data, file persistence or network service is used by these models.
