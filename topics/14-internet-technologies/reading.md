# Topic 14 — Protocols and switching

Original independent reading for 9618 2027–2029 version 3, §§14.1–14.2. Read in order. Paper 3 is Advanced Theory; the Python models reinforce reasoning, not a claim about Paper 4 questions.

## 1. 14.1 • Agree before exchanging

A network carries symbols, but two programs still need shared rules for interpreting them. A protocol fixes message formats, meanings and permitted sequences.

**Example.** A sensor sends 0031. Is it a temperature, a length or an identifier? Agree units, field layout and reply behaviour.

**Check.** Why is a common cable insufficient?

<details><summary>Feedback after thinking</summary>

It moves bits, not an agreed meaning or conversation.

</details>

## 2. 14.1 • A conversation has state

Order matters as well as syntax. A receiver may reject a correctly formatted message if it arrives before the required opening exchange.

**Example.** A toy service accepts HELLO then ITEM then END. ITEM before HELLO is not a valid session.

**Check.** What should an unexpected message do?

<details><summary>Feedback after thinking</summary>

Follow an agreed error rule rather than silently interpreting it as valid data.

</details>

## 3. 14.1 • Why layers?

Separate responsibilities so application designers can use a delivery service without implementing every network technology. Adjacent layers have interfaces.

**Example.** A file-transfer application can use the same transport service over Wi-Fi or Ethernet.

**Check.** Does layering remove all overhead?

<details><summary>Feedback after thinking</summary>

No. Headers, processing and interfaces cost resources; modularity is the benefit.

</details>

## 4. 14.1 • The four-layer map

For this syllabus use Application, Transport, Internet and Link. This is the four-layer TCP/IP view, not the seven-layer OSI model.

**Example.** Application data → transport unit → IP packet → link frame. At reception the processing order is reversed.

**Check.** Where do local frames belong?

<details><summary>Feedback after thinking</summary>

Link layer. Physical transmission is included in this four-layer view.

</details>

## 5. 14.1 • Application

Application protocols define the exchanges used by services, such as web resources, mail and file transfer. This is not merely the graphical user interface.

**Example.** A browser requests a resource using HTTP; another program can also speak HTTP without showing a browser window.

**Check.** Is HTTP a routing algorithm?

<details><summary>Feedback after thinking</summary>

No. It defines application-level request/response meanings.

</details>

## 6. 14.1 • Transport

Transport provides communication between application endpoints. TCP establishes a connection and supports reliable, ordered byte delivery using sequencing, acknowledgements and retransmission.

**Example.** IP may deliver data out of order. TCP can restore the byte stream before handing it to the application.

**Check.** Does every transport service promise reliability?

<details><summary>Feedback after thinking</summary>

No. UDP is a contrasting transport protocol; TCP is not the whole suite.

</details>

## 7. 14.1 • Internet

IP supplies logical addressing and delivery across interconnected networks. Routers use destination addresses and forwarding information to choose next hops.

**Example.** A packet for a remote host goes to a suitable next hop, not directly to that remote host’s link address.

**Check.** Does IP alone promise that data arrives?

<details><summary>Feedback after thinking</summary>

No. Best-effort delivery can lose, delay or reorder packets.

</details>

## 8. 14.1 • Link

The Link layer handles delivery over the current local connection, including framing and medium access appropriate to that technology.

**Example.** A router removes the incoming link frame and sends an IP packet inside a new frame on its outgoing link.

**Check.** Must one frame travel unchanged across the internet?

<details><summary>Feedback after thinking</summary>

No. Link encapsulation is for a hop; the next link may use another technology.

</details>

## 9. 14.1 • Encapsulation

Each layer wraps the higher-layer data with control information needed for its job. Some link formats also add a trailer.

**Example.** [Link [IP [TCP [HTTP data]]]] is a conceptual nesting, not a literal Python string sent by real networks.

**Check.** Why not let routers interpret every application message?

