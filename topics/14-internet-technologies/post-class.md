# After Topic 14 — consolidation and transfer

Original work. 35 minutes core plus optional practical extension. Answer first, then use feedback to annotate corrections in another colour.

1. (6 min) Trace an IMAP request from a laptop to a remote mail server across two routers. Name all four TCP/IP layers at the hosts and distinguish router forwarding from endpoint processing.
2. (5 min) Explain why TCP reliability does not turn a packet-switched network into circuit switching.
3. (5 min) A 13-byte message uses toy payload capacity 5 and fixed header cost 3. Find packet count and transmitted bytes. Explain one excluded overhead.
4. (5 min) Arrivals have sequences 2,0 with expected total 3. Explain why sorting is insufficient and what a reliable transport may do.
5. (7 min) Recommend a switching method for occasional short sensor reports from many devices. Give one benefit and two costs or conditions. Change the traffic to a steady guaranteed-rate session; explain why the choice might change.
6. (7 min) Compare SMTP, POP3, IMAP and BitTorrent by purpose rather than spelling out their names. Correct: “POP3 must delete all server copies; IMAP cannot work offline; BitTorrent always has every piece available.”

## Feedback and self-review
1. Application forms IMAP request; Transport (TCP example) provides endpoint stream service; Internet/IP adds network addressing; Link frames for local transmission. Routers inspect destination/forwarding information, replace per-hop Link packaging and send on. Destination processes upward to IMAP and generates a response through its own stack. Do not say routers synchronise mail folders.
2. A TCP connection is endpoint state supporting ordered reliable bytes. Packet links remain shared; no dedicated end-to-end capacity is reserved merely by using TCP.
3. ceil(13/5)=3 envelopes; 13+3×3=22 bytes. Replies, retransmissions, setup or Link trailers are excluded. Do not pad the final payload unless the model states padding.
4. Sequence 1 is absent; sorting cannot invent it. A reliable endpoint can detect missing data and request/cause retransmission. The strict lab raises ValueError instead and implements no recovery.
5. Packet switching shares idle opportunities, suitable for bursts. Headers cost space; queues can cause variable delay/loss; working alternative routes are needed for failure resilience. Reservation may suit sustained guaranteed capacity but incurs setup and idle waste. No absolute winner without requirements.
6. SMTP sends/relays; POP3 retrieves, often download-oriented; IMAP manages server mailbox state across clients; BitTorrent distributes pieces peer to peer. POP3 can retain copies; IMAP clients can cache; missing swarm pieces prevent completion.

## Transfer and reflection
Run labs 3 and 4 in a separate work folder. Add one missing-packet test and one disconnected-graph test before looking at the reference. Write: “My result supports ___ under assumptions ___; it does not establish ___.” Reattempt your weakest formative check tomorrow without notes. See the separate original assessment and marking guidance for a timed theory check. Public feedback is not a secure answer store.
