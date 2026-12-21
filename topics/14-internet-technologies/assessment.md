# Topic 14 — Original 40-mark assessment

Independent Cambridge-style practice, not an official paper or prediction. Newly written scenarios and questions for 9618 2027–2029 version 3 §§14.1–14.2; Paper 3 Advanced Theory. Suggested time: 50 minutes. Show arithmetic. No reading, notes, tests or marking guidance. Distribute this file alone, not public answers.

## Q1 — Agreements and layers [6]
A museum sensor sends 0175. Every character arrives but the control program interprets the value incorrectly.
(a) Explain two agreements other than the physical connection that could prevent different interpretations. [4]
(b) Explain one benefit of implementing communication as a layered stack. [2]

## Q2 — A request across networks [8]
A laptop requests a resource using HTTP over TCP/IP, along laptop → router R → router S → server.
(a) Name the four syllabus TCP/IP layers in sender processing order. [2]
(b) Describe each layer’s distinct role in this exchange. [4]
(c) Explain what happens to Link packaging at R and how the destination obtains application data. [2]

## Q3 — Services and purpose [8]
Volunteers maintain a website, send announcements, read mail on multiple devices and share a freely licensed archive.
(a) State protocols for requesting a web resource and transferring a file between a client and a file server. [2]
(b) Identify the protocol for mail-server relay and explain why it is not used to synchronise recipient mailbox folders. [2]
(c) Compare POP3 and IMAP for a phone-and-laptop user, including a qualification about a common oversimplification. [2]
(d) Explain BitTorrent archive distribution and a condition preventing completion despite many peers. [2]

## Q4 — Reserve or share [8]
Capacity is 120 units. Each circuit reserves 30 units throughout its session. Five sessions request service simultaneously.
(a) Outline circuit-switching phases. [2]
(b) Calculate admitted and blocked sessions. State what happens to reserved capacity during silence. [2]
(c) Give a circuit-switching benefit and drawback, each linked to a traffic pattern or service need. [2]
(d) Another service sends brief reports with long idle periods. Recommend a switching method with one explained benefit and one cost/condition. [2]

## Q5 — A changed network [10]
A toy model splits a 14-byte message into payloads of at most 5 bytes; each envelope adds a fixed 2-byte header. Envelopes are numbered from zero and state the total expected count. Ignore other overhead. Network routes initially include A–B–D and A–C–D. Forwarding can change after failure.
(a) Calculate envelope count and transmitted bytes before any loss/retries. [2]
(b) Explain how a router chooses a next hop and why it may queue an envelope. [3]
(c) Envelopes 2 and 0 arrive, but not 1. Explain reconstruction and how reliable endpoint transport can address the problem. [2]
(d) B–D fails. Explain a possible packet-switching resilience benefit, a necessary condition, and a cause of different packet delays. [3]

**End. Total 40 marks.**