<details><summary>Feedback after thinking</summary>

Forwarding should not require understanding each application’s data format.

</details>

## 10. 14.1 • Trace a request

A client forms application data, passes it to transport, then IP, then the local Link layer. Routers forward toward the destination; the receiving host decapsulates.

**Example.** Client → R1 → R2 → server. R1 changes the local frame, not the meaning of the HTTP request.

**Check.** Where is a response generated?

<details><summary>Feedback after thinking</summary>

At the application server; it travels through the server’s stack and back through the network.

</details>

## 11. 14.1 • HTTP

HTTP expresses requests for resources and responses containing status information and optional content. It supports more than downloading an entire web page.

**Example.** A page can refer to other resources; fetching it may trigger further requests.

**Check.** Does HTTP itself display the page?

<details><summary>Feedback after thinking</summary>

No. The client application interprets received content and renders it if appropriate.

</details>

## 12. 14.1 • FTP

FTP is designed for transferring files between a client and a server, including uploading and downloading. It uses control exchanges and data transfer.

**Example.** A publishing tool uploads a permitted report to a managed server. That purpose differs from mail retrieval.

**Check.** Is FTP automatically confidential?

<details><summary>Feedback after thinking</summary>

No. Plain FTP does not supply confidentiality; use established secure services in real deployments.

</details>

## 13. 14.1 • SMTP sends mail

SMTP transfers outgoing mail from a client to a mail service and between mail servers. It is not the mailbox-reading protocol.

**Example.** Sender’s application → submission service → receiving mail server. These are sending/relay roles.

**Check.** Which protocol would not normally synchronise folders?

<details><summary>Feedback after thinking</summary>

SMTP. Mailbox access needs a retrieval/access protocol such as IMAP.

</details>

## 14. 14.1 • POP3 retrieves

POP3 accesses a mailbox to retrieve messages. A download-oriented workflow suits one main device; keeping server copies is possible.

**Example.** A client downloads a message and may later delete its server copy, depending on settings.

**Check.** Must POP3 always delete immediately?

<details><summary>Feedback after thinking</summary>

No. Avoid turning a common usage pattern into an unconditional protocol rule.

</details>

## 15. 14.1 • IMAP synchronises

IMAP supports working with server-held mailboxes and synchronising message state and folders across clients. Local offline caches can still exist.

**Example.** Mark a message read on a phone; another synchronised client can obtain the updated server state.

**Check.** Does IMAP replace SMTP for sending?

<details><summary>Feedback after thinking</summary>

No. Access and submission/relay are separate jobs.

</details>

## 16. 14.1 • Follow one email

Sending and reading are different journeys. Server-to-server SMTP delivers to a recipient mailbox; POP3 or IMAP provides the recipient’s access.

**Example.** Nila sends a timetable using SMTP. Arun reads on two devices using IMAP.

**Check.** Where would POP3 fit instead?

<details><summary>Feedback after thinking</summary>

Between Arun’s client and his mailbox service, not between the two mail servers.

</details>

## 17. 14.1 • BitTorrent

BitTorrent distributes files peer to peer: participants can obtain different pieces from multiple peers and upload pieces to others.

**Example.** A school shares a freely licensed science dataset. A peer need not possess the entire dataset before sharing pieces it has.

**Check.** Does peer to peer mean no coordination services exist?

<details><summary>Feedback after thinking</summary>

No. Peer discovery can involve supporting services; the data exchange is distributed.

</details>

## 18. 14.1 • Compare distribution

A single file server provides a clear central source but bears outgoing traffic. A swarm can share upload demand, depending on peers and availability.

**Example.** If nobody offers one required piece, many partial peers cannot magically reconstruct that missing content.

**Check.** Is BitTorrent always faster?

<details><summary>Feedback after thinking</summary>

No. Peer availability, connection rates and overhead matter.

</details>

## 19. 14.1 • Choose the purpose

