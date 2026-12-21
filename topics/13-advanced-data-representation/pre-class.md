# Topic13 — Pre-class retrieval (25 minutes)

Read reading.md through the end of13.1 first. No answers needed from the internet. Produce a one-page prediction sheet; do not run code until a result is written.

1. A tool record has identifier18, label Clamp and state Loaned. Give field names and types; state one extra validation rule. (4 minutes)
2. Compare one state with a set of tags. What happens if the tag cut is inserted twice? (3 minutes)
3. Draw two reference arrows pointing to one mutable target. Contrast copying the reference and copying the target. (3 minutes)
4. Arrivals are18,4,25. Write the stored order under serial and ascending sequential organisation. How many records are inspected when sequentially searching each for key4? (4 minutes)
5. Recall four-bit two's complement: decode1110. Give the weights of the five-bit signed fraction1.0011. (4 minutes)
6. Predict which of1/8 and1/10 has a terminating binary fraction, and explain your prediction. List one question you still have. (4 minutes)
7. Open the repository launcher from an extracted ZIP; identify Topic13 only after its completion gate is upgraded. GitHub HTML view shows source. Until then, use reading directly. (3 minutes)

---
## Teacher feedback — separate from a closed handout
1. Key:INTEGER, Label:STRING, State:ToolState enum. Nonnegative key, nonblank label or uniqueness across catalogue is an additional rule; declaration alone does not establish all of these.
2. One enum variable holds one alternative; set holds distinct members. Second cut changes no membership; an event sequence would need a list/array instead.
3. Both references identify one target and can observe a change to it. A separate copied target would have its own state; language copying rules must be specified.
4. Serial18,4,25:two inspections for4. Sequential4,18,25:one. These are record counts for this example, not a timing benchmark.
5.1110 means−2. Fraction weights−1,1/2,1/4,1/8,1/16 give−13/16 for1.0011. The dot is after sign, unlike an integer.
6.1/8 terminates (0.001₂);1/10 repeats because its reduced denominator contains5 as well as2.
7. Teacher should distribute a complete offline ZIP before class; no account or network required to run core slides. Do not call a skeleton classroom-ready.
