# Topic 14 — Six-lesson instructor manual

Independent teaching aligned to Cambridge 9618 2027–2029 version 3 printed p.33, §§14.1 then 14.2. Paper 3 Advanced Theory; Paper 4 is the programming Practical. Use the official scope link in resources.md, not these navigation labels as a substitute for the syllabus. All examples/questions/marking guidance are original. No official pages or questions are mirrored.

## Preparation and approach
Download/extract the complete repository ZIP and launch index.html. Core deck needs no packages, web fonts or network. GitHub shows HTML source rather than running it. Print blank layered-host templates, numbered packet cards and a diamond topology. Test a supported Python installation if using optional modelling labs. Keep teacher notes, details/reveals, solutions and mark schemes out of closed student handouts: public files are not access controls. Use prediction → explanation → model → changed scenario; ask for mechanisms, not acronym recall.

Each lesson is 60 minutes. The lab sequence is optional reinforcement and can be split into homework; do not pretend every full lab fits inside its demonstration slot. The six lessons preserve syllabus order.

## Lesson 1 — Shared rules and layers

**Slides:** 1–8. **Scope:** 14.1 protocol necessity, stack rationale and four responsibilities.

- 0–6 min: retrieval from the previous lesson (lesson 1 uses pre-class responses).
- 6–14 min: Pairs invent a message for a sensor reading; exchange with another pair and expose incompatible interpretations.
- 14–29 min: explicit instruction and worked examples from the specified slides; pause for prediction at each feedback reveal.
- 29–43 min: paired hand trace or selected lab demonstration. Draw four labelled boxes at each host; explain one benefit and one cost of layering.
- 43–54 min: independent explanation and peer comparison; teacher samples causal links rather than votes.
- 54–60 min: exit ticket and correction plan. Require one misconception correction before dismissal.

**Support/stretch:** Give layer cards plus service descriptions; require a distinct job, not four copies of “sends data”.

**Watch for:** Protocol is not a program, layer is not a physical box; OSI is not the required four-layer view.

**Evidence/homework:** Lab 1; pre-class tasks 1–3.

## Lesson 2 — Encapsulation and services

**Slides:** 9–12. **Scope:** 14.1 encapsulation, end-to-end trace, HTTP and FTP.

- 0–6 min: retrieval from the previous lesson (lesson 1 uses pre-class responses).
- 6–14 min: Reconstruct nested paper envelopes; only unwrap what a router needs.
- 14–29 min: explicit instruction and worked examples from the specified slides; pause for prediction at each feedback reveal.
- 29–43 min: paired hand trace or selected lab demonstration. Trace a web request through two routers and back, showing per-hop Link replacement.
- 43–54 min: independent explanation and peer comparison; teacher samples causal links rather than votes.
- 54–60 min: exit ticket and correction plan. Require one misconception correction before dismissal.

**Support/stretch:** Use colour-labelled rectangles; advanced pairs add transport reliability without putting it in IP.

**Watch for:** A frame is not unchanged end to end; HTTP is not the browser itself; plain FTP is not confidential.

**Evidence/homework:** Lab 1 extension; quiz 1–6.

## Lesson 3 — Mail and peer distribution

**Slides:** 13–20. **Scope:** 14.1 SMTP, POP3, IMAP, BitTorrent and purposeful selection.

- 0–6 min: retrieval from the previous lesson (lesson 1 uses pre-class responses).
- 6–14 min: Two learners act as devices sharing a paper mailbox; compare a snapshot with synchronised flags.
- 14–29 min: explicit instruction and worked examples from the specified slides; pause for prediction at each feedback reveal.
- 29–43 min: paired hand trace or selected lab demonstration. Choose protocols for send/relay/access and explain a missing-piece swarm failure.
- 43–54 min: independent explanation and peer comparison; teacher samples causal links rather than votes.
- 54–60 min: exit ticket and correction plan. Require one misconception correction before dismissal.

**Support/stretch:** Supply role arrows before acronyms; extension evaluates central-source load versus peer availability.

**Watch for:** POP3 need not delete; IMAP can cache; SMTP is not retrieval; peer to peer need not lack coordination.

**Evidence/homework:** Lab 2; quiz 7–10.

## Lesson 4 — Reservation then packetisation

**Slides:** 21–26. **Scope:** 14.2 circuit phases, benefits/costs/use; packet sharing, headers.

- 0–6 min: retrieval from the previous lesson (lesson 1 uses pre-class responses).
- 6–14 min: Reserve four strips of a 96-unit link; silent callers keep their strips. Then interleave packet cards.
- 14–29 min: explicit instruction and worked examples from the specified slides; pause for prediction at each feedback reveal.
- 29–43 min: paired hand trace or selected lab demonstration. Calculate admissions and toy header overhead, then explain why the models differ.
- 43–54 min: independent explanation and peer comparison; teacher samples causal links rather than votes.
- 54–60 min: exit ticket and correction plan. Require one misconception correction before dismissal.

**Support/stretch:** Provide a payload table; extension changes capacity and compares overhead ratios.

**Watch for:** A circuit is not always a separate wire; TCP connection is not circuit reservation; payload is not total size.