Match the operation first: web resource HTTP; file transfer FTP; sending mail SMTP; download-oriented mailbox POP3; synchronised mailbox IMAP; peer distribution BitTorrent.

**Example.** A technician needs server-folder state across a laptop and phone: IMAP, with SMTP for outgoing messages.

**Check.** Why is saying email uses SMTP incomplete?

<details><summary>Feedback after thinking</summary>

It does not explain how the recipient accesses the stored messages.

</details>

## 20. 14.1 • Diagnose precisely

Layering narrows a fault description. A received application error response shows that some communication worked; it is not proof that every network function is healthy.

**Example.** A server returns resource-not-found. Replacing the local cable is not the first explanation to test.

**Check.** Can a successful link guarantee application success?

<details><summary>Feedback after thinking</summary>

No. Other layers or the requested resource may still fail.

</details>

## 21. 14.2 • Circuit switching

A circuit-switched service establishes a path with capacity reserved for a session, carries data, then releases it. The circuit may be logical rather than a separate physical cable.

**Example.** A reservation of 24 units on a 96-unit bottleneck admits four simultaneous sessions.

**Check.** What happens during silence?

<details><summary>Feedback after thinking</summary>

Reserved capacity is unavailable to other sessions in the simple fixed-reservation model.

</details>

## 22. 14.2 • Predictability and blocking

Reservation can support predictable capacity once established, but setup takes time and a session may be blocked when no suitable capacity remains.

**Example.** A fifth 24-unit call cannot start on that 96-unit bottleneck even if the first four are temporarily quiet.

**Check.** Does reserved capacity eliminate propagation delay?

<details><summary>Feedback after thinking</summary>

No. Signals still take time to travel; predictability is not zero delay.

</details>

## 23. 14.2 • Circuit applications

Traditional circuit-switched telephone services illustrate continuous reserved paths. Predictable sustained traffic can justify reservation overhead.

**Example.** A steady conversation benefits from consistent delivery timing; a bursty document fetch may waste reserved idle capacity.

**Check.** Is every modern voice call circuit switched?

<details><summary>Feedback after thinking</summary>

No. Voice over IP uses packets; application type does not determine implementation.

</details>

## 24. 14.2 • Packet switching

A message is represented by packets carrying payload and control information. Links are shared, with packets from different conversations interleaved.

**Example.** Three users each send a short burst instead of reserving three idle channels for the whole afternoon.

**Check.** Why include a destination?

<details><summary>Feedback after thinking</summary>

Forwarding devices need information identifying where the packet should go.

</details>

## 25. 14.2 • Split and label

A receiving system needs enough information to associate and order data. In the TCP example sequence information belongs to transport; IP addresses belong to the internet layer.

**Example.** Ten payload bytes with a four-byte capacity make payloads of 4, 4 and 2 bytes.

**Check.** Are packet numbers necessarily in every IP header?

<details><summary>Feedback after thinking</summary>

No. Our numbered envelopes are a teaching model of end-to-end reconstruction.

</details>

## 26. 14.2 • Header overhead

Small payloads can improve sharing granularity but require more headers for the same message. Payload size is not total packet size.

**Example.** Ten payload bytes, capacity four, toy header two: three envelopes transmit 10 + 3×2 = 16 bytes.

**Check.** What proportion is payload?

<details><summary>Feedback after thinking</summary>

10/16 = 62.5% in this deliberately simplified model.

</details>

## 27. 14.2 • Router forwarding

A router examines a destination address, consults its forwarding information, selects an outgoing link and forwards. It may buffer packets while a link is busy.

**Example.** R1 reaches D through R2. It sends toward R2; it does not need to know the meaning of D’s email.

**Check.** What if a queue is full?

<details><summary>Feedback after thinking</summary>

Packets may be dropped; recovery is a higher-layer responsibility if required.

</details>

## 28. 14.2 • A network trace

