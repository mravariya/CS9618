# Topic 2 instructor manual

## Scope, readiness and evidence

9618 (2027–2029 v3), section 2.1, Paper 1. Six 60-minute lessons plus a 60-minute, original 40-mark assessment. Suggested local teaching plan, not a Cambridge scheme of work or mandated teaching time. Prerequisites: Topic 1 bit/byte units, decimal/binary/hex basics and elementary Python lists/dictionaries/conditions for the enrichment lab. Supply starter syntax so Python difficulty does not block theory. Paper 3 is Advanced Theory and Paper 4 the programming Practical; these network simulations do not reclassify Topic 2 as Paper 4 content.

Prepare extracted ZIP, offline browser, board/paper for network diagrams, string or link cards, printed quiz and assessment, Python 3.10+ if available. No network access, installed packages, packet sniffer, login or real network experimentation is required. Never use production school equipment to demonstrate collisions or route failures. Use model links instead. Read solutions and tests first. Public answers cannot be secured by hiding a link: hand out student files separately.

## Six lessons (each row totals 60 minutes)

| Lesson / slides | Timing and activity | Diagnostic decision |
|---|---|---|
| L1 / 1–6 | 0–5 retrieve shared resources; 5–15 model LAN/WAN with centre map; 15–25 compare server and peer roles; 25–35 role-play thin/thick clients; 35–45 public/private cloud decision; 45–55 small-group recommendation; 55–60 exit quiz 1–4. | If public cloud is called public file access, separate service ownership from permissions before moving on. Ask each learner to write a drawback, not just agree with a group. |
| L2 / 7–12 | 0–5 retrieval; 5–15 build bus and star with string; 15–25 trace known/unknown destination; 25–35 mesh/hybrid and link counting; 35–50 Lab A route/failure predictions then code; 50–55 Lab B packet reorder; 55–60 quiz 5–8. | If a mesh is claimed to survive every failure, remove the host's sole access edge. If time runs short, complete implementation after class but retain individual paper traces now. |
| L3 / 13–18 | 0–5 retrieval; 5–15 media comparison from constraints; 15–25 directional microwave/satellite cases; 25–35 device role cards; 35–45 draw tablet-to-WAN path; 45–55 paired design critique; 55–60 quiz 9–12. | Require a causal justification for each medium and distinct router/WAP roles. A brand name or “fast” alone is insufficient. |
| L4 / 19–24 | 0–5 predict simultaneous starts; 5–15 propagation/collision explanation; 15–25 Lab E supplied backoff values; 25–35 shared versus full-duplex contrast; 35–45 streaming model and units; 45–55 Lab C initial-buffer experiment; 55–60 quiz 13–16. | If listening is said to prevent all collisions, use a delayed message between opposite sides of the room. If buffer is treated as bandwidth, trace seven seconds numerically. |
| L5 / 25–30 | 0–5 Internet/WWW retrieval; 5–15 map access infrastructure; 15–25 address formats; 25–35 /24 subnet comparison; 35–45 allocation/private-public concept cards; 45–55 Lab D prefix tests; 55–60 quiz 17–19. | Separate format, scope and allocation using three columns. Show that same subnet does not mean authorised access. /26 arithmetic is a supported extension, not the only route to demonstrating subnet purpose. |
| L6 / 31–36 | 0–5 address retrieval; 5–15 URL annotation; 15–25 resolver/cache story; 25–35 Lab D offline DNS fixture; 35–45 complete end-to-end explanation; 45–55 independent design/failure response; 55–60 quiz 20 and self-audit. | If DNS is said to retrieve a page, physically separate address-directory card from resource-server card; require the connection and request as further steps. |

Assessment session: 0–5 instructions, 5–55 independent work, 55–60 checking/collection. Suggested working allocation Q1–8: 7,5,8,8,5,5,7,5 minutes = 50. Provide centre-approved access arrangements; this is classroom planning, not official examination administration. Follow each lesson with post-class.md and prepare the next using pre-class.md.

## Coverage map — every component of 2.1

