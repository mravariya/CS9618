# Topic 12 — Original marking guidance (40 marks)

Independent teacher guidance, not a Cambridge mark scheme. Credit equivalent correct reasoning and consistent diagram conventions with a legend. Do not reward the same point twice. No half marks. Apply each local cap; all questions total 40. A language slip that leaves the algorithm unambiguous may be discussed formatively, but Paper 2 preparation should retain guide-consistent pseudocode. Do not infer official grade boundaries. Public source is not secure assessment storage.

## 1. Development decision [6]
(a) 1 for an analysis artefact with content, e.g. agreed seat domain/tariff/rejection requirements; 1 for design artefact with content, e.g. module chart with interfaces or state model. A bare stage name earns no mark. [2]
(b) 1 for a defensible explicit choice applied to the display; 1 each for two distinct contextual reasons, e.g. early user feedback resolves uncertain layout and a small usable version can be evaluated before wider expansion; 1 for a relevant drawback, e.g. repeated rework/scope growth, RAD's need for available decision-makers, or late discovery of misunderstanding under waterfall. Maximum 4. Alternative choices may earn full credit with coherent assumptions tied to the scenario; naming a model alone is not enough. [4]

## 2. Chart and equivalent algorithm [8]
(a) 1 for MakeQuote as parent of all four named responsibilities; 1 for Count returned by ReadCount then passed to ValidCount and Charge; 1 for Valid returned to coordinator and Total returned by Charge then passed with Count to DisplayQuote; 1 for clear directions and a legend distinguishing Boolean control information from Count/Total data. Accept standard data/control-couple notation or explicit labelled equivalent. Execution sequence must not be inferred merely from layout. [4]
(b) one mark each: obtain Count from ReadCount; use ValidCount(Count) to control a valid/invalid decision; on valid branch assign Total from Charge(Count) and pass Count/Total to DisplayQuote; invalid branch displays rejection and does not call Charge. [4]

One original equivalent:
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
```

## 3. State behaviour [4]
(a) Represents possible system states and event-triggered changes so behaviour depending on current state/history can be documented. [1]
(b) AVAILABLE, AVAILABLE, HELD, CONFIRMED, CONFIRMED, AVAILABLE. Award 1 for initial through first pay/hold; 1 for the remaining correct history; 1 for explaining expire is only permitted from HELD, so it does not change CONFIRMED. A final state only cannot earn history marks. [3]

## 4. Faults and review [6]
(a) 1 for logic error plus replacing addition with multiplication; 1 for a revealing specified input/outcome, e.g. Count=4 should give 3000 (wrong expression gives 754). Not syntax: expression is grammatical. [2]
(b) 1 for division by zero/run-time failure on empty list; 1 for an explicit empty check returning a no-data indicator/message, otherwise divide sum by count. Returning 0 unconditionally for empty fails the stated requirement. [2]
(c) 1 for manually tracing the mean algorithm on chosen data with variable values; 1 for human stepwise review/explanation (e.g. peer questions the empty-input assumption). A walkthrough may use a dry run, but they are not identical activities. [2]

## 5. Methods [6]
(a) 1 for a specified count/outcome from the required domain boundary or partition, with black-box reason, e.g. 13 rejects because the stated maximum is 12, independently of code. [1]
(b) 1 for using internal logic/branch knowledge to choose a case, e.g. Count=0 exercises the invalid branch while Count=4 exercises the valid branch. “Uses code” without a selected target is insufficient. [1]
(c) 1 for coordinator quote for count 3 showing 123 minor units (exact Python wording is not essential in this written assessment); 1 for replacing the stub with the real Charge to test matching arguments/returns/units and actual collaboration. The stub cannot prove real tariff correctness. [2]
(d) 1 for both alpha (developer organisation, controlled) and beta (representative external users, realistic pre-release) with the distinction; 1 for customer acceptance against agreed requirements/sign-off criteria. A mere list of three names earns none. [2]

## 6. Strategy and plan [5]
(a) 1 each for two contextual strategy contents: prioritised risk of incorrect charging/illegal state change; planned test levels/methods; responsible reviewers; defined environment/version; or completion criteria linked to requirements. Cap 2; a list of unexplained generic labels earns at most 1. [2]
(b) 1 for correct normal input/result/reason, e.g. 6→4500 typical valid count; 1 for valid extreme/result/reason, e.g. 12→9000 inclusive maximum; 1 for just-outside/result/reason, e.g. 13→reject, plus stating actual result and pass/fail/version/defect-retest evidence must be recorded after running. Missing after-execution evidence caps this part at 2. Accept lower-bound equivalents. No credit for filling a future actual result as an already observed fact. [3]

## 7. Maintenance [5]
(a) 1 for perfective with reason: adds previously absent functionality; 1 for platform-format adaptive and upper-limit defect corrective (both). Classify by purpose, not by the fact the change happened after release. [2]
(b) 1 for analysing interface impact: member Boolean input/default False while preserving count validation and old caller meaning, updated design/contracts/docs; 1 for correct selection of 700 for members else 750, then multiply valid Count; 1 for a correct pair of new/regression cases, e.g. member 3→2100 and default/non-member 3→2250. [3]

```text
// Called only after count and membership have been validated
IF Member THEN
   Rate ← 700
ELSE
   Rate ← 750
ENDIF
Total ← Count * Rate
```

## Diagnostic use
1 below 4: rework contextual model trade-offs. 2 below 6: compare chart arrows with headers/calls. 3 below 3: use a complete history rather than just final state. 4 below 4: distinguish category, cause and correction. 5–6: insist on reasons/oracles and observed evidence. 7 below 4: separate changed from retained requirements. These are local reteaching prompts, not official grade boundaries. Python tests cannot grade these written decisions.