Packets can take different routes when forwarding choices change. They can also all take the same route. Neither outcome is guaranteed universally.

**Example.** Packet 0: A–B–D. Packet 1: A–C–D after a link change. The second might arrive first.

**Check.** Must a router choose a physically shortest path?

<details><summary>Feedback after thinking</summary>

No. Policy, metrics and current forwarding information affect the choice.

</details>

## 29. 14.2 • Store, wait, forward

Store-and-forward models receive a packet before forwarding it. Transmission, propagation, processing and queueing are distinct contributions to delay.

**Example.** A full queue can delay a short packet longer than an idle but longer route would.

**Check.** Is variable delay a fault in the arithmetic?

<details><summary>Feedback after thinking</summary>

No. Shared demand changes queue waiting; real paths also have different characteristics.

</details>

## 30. 14.2 • Reassemble and recover

Destination endpoint software uses ordering information, deals with duplicates and detects missing data. A reliable transport can acknowledge and retransmit as needed.

**Example.** Receive 2, 0, 1: reorder by sequence. Receive 0, 2 only: do not silently pretend the message is complete.

**Check.** Does the last router repair every lost packet?

<details><summary>Feedback after thinking</summary>

No. End-to-end reliability in the TCP example is supplied by transport endpoints.

</details>

## 31. 14.2 • Resilience with conditions

Alternative routes can allow communication after a link failure, provided a usable path exists and forwarding adapts. This is not a promise against every failure.

**Example.** Removing B–D still permits A–C–D. Removing both routes to D disconnects it.

**Check.** Can packet switching guarantee delivery through a partition?

<details><summary>Feedback after thinking</summary>

No. There must still be a functioning route and usable resources.

</details>

## 32. 14.2 • Sharing has trade-offs

Packet switching suits bursty mixed traffic and shares spare link capacity. It also adds per-packet overhead and can suffer variable delay, reordering and loss.

**Example.** A busy shared link queues packets from a large download alongside a small web request.

**Check.** Does no reserved circuit mean infinite capacity?

<details><summary>Feedback after thinking</summary>

No. Link rate, buffers and processing remain finite.

</details>

## 33. 14.2 • Choose in context

Compare demand, timing, setup, efficiency, resilience and control overhead. Avoid declaring a switching method universally superior.

**Example.** For occasional sensor reports, shared packets avoid reserving mostly idle paths. For fixed sustained service, guaranteed capacity may matter more.

**Check.** What extra fact could change the recommendation?

<details><summary>Feedback after thinking</summary>

A strict latency/jitter requirement, reliability requirement or changed traffic pattern.

</details>

## 34. Synthesis • One end-to-end explanation

Application protocols supply meaning; transport serves application endpoints; IP and routers carry packets across networks; Link moves frames on each hop.

**Example.** An IMAP session can use TCP over IP on a packet-switched internet. These are complementary descriptions, not alternatives.

**Check.** Is packet switching a fifth TCP/IP layer?

<details><summary>Feedback after thinking</summary>

No. It describes how traffic uses network resources.

</details>

## 35. Synthesis • Model and evidence

A model exposes selected rules and omits others. Passing tests supports those rules for tested cases, not a claim to implement the internet.

**Example.** Our route finder minimises hop count; numbered envelopes reject incomplete sets; reservation arithmetic ignores setup delay.

**Check.** What would a convincing evaluation include?

<details><summary>Feedback after thinking</summary>

A normal case, boundary case, invalid case and an explicit limitation tied to the model.

</details>

## 36. Next steps • Explain, test, reflect

Use the reading, original questions and practicals to practise explanations with causal links. Keep assessed answers separate from public feedback.

**Example.** Complete the 40-mark assessment, use the separate guidance, then revise one weak explanation in a new context.

**Check.** Where is the authoritative scope?

<details><summary>Feedback after thinking</summary>

Cambridge 9618 2027–2029 version 3, sections 14.1–14.2. Paper 3 is Advanced Theory; Paper 4 is Practical.

