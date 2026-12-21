# Topic 14 — 20 original formative checks

Each is worth two diagnostic points: one concept/result plus one explanation, mechanism or qualification. For ordering/count items, award the second for reverse direction, arithmetic or assumptions as relevant. Maximum 40 diagnostic points, not an examination grade prediction. Attempt before revealing feedback.

## 1. 14.1

A receiver reads 025 as metres but the sender meant centimetres. Name the missing agreement.

<details><summary>Feedback after thinking</summary>

Meaning/units of the field; identical bits can still have different interpretations. Add a causal link or qualification if only a name/result was given.

</details>

## 2. 14.1

A session expects HELLO before DATA. DATA arrives first. Why can correct encoding be insufficient?

<details><summary>Feedback after thinking</summary>

The sequence/state violates agreed rules; protocols govern order as well as representation. Add a causal link or qualification if only a name/result was given.

</details>

## 3. 14.1

Give a layering benefit and a cost.

<details><summary>Feedback after thinking</summary>

Separate interfaces permit replacement/reuse; headers and processing add overhead. Add a causal link or qualification if only a name/result was given.

</details>

## 4. 14.1

Order Application, Link, Internet and Transport for sending.

<details><summary>Feedback after thinking</summary>

Application → Transport → Internet → Link; receiver processing is reversed. Add a causal link or qualification if only a name/result was given.

</details>

## 5. 14.1

A link carries frames but an application request fails. Why?

<details><summary>Feedback after thinking</summary>

Local delivery does not guarantee the complete end-to-end service or requested resource. Add a causal link or qualification if only a name/result was given.

</details>

## 6. 14.1

Does TCP reliability mean IP guarantees delivery?

<details><summary>Feedback after thinking</summary>

No. TCP supplies endpoint reliability over best-effort IP. Add a causal link or qualification if only a name/result was given.

</details>

## 7. 14.1

Match web-resource request and client/server file upload to protocols.

<details><summary>Feedback after thinking</summary>

HTTP for web resources; FTP for file transfer. Plain FTP is not a secure deployment recommendation. Add a causal link or qualification if only a name/result was given.

</details>

## 8. 14.1

Which protocol relays mail between servers? Why not IMAP?

<details><summary>Feedback after thinking</summary>

SMTP sends/relays; IMAP accesses server mailboxes, not server-to-server outgoing transfer. Add a causal link or qualification if only a name/result was given.

</details>

## 9. 14.1

Correct: POP3 always deletes server mail and IMAP cannot cache.

<details><summary>Feedback after thinking</summary>

POP3 may retain copies; IMAP clients may cache offline and later synchronise. Add a causal link or qualification if only a name/result was given.

</details>

## 10. 14.1

A swarm has every piece except piece 8. Can extra copies of others complete it?

<details><summary>Feedback after thinking</summary>

No. A required missing piece must become available. Add a causal link or qualification if only a name/result was given.

</details>

## 11. 14.2

Name the phases of a circuit-switched session.

<details><summary>Feedback after thinking</summary>

Establish/reserve, transfer, release. Add a causal link or qualification if only a name/result was given.

</details>

## 12. 14.2

Capacity 80, reservation 20, five requests. How many are blocked?

<details><summary>Feedback after thinking</summary>

Four admitted; one blocked. Silent sessions still hold capacity. Add a causal link or qualification if only a name/result was given.

</details>

## 13. 14.2

Nine payload bytes, capacity four, toy header two. Find count and wire bytes.

<details><summary>Feedback after thinking</summary>

Three payloads 4,4,1; 9+3×2=15 bytes excluding other overheads. Add a causal link or qualification if only a name/result was given.

</details>

## 14. 14.2

Why can packet links suit bursty users?

<details><summary>Feedback after thinking</summary>

Interleaving uses idle opportunities rather than reserving silent capacity. Add a causal link or qualification if only a name/result was given.

</details>

## 15. 14.2

What does a router use instead of interpreting mail prose?

<details><summary>Feedback after thinking</summary>

Destination address and forwarding information to select a next hop/link. Add a causal link or qualification if only a name/result was given.

</details>

## 16. 14.2

Must successive packets take different routes?

<details><summary>Feedback after thinking</summary>

No. Same or different paths are possible. Add a causal link or qualification if only a name/result was given.

</details>

## 17. 14.2

Sequences 1,0 arrive with total 3. Is sorting sufficient?

<details><summary>Feedback after thinking</summary>

No. Sequence 2 is missing; reliable endpoint recovery is needed. The lab rejects it. Add a causal link or qualification if only a name/result was given.

</details>

## 18. 14.2

Why does another path not guarantee resilience?

<details><summary>Feedback after thinking</summary>

A functioning connected route, resources and adapted forwarding remain necessary. Add a causal link or qualification if only a name/result was given.

</details>

## 19. 14.2

Counter the claim that packet switching is always faster.

<details><summary>Feedback after thinking</summary>

Queue congestion and header overhead can add delay/cost; requirements matter. Add a causal link or qualification if only a name/result was given.

</details>

## 20. 14.1–14.2

How can SMTP, TCP, IP and packet switching all describe an email transfer?

<details><summary>Feedback after thinking</summary>

Mail meaning, reliable endpoint byte service, internetwork addressing/delivery and shared resource use are distinct complementary aspects. Add a causal link or qualification if only a name/result was given.

</details>

## Response plan
Missed 1–6: reconstruct the layered trace. Missed 7–10: redraw service roles. Missed 11–14: model reservation/sharing with counters. Missed 15–20: trace topology changes and missing data. Reattempt with changed inputs after feedback.