| Content cluster (our labels) | Reading / slides | Practice evidence |
|---|---|---|
| Network benefits/drawbacks, LAN/WAN, client-server/P2P, thin/thick, public/private clouds | 2.1A / 1–6 | Quiz 1–4; post 1; assessment 1–2 |
| Bus/star/mesh/hybrid, transmissions and contextual topology choices | 2.1B / 7–12 | Labs A–B; quiz 5–8; post 2; assessment 3 |
| Copper/fibre/radio/Wi-Fi/microwave/satellite; wired/wireless implications | 2.1C / 13–15 | Quiz 9,11; post 3; assessment 4(a) |
| Switch, server, NIC, WNIC, WAP, repeater, router | 2.1C / 16–18 | Quiz 10,12; post 3; assessment 4(b) |
| Ethernet, collision sensing/detection and random retry; full-duplex distinction | 2.1C / 19–21 | Lab E; quiz 13–14; assessment 5 |
| Real-time/on-demand streaming, buffer and rate requirements | 2.1D / 22–24 | Lab C; quiz 15–16; post 4; assessment 6 |
| Internet/WWW; modem/PSTN/dedicated lines/cellular infrastructure | 2.1D / 25–26 | Quiz 17; post 5–6 |
| IPv4/IPv6, subnet purpose, device association, public/private/security, static/dynamic | 2.1E / 27–30 | Lab D; quiz 18–19; post 5; assessment 7 |
| URL and DNS, complete resource journey | 2.1E / 31–36 | Lab D; quiz 20; post 6; assessment 8 |

## Pedagogy and misconceptions

Use predict→trace→explain→change one condition. Keep topology, service model and transmission medium on different cards: a star can use either client-server or peer services. Use original coastal-centre scenarios throughout, then transfer to a library or clinic. Assign rotating navigator, tracer and challenger roles, but always collect an individual exit answer.

* “LAN means fast”: compare a slow local radio link and a fast inter-site fibre link; use geography/control, not a speed threshold.
* “Thin means small”: remove the server connection and ask where application processing occurs.
* “Public cloud means anyone reads it”: distinguish who can buy a service from who can access a file.
* “Star sends every frame everywhere”: introduce learned versus unknown MAC destinations without pretending a switch routes by hostname.
* “Mesh guarantees availability”: remove a single-homed leaf's edge; alternate backbone links cannot restore it.
* “Wireless uses no hardware”: label WNIC and WAP explicitly; radio waves still need interfaces.
* “Repeater boosts bandwidth”: distinguish restoring a signal from increasing available link capacity.
* “CSMA/CD is modern Wi-Fi”: keep shared half-duplex Ethernet, switched full-duplex Ethernet and Wi-Fi as separate cases; no live collision experiments.
* “Buffer fixes a low rate forever”: quantify net deficit and explain live latency.
* “IP is a person's permanent identity”: label interface, scope and lease; keep MAC/link roles separate.
* “Private is secure”: state exactly what global routing restriction does and does not protect; no exploitation exercises.
* “DNS downloads pages”: use separate hostname lookup, connection and resource-request cards.

## Differentiation and inclusive delivery

Provide pre-drawn networks, a terms/function matching sheet, /24 examples and a filled first buffer row. Learners without computers use the exact same input/output tables on paper. Do not make colour the only link/failure cue: cross failed links and label each node. HTML slides scroll without JavaScript, work by keyboard with JavaScript, include revealable answer checks, notes and print styling. Reading gives full prose alternatives to diagrams. Stretch tasks in practicals.md include weighted routes, finite buffers and TTL expiry, each with expected outcomes; do not drift into later protocol depth or cryptanalysis.

## Marking, safety and review

Use the separate original mark scheme and credit correct alternative wording. Distinguish a stated property from a contextual explanation. Log dominant errors by model, mechanism, units and consequence; reteach the two largest categories before a fresh-number retest. Quizzes sample all subpoints even where the summative assessment samples fewer. Validate local links and test reference implementations before class. Resource links are optional; core teaching never depends on a live video. Keep all original Topic 1 files unchanged.
