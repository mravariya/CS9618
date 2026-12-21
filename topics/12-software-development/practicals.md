# Topic 12 — Five Python design and evidence labs

Use a supported Python 3 installation (3.10-compatible syntax), standard library only, synthetic values. No packages, network, personal data, payment or file persistence. This is AS Paper 2 design/testing practice; written examination answers use pseudocode. Copy [starter.py](starter.py) into a separate working folder as solutions.py, then use your own tests. Teacher [solutions](solutions.py) and [28 reference test methods](test_solutions.py) are public, so do not distribute them with closed challenges.

For every lab submit a contract/design, expected results written before execution, code, actual results with version/environment, pass/fail and a defect/correction/retest note. A passing supplied suite is not the whole task. From the reference folder run `python -m unittest discover -s topics/12-software-development -p 'test_*.py' -v` from repository root. In a student working folder containing tests and their own solutions.py run `python -m unittest -v`.

## Lab 1 — Requirements become a contract (25 minutes; 12.1 → 12.2)
R1 accepts exact integer seat counts 1–12 inclusive. R2 charges 750 minor units per seat. valid_count returns a Boolean; charge returns an integer total or raises ValueError for invalid input. In this Python API bool, strings and floats are invalid; a future text UI would need separate conversion rules.

Tasks: (1) name one analysis, design and testing artefact; (2) write ValidCount/Charge headers and precondition; (3) implement; (4) select normal, extreme and abnormal data; (5) explain why four valid-looking mid-range tests are weaker than a boundary set.

Predict: 6→4500; 1→750; 12→9000; 0/13/True/2.0/“2” reject. Challenge: on paper substitute strict inequalities; identify the two revealing tests. Deliver independent cases, not output copied from reference code.

## Lab 2 — Chart, coordinator and stub (30 minutes; 12.2, then 12.3 evidence)
Construct the four-child MakeQuote chart from reading, with data/control directions and legend. Derive coordinator pseudocode, including validation before pricing. Implement quote(count, pricing=charge). Contract: reject invalid count before calling pricing; call pricing exactly once with count; require a non-negative exact integer result; return the exact string “{count} seats: {total} units”. No actual output/payment occurs.

Supply a stub that records the argument and returns 123. Predict quote(3, stub)→“3 seats: 123 units” with calls [3]. quote(0, stub) must reject and leave calls empty. A stub returning -1, True or “750” must be rejected. Then integrate the real Charge: quote(2)→“2 seats: 1500 units”. Explain which claim the stub cannot establish. Challenge: return 15 when the caller expects minor units; show how a superficially matching type can conceal a semantic interface fault. Dependency injection is Python scaffolding, not required examination syntax.

## Lab 3 — State model (30 minutes; 12.2)
Initial AVAILABLE. hold: AVAILABLE→HELD; pay: HELD→CONFIRMED; cancel: HELD or CONFIRMED→AVAILABLE; expire: HELD→AVAILABLE. Every other known event leaves state unchanged. Known events are hold/pay/cancel/expire; unknown state/event names raise ValueError. This finite model represents one synthetic booking, no payment, refund or timing service.

Draw the labelled diagram and fill all 12 table cells before implementing transition and trace_events. trace_events returns initial state followed by a state per event; it must not mutate its input list. Predict hold/pay/cancel→[AVAILABLE, HELD, CONFIRMED, AVAILABLE]. Empty events returns [AVAILABLE]. Test pay before hold, repeated hold and expire after confirmation. Challenge: enumerate all twelve known pairs in your own tests, and explain why that is not exhaustive over sequences. Keep unknown-name tests separate from known disallowed events.

## Lab 4 — Fault report and independent oracles (30 minutes; 12.3)
Do not edit the teacher reference to introduce faults. Analyse these original fragments in a scratch copy or on paper:
- `def mean_wait(waits)` without a colon: locate syntax fault.
- `sum(waits)/(len(waits)-1)`: trace [2,4,9], [0] and [].
- `sum(waits)/len(waits)` without an empty case: identify execution-time failure for [].

Implement corrected mean_wait: input is a finite list of exact integers >=0; invalid elements raise ValueError without changing the list; [] returns None, [0] returns 0.0, [2,4,9] returns 5.0. Write a dry-run table (input, running total, count, result), then hold a paired walkthrough and record a reviewer challenge. Explain a black-box reason and a white-box reason for selecting []. Challenge: show that catching an exception and returning 0 would violate the empty-data rule. Tests do not validate arbitrary generators: list input is the contract.

## Lab 5 — Enhancement with regression (35 minutes; 12.3)
Baseline is R1/R2. A new request R3 adds an exact Boolean member parameter (default False), with members at 700 minor units per seat; non-members retain 750. Implement enhanced_charge. Invalid counts or non-Boolean membership raise ValueError. Do not weaken validation or change charge.

Before coding: classify the request by purpose, annotate affected contracts/chart/routine, and identify risk to old callers. Predict member 3→2100; non-member 3→2250; member 12→8400. Compare enhanced_charge(n) with charge(n) for all n=1..12. Add wrong-member-type and invalid-count cases. Write a change note and regression log. Challenge: propose an adaptive change and a corrective change distinct from this perfective request, and state what tests each would need. Discuss what alpha, beta and acceptance would look like for a real user-facing version without claiming these model tests perform them.

## Evidence template
| ID / requirement | Method and reason | Input / precondition | Expected | Actual | Verdict | Defect / version / retest |
|---|---|---|---|---|---|---|
| Example R1/R2 upper boundary | Black-box valid extreme | 12 | 9000 | leave blank until run | pending | record environment |

Teacher reference uses 28 test methods (some contain multiple cases). Manual review must also check the life-cycle justification, chart/pseudocode correspondence, state diagram, plan completeness and maintenance argument. A public code answer is not a secure submission system.
