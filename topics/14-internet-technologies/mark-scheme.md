# Topic 14 — Original marking guidance, 40 marks

For this pack’s original assessment only; not an official Cambridge scheme. Credit accurate equivalents and diagrams; no duplicate credit within a part, no fractional marks. Causal credit needs a linked mechanism, not unsupported adjectives. Record a reason for disputed credit and moderate samples.

## Q1 [6]
(a) Any two distinct agreements, one for each agreement and one for its effect (max 4): units/scaling prevents metres-versus-centimetres interpretation; field boundaries establish which digits belong to which value; encoding establishes symbols; semantics/range identifies quantity and valid values. Do not double-count units and vague “same meaning” as separate agreements. Faster wire alone earns none. [4]
(b) Responsibility separated behind an interface [1]; resulting reuse/replacement/modular testing/interoperability consequence [1]. “Makes it better” earns none. [2]

## Q2 [8]
(a) Application → Transport → Internet → Link: 2 for all correctly ordered; 1 for all names with order error or three in correct relative order; 0 otherwise. OSI seven-layer list is not full credit. [2]
(b) One each: Application defines HTTP request/response meaning; Transport/TCP supplies application-endpoint reliable ordered byte service; Internet/IP provides logical addressing and cross-network delivery; Link supplies framing/local-hop delivery. Repeating “sends data” earns no distinct roles. [4]
(c) Remove incoming Link packaging and create outgoing packaging at R [1]; destination decapsulates/processes up the stack to the application [1]. Same unchanged frame end to end does not earn the first. [2]

## Q3 [8]
(a) HTTP; FTP, one each. Secure variants can earn credit if the base application role is unambiguous; no deployment recommendation is required. [2]
(b) SMTP [1]; mailbox-folder access/synchronisation is a different role handled by IMAP rather than SMTP [1]. [2]
(c) IMAP supports shared server-held state/folders versus POP3’s common download-oriented use [1]; POP3 can retain copies or IMAP can cache offline [1]. Acronyms alone earn none. [2]
(d) Pieces obtained from peers who can also upload pieces [1]; required piece unavailable/no functioning source prevents completion [1]. [2]

## Q4 [8]
(a) Establish/reserve before communication [1]; transfer then release resources [1]. Transfer alone is insufficient. [2]
(b) Four admitted, one blocked [1]; silent reservation stays unavailable to others in this model [1]. [2]
(c) Predictable reserved capacity linked to sustained/time-sensitive service [1]; idle reservation waste for bursts, setup delaying short sessions or blocking when reservations fill, linked to need [1]. “No delay” is incorrect. [2]
(d) Packet switching with linked idle-sharing efficiency for bursts [1]; header overhead, variable queue delay/loss or need for functioning routes/resources [1]. Unexplained “faster” earns none. [2]

## Q5 [10]
(a) Three envelopes, payload lengths 5,5,4 [1]; 14+3×2=20 bytes [1]. If count is wrong, allow the arithmetic-method mark for consistent payload + count×header. [2]
(b) Destination address examined [1]; forwarding information selects outgoing next hop/link [1]; busy link/contention requires buffering/queueing [1]. No requirement for physically shortest route or application interpretation. [3]
(c) Missing sequence 1 means absent payload; sorting cannot invent it [1]; endpoint detection/acknowledgement-based recovery causes retransmission if reliability is required [1]. Exact TCP mechanism not required; “router puts all packets back” insufficient. [2]
(d) Alternative A–C–D can be used [1]; requires functioning route and adapted forwarding/resources [1]; variable queue occupancy, changed path/propagation, processing or transmission conditions can vary delay [1]. No guarantee against every failure. [3]

## Feedback
Maxima 6+8+8+8+10=40. Report strengths by §14.1/§14.2, not invented grade boundaries. For a lost explanation mark, ask for a scenario-linked “because”, then change the scenario to check transfer. Tests cannot assess prose or diagrams. Keep this public guidance out of closed handouts.