**Evidence/homework:** Labs 3 and 5; quiz 11–14.

## Lesson 5 — Routers and reconstruction

**Slides:** 27–31. **Scope:** 14.2 forwarding, queues, routes, receiver reconstruction and conditional resilience.

- 0–6 min: retrieval from the previous lesson (lesson 1 uses pre-class responses).
- 6–14 min: Move numbered cards across a diamond graph and remove a link midway.
- 14–29 min: explicit instruction and worked examples from the specified slides; pause for prediction at each feedback reveal.
- 29–43 min: paired hand trace or selected lab demonstration. Trace next hops, reordered/missing envelopes and what endpoint reliability adds.
- 43–54 min: independent explanation and peer comparison; teacher samples causal links rather than votes.
- 54–60 min: exit ticket and correction plan. Require one misconception correction before dismissal.

**Support/stretch:** Use physical tokens; extension introduces a directed cycle and demands a termination argument.

**Watch for:** Not all packets must take different routes; router need not reconstruct file; a partition cannot be routed around.

**Evidence/homework:** Lab 4; quiz 15–18.

## Lesson 6 — Evaluate and assess

**Slides:** 32–36. **Scope:** 14.1–14.2 causal comparisons, synthesis and model limits.

- 0–6 min: retrieval from the previous lesson (lesson 1 uses pre-class responses).
- 6–14 min: Retrieve four layers and switching contrast from a blank page.
- 14–29 min: explicit instruction and worked examples from the specified slides; pause for prediction at each feedback reveal.
- 29–43 min: paired hand trace or selected lab demonstration. Produce a justified recommendation and complete the original theory assessment.
- 43–54 min: independent explanation and peer comparison; teacher samples causal links rather than votes.
- 54–60 min: exit ticket and correction plan. Require one misconception correction before dismissal.

**Support/stretch:** Offer comparison axes, not sentence answers; extension proposes evidence that would change a recommendation.

**Watch for:** Faster/safer/better without mechanism earns no causal credit; tests do not prove all behaviour.

**Evidence/homework:** Quiz 19–20; original 40-mark assessment; post-class work.

## Assessment scheduling
Lesson 6 teaches and reviews synthesis for 60 minutes. Schedule the separate 50-minute 40-mark assessment after the six lessons (or as supervised homework); do not squeeze it into the 6-minute exit ticket. Mark using the separate original guidance, then use post-class tasks for feedback. A formative score is a diagnostic, not a predicted Cambridge grade.

## Component evidence map

| Scope element | Teaching and worked example | Evidence |
|---|---|---|
|14.1 shared rules and stack rationale|Slides 1–4; reading 1–4; incompatible sensor exchange|Quiz 1–3; assessment Q1; Lab 1|
|14.1 four layers and a host-to-host message|Slides 5–10; reading 5–10; nesting/host diagrams|Quiz 4–6; Q2; Lab 1 trace|
|14.1 HTTP and FTP purposes|Slides 11–12,19; reading examples|Quiz 7; Q3a; classifier|
|14.1 SMTP, POP3 and IMAP purposes|Slides 13–16; mail diagram|Quiz 8–9; Q3b–c; Lab 2|
|14.1 BitTorrent purpose and peer sharing|Slides 17–18; swarm availability example|Quiz 10; Q3d|
|14.2 circuit operation, benefit, drawback, application|Slides 21–23; reservation example|Quiz 11–12; Q4a–c; Lab 5|
|14.2 packet operation, benefit, drawback, application|Slides 24–26,29–33; overhead/sharing traces|Quiz 13–14,18–20; Q4d,Q5; Lab 3|
|14.2 router and packet journey across networks|Slides 27–31,34; diamond topology/reconstruction|Quiz 15–17; Q5; Labs 3–4|

## Discussion moves and hinge responses
After slide 10 ask where a Link frame is replaced. If more than a quarter say only at the final host, repeat the envelope trace before HTTP/FTP. After slide 19 ask which protocol synchronises mailbox state; if SMTP is chosen, draw submission/relay and access as separate arrows. After slide 30 remove a packet: if learners claim sorting repairs loss, make them identify the absent payload before discussing reliable transport. After slide 33 reject “packet switching is faster” until a demand pattern, sharing mechanism and trade-off are specified.

## Practical supervision and limitations
Five synthetic in-memory labs use standard library only. Do not install a torrent client, send test email or capture school network traffic. Mark hand reasoning separately from the 28 test methods. The layer tuple is not real encoding; the mailbox is a flag/snapshot demonstration, not either mail protocol; numbered envelopes are not IP packet numbering; BFS is global directed unweighted shortest-hop search, not internet routing policy; circuit arithmetic models one bottleneck only. No measured speed/security claims follow. Extension contracts are not assessed syllabus additions.

## Resource use and accessibility
Use the two selected free Code.org video listings in resources.md only after the written model; pause for learners to map each claim to this syllabus’s four layers. Listings were checked, not playback/captions. Supply reading as equivalent text, narrate arrow diagrams and permit written instead of oral traces. Deck supports keyboard navigation, a labelled slide selector, answer disclosures, notes and show-all reading/print. Respect reduced tech environments: all core teaching is usable offline after extraction.
