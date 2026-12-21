# Topic 2 original summative assessment

Cambridge-style classroom practice, NOT an official Cambridge paper. 9618 (2027–2029 v3), section 2.1, Paper 1 theory. 40 marks, suggested 60 minutes, no calculator. All scenarios and wording are original. Use written explanations and diagrams; no computer required. Teacher marking guidance is separate in mark-scheme.md. Do not distribute it with the task sheet.

A coastal field centre has twelve desktop computers, roaming tablets, a shared printer and a remote research station 80 km away. The local building uses a switch-based star. Two backbone routes link it to the remote station. Researchers watch a live camera and request stored recordings from a hosted service.

## 1 — Organising services [6]
(a) Distinguish the centre's LAN from the WAN linking the stations, referring to geography or control. [2]
(b) Explain one advantage of a client-server model for shared observations, and one drawback compared with direct peer sharing. [4]

## 2 — Clients and cloud [4]
(a) Explain why a thick rather than thin client is useful on a boat with unreliable connectivity. [2]
(b) Distinguish a public cloud from a private cloud. State one risk the centre should evaluate before using either. [2]

## 3 — Links and topology [6]
(a) Draw a labelled star showing computers A and B connected to switch S. Trace a known unicast frame A→B. [2]
(b) Explain the different consequences of one computer's cable failing and the central switch failing. [2]
(c) The backbone has a partial mesh. Explain why it can improve availability but cannot guarantee every endpoint survives every single link failure. [2]

## 4 — Media and hardware [6]
(a) Recommend a medium for roaming tablets and a different medium between buildings near electrically noisy machinery. Justify each. [4]
(b) Distinguish the role of a WAP from that of a router in this network. [2]

## 5 — Shared Ethernet [4]
An old half-duplex shared Ethernet segment is retained in a teaching room. Explain how two stations can collide despite listening first and describe how they respond before retrying. Contrast this with modern full-duplex switched Ethernet.

## 6 — Streaming [4]
A player begins with 6 Mbit buffered. Each second 3 Mbit arrives before playback attempts to consume 4 Mbit. If insufficient data exists, that second stalls and consumes nothing. Ignore overhead and buffer capacity.
(a) Give the buffer levels after seconds 1, 2 and 3, and identify the first stalled second. [2]
(b) Explain one benefit and one disadvantage of increasing the initial buffer for a live camera stream. [2]

## 7 — IP configuration [6]
(a) State the bit lengths and conventional written forms of IPv4 and IPv6 addresses. [2]
(b) Explain why 192.168.40.23/24 regards 192.168.41.90/24 as outside its subnet and what network device is normally needed to forward data there. [2]
(c) A tablet has a dynamically allocated private IPv4 address. Explain these two descriptions and why the private address alone is not a complete security control. [2]

## 8 — Locating a resource [4]
For https://data.example.org/reports/tide.html?day=2#chart:
(a) Identify the hostname and the resource path. [1]
(b) Explain DNS's role and two subsequent actions needed to retrieve the resource. [3]

Total: 40 marks. Check that each explanation links a technical mechanism to the given situation.
