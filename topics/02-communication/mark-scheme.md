# Teacher marking guidance — Topic 2

Original local rubric, not an official Cambridge mark scheme. Total 40. Credit technically correct equivalents and labelled diagrams; do not demand exact phrases. Award each numbered point at most once. No negative marking. Error carried forward (ECF) applies only where stated. Local attainment bands are teaching decisions, not Cambridge thresholds.

| Item | Marks | Award guidance |
|---|---:|---|
| 1(a) | 2 | 1 for LAN as local/site-limited network with relevant control/geography; 1 for WAN connecting networks over larger distance, often via provider links. No mark for speed alone. |
| 1(b) | 4 | 1 for valid central service advantage + 1 linked consequence, e.g. central access control gives consistent permissions on observations; 1 for drawback + 1 consequence, e.g. server/link failure interrupts many clients unlike available peer copies. Do not award four for two unexplained labels. |
| 2(a) | 2 | 1 substantial local application processing/data; 1 continuing boat analysis when server link is lost. Physical size does not earn credit. |
| 2(b) | 2 | 1 for contrast: public provider serves multiple customers versus private cloud dedicated to one organisation; 1 for relevant risk such as connectivity dependence, recurring cost, data governance or access/backup responsibility. Public does not mean records are openly readable. |
| 3(a) | 2 | 1 correct A–S and B–S links with labels; 1 trace A→S→B for known unicast. Accept arrow annotation on same diagram. |
| 3(b) | 2 | 1 leaf cable failure normally isolates that host; 1 central S failure disrupts its star. Do not require an unsupported claim that remote Internet infrastructure also fails. |
| 3(c) | 2 | 1 alternative route can carry traffic after some link failures; 1 limitation such as single access link can still isolate a host or no remaining route in some failure. “Always works” cannot earn limitation mark. |
| 4(a) | 4 | 1 Wi-Fi/radio + 1 mobility/no cable to moving tablet; 1 fibre + 1 immunity to electromagnetic interference near machinery (or justified long-run capacity argument). Copper without addressing noise does not meet the stated recommendation. |
| 4(b) | 2 | 1 WAP bridges wireless clients onto LAN; 1 router forwards packets between IP networks/chooses next hop. “Both connect devices” is insufficient. |
| 5 | 4 | 1 propagation delay allows simultaneous start before signals are heard; 1 detect collision during transmission then stop/signal; 1 random backoff then retry (not guaranteed collision-free); 1 full-duplex switched point-to-point links do not use CSMA/CD. Max 3 without the contrast. |
| 6(a) | 2 | 1 all first three levels 5,4,3 Mbit; 1 first stall at second 7. Continued levels 2,1,0,3; stalled step consumes nothing. No ECF needed for independent stall mark if correctly derived from the stated model. |
| 6(b) | 2 | 1 absorbs arrival variation/delays a stall; 1 adds latency to live view. Do not credit permanent cure for a sustained rate deficit. |
| 7(a) | 2 | 1 IPv4: 32 bits and four decimal octets; 1 IPv6: 128 bits and colon-separated hexadecimal groups. Both length and notation required within each point. |
| 7(b) | 2 | 1 first 24 bits differ (third octet 40 vs 41) under /24; 1 router/default gateway forwards between these networks. |
| 7(c) | 2 | 1 dynamic means leased/allocated for a period AND private means not globally routed/reusable in separate networks; 1 private addressing alone does not enforce protection, e.g. local threats, permitted connections or need for firewall/authentication. No credit for dynamic means every packet changes address. |
| 8(a) | 1 | Both data.example.org and /reports/tide.html. Do not include scheme, query or fragment in hostname or path. |
| 8(b) | 3 | 1 resolve hostname to address record via cache/resolver; 1 connect to selected server address using suitable transport; 1 send web request for path/resource (then receive response). DNS does not download the page. Do not demand cryptographic details. |

Sum by question: 6+4+6+6+4+4+6+4=40.

## Feedback protocol

Code mistakes as model selection, mechanism, contextual consequence, units or calculation. Ask the student to correct one answer with a labelled diagram and one with a because-clause. Suggested local mastery target: at least 30/40 AND no unresolved confusion of switch/router, DNS/HTTP, or private/secure; this is not an examination grade. After reteaching, use fresh addresses/rates and a different failure edge rather than memorising this rubric.

## Coverage audit

Questions 1–2 sample organisation, clients and clouds; 3 topology and route resilience; 4 media/devices; 5 Ethernet; 6 streaming; 7 addresses/subnets/allocation; 8 URLs/DNS. Bus versus hybrid, microwave/satellite, access infrastructure and Internet/WWW are additionally checked in quiz.md and post-class.md. The assessment is a sample, not a claim every subpoint has its own summative mark.
