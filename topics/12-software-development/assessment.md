# Topic 12 — Workshop software review

**Original independent assessment: 40 marks, suggested 60 minutes.** Not a Cambridge paper or copied past-paper question. AS Paper 2-style design and reasoning; use Cambridge pseudocode conventions for algorithm answers. No calculator. Teacher guidance is separate in [mark-scheme.md](mark-scheme.md); do not distribute it, public reference tests, solutions or slide reveals in a closed sitting.

## Scenario
A workshop quotations system accepts integer seat counts from 1 to 12 inclusive. Each seat costs 750 minor units. Invalid counts must be rejected without calling the price routine. Staff have agreed the tariff but not the layout of the display.

The design uses MakeQuote coordinating ReadCount, ValidCount, Charge and DisplayQuote. ReadCount returns Count (INTEGER); ValidCount receives Count and returns a BOOLEAN Valid; Charge receives a valid Count and returns INTEGER Total in minor units; DisplayQuote receives Count and Total and returns no value.

One separate booking-status model starts AVAILABLE. hold moves AVAILABLE to HELD. pay moves HELD to CONFIRMED. cancel moves HELD or CONFIRMED to AVAILABLE. expire moves HELD to AVAILABLE. All other known events leave the state unchanged; unknown names are invalid. This model does not represent real payments/refunds.

### 1. Development decision [6]
(a) Identify one analysis artefact and one design artefact for this system, giving each one's content. [2]
(b) Recommend waterfall, iterative development or RAD for the unsettled display. Explain two contextual reasons and one drawback of the choice. [4]

### 2. From chart to pseudocode [8]
(a) Construct a structure chart for the five specified modules. Show parameter/result directions; distinguish the validity signal from the numerical data in a legend. [4]
(b) Derive pseudocode for MakeQuote. It must read Count, reject invalid input and call the correct routines with the correct arguments for valid input. Assume the four subordinate routines are already implemented to the stated contracts. [4]

### 3. State-dependent behaviour [4]
(a) Explain the purpose of a state-transition diagram for this booking model. [1]
(b) Give the complete state history, including the initial state, for pay, hold, pay, expire, cancel. Explain why expire has that effect. [3]

### 4. Faults and review [6]
(a) Charge was implemented as RETURN Count + 750. Identify the fault category, correct it and give an input with the correct expected result that exposes it. [2]
(b) A routine computes sum(waits)/len(waits) for a finite list of non-negative integer waits. Identify the failure when waits is empty and amend the algorithm so that empty means “no observations”, not zero. [2]
(c) Explain how a dry run and a walkthrough differ, applying each to the mean routine. [2]

### 5. Choosing testing methods [6]
(a) Give one black-box test of the count domain and its reason. [1]
(b) Explain how white-box knowledge could select a test of the validation code. [1]
(c) A price stub returns 123. State an expected coordinator result for count 3, then explain why a real-module integration test is still required. [2]
(d) Propose suitable alpha, beta and acceptance testing arrangements for a future user-facing workshop application, distinguishing their purposes. [2]

### 6. Strategy and plan [5]
(a) State two useful contents of the test strategy for this system, with relevant detail. [2]
(b) Write three concrete test cases: one normal, one valid extreme and one just outside the allowed domain. Each must include the input, independently predicted outcome and reason. State what evidence should be added after execution. [3]

### 7. Maintenance amendment [5]
After release, staff request a new member tariff of 700 minor units per seat. Non-members must still pay 750, and the count domain must not change. No discount was required in the original version.
(a) Classify this request and contrast it with a platform-format change and a repair of accidental rejection of count 12. Give a reason for the requested tariff's classification. [2]
(b) Analyse what should change in the current design/code interface, and write the central price-selection pseudocode. Give one new-behaviour case and one regression case with expected results. [3]

**End. Check that all marks total 40, parameter directions are clear and expected results are not copied from observed output.**
