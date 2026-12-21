# Topic 14 — Five safe Python modelling labs

Original practice for §§14.1–14.2. Paper 3 is Advanced Theory; Paper 4 is the programming Practical. Use a supported Python installation with Python 3.10-compatible syntax; standard library only. No network access, credentials, capture, sockets, external data or downloads. Work in a separate folder so the reference remains intact.

## Run and evidence
Copy starter.py to a separate work folder as solutions.py and copy test_solutions.py alongside it. Run:

~~~sh
python3 -m unittest -v test_solutions.py
~~~

For reference verification run that command inside this topic folder without replacing solutions.py. The starter intentionally raises NotImplementedError. Passing 28 test methods checks selected contracts, not complete coverage, networking interoperability or prose. For each lab submit code, a hand trace made before running, observed output, one extra boundary test and one limitation. Do not claim these models send traffic.

## Lab 1 — Layer and service classifier (35 minutes, §14.1)

Implement layer_trace and protocol_for. layer_trace accepts non-empty text and returns nested tuples with Link outermost, then Internet, Transport, Application, then the original text. Reject non-text and empty text with ValueError. This nesting is conceptual; it is not a byte encoding or a real header. protocol_for maps exactly web_resource→HTTP, client_server_file→FTP, send_mail→SMTP, download_mail→POP3, sync_mailbox→IMAP, peer_file→BitTorrent; reject other purposes, including generic email. It does not decide which service is secure or available.

**Predict:** write the tuple for GET and name the protocols needed for sending mail then reading it on two devices. **Implement:** validate inputs before lookup. **Check:** tests 01–05. **Challenge:** add a conversational-state validator for HELLO, zero or more ITEM, END. Reject ITEM before HELLO, repeated HELLO and trailing data; add your own tests. **Feedback:** the mail answer is SMTP plus IMAP. Ambiguous purposes need refinement rather than a guessed protocol. Explain why abstraction helps swap Link implementations.

## Lab 2 — Mail state and snapshots (35 minutes, §14.1)

mailbox accepts an initial dictionary of text message IDs to boolean read flags, plus a sequence of (action,key) pairs. Supported actions: ('read', existing_id) marks the server item read; ('sync',None) replaces the synchronised view with current server read IDs; ('download',None) takes a separate snapshot of current server read IDs without deleting server copies. Return three sets: server read IDs, synchronised read IDs, downloaded read IDs. Before either view has been populated it is empty. Copy the initial dictionary; never mutate caller data. Invalid dictionary field types or unknown actions/IDs raise ValueError. Input operations are assumed well-formed pairs; malformed pair unpacking may also raise Python errors.

**Predict:** start m=False, download, read m, sync. **Expected:** ({'m'},{'m'},set()). The downloaded view is a snapshot, not a live alias. **Check:** tests 06–09. **Challenge:** add an explicit refresh action and tests showing that it updates only the selected view. **Reflection:** this is not an implementation of POP3 or IMAP, nor a complete cache model. It isolates server state versus a snapshot; POP3 may retain server copies and IMAP clients may cache offline. Sending is not modelled and still needs SMTP in the conceptual explanation.

## Lab 3 — Packet envelope and reconstruction (45 minutes, §14.2)

Use the supplied frozen Packet(sequence,total,payload). packetise accepts bytes and a strictly positive integer payload capacity (booleans are not accepted as integers); split into slices, number from zero, store the total count in every envelope, return [] for empty bytes. reassemble accepts an iterable of Packet values. [] means the empty message. Otherwise require a positive integer common total, integer sequence in [0,total), unique sequences and non-empty bytes payloads. Reject inconsistent totals, duplicates, missing sequences and malformed values with ValueError. Return payloads concatenated in sequence order. This strict model cannot identify mixed messages with matching sequence metadata; real systems need conversation identification and more.

wire_size returns payload byte count plus one fixed header cost per envelope. Header is a non-negative integer, not a bool. Empty data gives zero; invalid capacity is still rejected. No transport acknowledgements, setup, retries or Link overhead is included.

**Predict:** ABCDEFGHIJ at capacity 4, then reverse arrival. **Expected:** three envelopes and exact original reconstruction; header 2 gives 16 bytes. Capacity 5 gives 14 bytes. **Check:** tests 10–20. **Challenge:** add an explicit message ID and test mixed-conversation rejection. **Explain:** these envelope numbers are not a claim about IP sequence fields or real TCP segment boundaries. Missing data raises an error, not an automatic retransmission.

## Lab 4 — Fewest-hop routing (40 minutes, §14.2)

shortest_route takes a directed, unweighted adjacency dictionary, source and destination. All nodes are text keys; every neighbour collection is a list or tuple naming known nodes, including sinks as explicit keys. Endpoints must exist. Return a list for a fewest-hop path, including endpoints; same endpoint returns [source]. Return None if disconnected. Neighbour-list order resolves ties. Invalid graph/endpoints raise ValueError. Do not mutate the graph.

**Predict:** A:[B,C], B:[D], C:[D], D:[]. Route A→D is A,B,D. Remove B→D: A,C,D survives. Remove both links into D: None. **Implement:** breadth-first search with a queue and visited set; mark nodes when enqueued to avoid cycles. **Check:** tests 21–25. **Challenge:** create three topologies and compare hop counts before/after a failure without modifying the reference input. **Explain:** directed links are not automatically bidirectional. Real routers use forwarding information, metrics and policy; this global model has no congestion, bandwidth weights, route convergence, queues or timing predictions.

## Lab 5 — Reservation and sharing argument (35 minutes, §14.2)

circuit_budget(capacity,per_session,requested) accepts positive integer capacity and reservation, and a non-negative integer request count; reject bools, floats and invalid ranges. Model identical simultaneous circuit requests across one bottleneck. Return (admitted,blocked,unused_capacity). admitted=min(requested,capacity//per_session). Every admitted circuit reserves its full allowance even during silence.

**Predict:** (96,24,5) gives (4,1,0); (10,3,2) gives (2,0,4); reservation 11 on capacity 10 admits none. **Check:** tests 26–28. **Challenge:** write a separate release/admit state model and specify invariants 0≤used≤capacity. **Explain:** this is reservation arithmetic, not a packet throughput simulator. It ignores setup/release delay, multiple bottlenecks, variable reservation sizes and service quality. Recommend sharing for bursty reports, but name queue delay and overhead as costs; do not infer infinite throughput from unused circuit capacity.

## Teacher evidence rubric (per lab, 10 diagnostic points)
2 contract/input checks; 2 correct normal trace; 2 boundary/error cases; 2 explanation linked to §14; 2 justified model limitation. Challenge work is extension, not required for reference test success. Assess diagrams and explanations separately; automated tests cannot mark their quality. See instructor.md for lesson integration and mark-scheme.md for the separate 40-mark theory assessment.
