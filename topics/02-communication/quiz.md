# Formative checks — section 2.1

Original questions; not Cambridge past-paper extracts. Attempt the relevant block before reading the teacher key. Each item is a discussion check, not a predicted examination mark.

## L1 — Organisation
1. Two laboratories 80 km apart each have a building network. Classify the local and inter-site networks and give one reason for each.
2. Three researchers want temporary direct file sharing. Name a suitable service model and one drawback as membership grows.
3. Why is a thin client a poor choice for processing observations during a boat trip with unreliable connectivity?
4. A provider's public cloud holds restricted research records. Explain why “public” does not imply public read access; give one cost/management risk.

## L2 — Paths
5. Sketch a star with A,B,C and S. Trace a known unicast A→C; state the effect of failing B's cable versus S.
6. A full mesh has five nodes. How many undirected links? Why is the answer not 20?
7. A bus backbone fails. Contrast this with one leaf cable failing in a star.
8. Building stars are joined by a partial mesh. Name this overall arrangement and explain why a mesh does not guarantee every host remains connected after any failure.

## L3 — Media and equipment
9. Choose media for mobile tablets and a long inter-building run beside heavy electrical equipment. Justify each without saying only “faster”.
10. Match functions to devices: forward between IP networks; bridge wireless clients to LAN; regenerate a signal; provide link interface; offer central files.
11. When can a terrestrial microwave link be unsuitable? Give a satellite alternative and one disadvantage without claiming all satellites have equal delay.
12. Why is a household “router” not evidence that WAP, switch and modem mean the same thing?

## L4 — Access and applications
13. Two half-duplex Ethernet stations sense idle then collide. Explain how this is possible and outline the response.
14. Why is the same collision explanation inappropriate on a switched full-duplex Ethernet link?
15. A live stream buffers for 10 seconds. State a benefit and a cost; contrast a stored on-demand stream.
16. A player has 8 Mbit buffered and receives 3 Mbit/s while playing 5 Mbit/s. In the stated arrival-before-playback model, after which successful second is the buffer first zero? What happens in the next second?

## L5–L6 — Internet and names
17. Distinguish Internet from WWW. Explain one access role for a modem, a dedicated line or a cellular network.
18. Compare 192.168.40.23/24 with 192.168.41.23/24. Does subnet membership prove access permission?
19. State IPv4/IPv6 lengths and usual notation; explain why dynamic and private describe different properties.
20. Identify the hostname and path in https://data.example.org/reports/tide.html?day=2#chart. What does DNS return, and what must happen after resolution?

---
## Teacher key — hide during retrieval

1. Building LAN: limited site/organisational control. Inter-site WAN: links networks over greater distance/provider infrastructure; not defined solely by speed.
2. Peer-to-peer; peers request and supply files. Distributed permissions/backups/version consistency or unavailable peers become harder to manage.
3. Heavy server processing/storage dependency would interrupt work when disconnected; thick client supports local work at higher local cost.
4. Public describes provision to multiple customers, not file permissions. Credit recurring charges, provider/connectivity dependence, responsibility allocation or data location, with consequence.
5. A,S,C for learned destination; B cable isolates B, S failure affects the star. Unknown destination may be flooded, so “always only to C” is too strong.
6. 5×4/2=10. Each pair has been counted twice in 20.
7. Shared backbone failure may disable the segment; star leaf failure normally isolates that leaf.
8. Hybrid. A host with a single access link can still be isolated; alternative routes must actually remain and routing adapt.
9. Wi-Fi/radio gives mobility; range/interference planning required. Fibre carries light and resists electrical interference; termination/transceivers cost more.
10. Router; WAP; repeater; NIC/WNIC as appropriate; server. Switch forwards frames within LAN using learned destination/port information.
11. Obstructed line of sight or alignment/weather limitations. Satellite for remote coverage; cost or service/orbit-dependent delay/weather effects. Radio itself includes a range of frequencies.
12. One enclosure combines different functions; e.g. WAP bridges wireless links, router chooses next network hop, modem adapts signals to an access service.
13. Propagation delay permits both to begin before the other's signal arrives. Detect while transmitting, stop/signal collision, choose random backoff and retry; listening reduces but does not eliminate collisions.
14. Separate full-duplex point-to-point links do not share the old collision domain; CSMA/CD is not used there. Wi-Fi avoidance is different.
15. Buffer absorbs uneven arrivals, but adds live delay. Stored material usually supports seeking/replay; live controls vary by service.
16. Net −2 each successful second: 6,4,2,0 after seconds 1–4. Second 5 has only 3 and stalls (consume nothing in this model).
17. Internet is network infrastructure; WWW is linked web resources/service on it. Modem converts for access medium; dedicated line offers contracted link/capacity; cellular base station connects through operator network. A valid explained example earns credit.
18. Different /24 prefixes; a router is needed between subnets. Prefix comparison alone cannot establish host existence, routing success or permission.
19. IPv4 32 bits/four decimal octets; IPv6 128 bits/hexadecimal colon groups with zero-compression rules. Dynamic concerns time-limited allocation; private concerns scope/non-global routing. A dynamic address can be private or public.
20. data.example.org; /reports/tide.html. DNS resolves hostname to address records (possibly cache/resolver hierarchy); client still connects and requests the resource. Query is day=2; fragment chart is handled by client.
21. 
