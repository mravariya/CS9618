# Topic 12 — Post-class transfer

All tasks are original. Work in sequence; use [reading](reading.md) and [practicals](practicals.md). Total 45 minutes across the unit.

1. After L1 (7 min): Staff cannot attend frequent prototype reviews, while report fields are already agreed. Reconsider RAD versus waterfall; name a benefit and a risk for the choice.
2. After L2 (8 min): Draw MakeQuote's structure chart with Count, Valid and Total directions; write equivalent validation/call pseudocode. Trace valid 2 and invalid 13.
3. After L3 (7 min): From AVAILABLE, trace pay, hold, hold, expire, pay. State the policy for missing arrows and unknown names.
4. After L4 (8 min): Analyse `sum(waits)/(len(waits)-1)` for [2,4,9], [0] and []; give the corrected algorithm with empty-data policy. Explain dry run versus walkthrough.
5. After L5 (7 min): Write one stub case and one integration case for quote. For each give input, expected result and what a pass cannot prove.
6. After L6 (8 min): Write a change note for the member tariff: maintenance type/reason, affected contract, code location, two new cases and two retained cases.

---
## Teacher feedback — separate before distribution
1. Waterfall can suit stable signed-off report requirements and scarce user access; risk is discovering a misunderstood field late. RAD's frequent review assumption is weak here. Accept an iterative alternative with scheduled reviews and contextual reasoning.
2. See reading sections 7–11. 2 is valid and returns 1500; 13 is rejected, so no Charge call. All four subordinate responsibilities and parameter directions must correspond to calls/returns, not layout order.
3. AVAILABLE, AVAILABLE, HELD, HELD, AVAILABLE, AVAILABLE. Known disallowed events retain state; unknown names are errors.
4. [2,4,9] gives 7.5 (logic: should be 5); [0] divides by zero (run-time); [] computes negative zero numerically instead of representing missing data, violating the contract. Validate non-negative integer inputs, return None for no data, otherwise sum/count. A dry run traces values manually; a walkthrough is a human stepwise review.
5. Stub: count=3, controlled result=123 → “3 seats: 123 units”, one call with 3; cannot prove real tariff. Integration: count=2 using Charge → “2 seats: 1500 units”; cannot prove all inputs or real booking/payment behaviour.
6. Perfective because it adds previously absent functionality. Amend tariff selection and interface/documentation; member 1→700 and 12→8400; retain non-member 1→750 and 12→9000 plus invalid rejection. Default membership remains False; retest affected and baseline cases.