</details>

## Worked model: rebuilding one message

Take the byte string ABCDEFGHIJ. A four-byte payload capacity makes three envelopes: (0,3,ABCD), (1,3,EFGH), (2,3,IJ). The middle field states the total expected envelope count. Arrival order 2,0,1 still produces ABCDEFGHIJ after sorting by sequence. Arrival order 2,0 is incomplete, not a shorter valid message. Our strict model rejects duplicate sequence numbers; real reliable transports handle duplicate traffic rather than simply raising a Python error. A real TCP stream uses byte sequence numbers, not this envelope schema. IP forwarding and endpoint reconstruction remain different jobs.

With two overhead bytes per toy envelope, wire size is 16 bytes. Increasing capacity to five reduces it to two envelopes and 14 bytes, but that arithmetic ignores real headers, acknowledgements, setup, retransmissions and link limits. It is evidence about this model only.

## Worked decision: reserve or share?

A bottleneck has 96 capacity units and each circuit needs 24. Four circuits fit. A fifth is blocked until capacity is released even if existing sessions are silent. Packet traffic can use idle opportunities without a fixed per-session reservation, but bursts can coincide and queues can fill. For occasional weather reports, sharing is plausible; for a guaranteed constant-rate service, predictable reserved capacity may justify idle periods. Packet networks can also implement quality-of-service mechanisms: the classroom contrast is not a claim that all packet services are identical.

## Vocabulary and precision

A protocol is a set of communication rules; a protocol suite is a cooperating collection. A layer is a responsibility boundary, not necessarily a separate physical device. A router forwards between networks; the destination application interprets the service data. Encapsulation adds metadata; decapsulation interprets and removes it. A frame is local-link packaging; an IP packet supports internetwork delivery. A TCP connection is logical and does not reserve a circuit through every router. Bandwidth, latency and jitter describe different properties: capacity, delay and variation in delay. A peer can both consume and supply content. A queue absorbs temporary demand but cannot create capacity.

## Retrieval practice without notes

Draw the four layers at both hosts and put two routers between them. Trace an HTTP request and its response. Label where link frames change. Now replace HTTP with an IMAP conversation without changing the lower-layer explanation. Finally remove a link and state the conditions under which an alternative path helps. Explain why SMTP, IMAP, TCP, IP and packet switching can all describe different aspects of one mail service without being interchangeable names.

## Scope, sources and safe use

See [resources](resources.md) for primary documentation and official Cambridge links. All explanations and exercises here are original; no official questions, schemes or syllabus prose are reproduced. Plain protocol names do not imply a secure deployment recommendation. Labs use synthetic in-memory data only: no sockets, credentials, packet capture, scanning or downloaded content. No timing prediction, real routing convergence, TCP implementation, peer discovery or real mail server is simulated. Public answers and notes must be removed from closed handouts.

## Four original diagrams for retelling

### Diagram 1 — layer responsibilities

|Layer|Distinct responsibility|
|---|---|
|Application|Service exchange meanings|
|Transport|Application endpoint service|
|Internet|Delivery across networks|
|Link|Current local-hop delivery|

### Diagram 2 — packaging at hosts and a router

~~~text
Sender: application → TCP → IP → frame
Router: frame → IP → new frame
Receiver: frame → IP → TCP → application
~~~

### Diagram 3 — mail roles

~~~text
Sender client --SMTP--> sending server --SMTP--> recipient server
Recipient server <--IMAP or POP3--> recipient client
~~~

Submission/relay and mailbox access are distinct roles, even if one service provider supplies both.

### Diagram 4 — alternative routes

~~~text
      B
    /   \
   A     D
    \   /
      C
~~~

Removing B–D leaves A–C–D. Removing both links into D leaves no path. This undirected conceptual drawing does not assert measured delay or automatic convergence. The Python graph must list each intended directed edge explicitly.
