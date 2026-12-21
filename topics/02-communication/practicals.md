# Offline network modelling lab

Section 2.1 theory enrichment, not a Paper 4 specification claim. Python 3.10+, standard library, 80–100 minutes distributed across lessons. No school network scanning, packet capture, live service or account is needed. All addresses are fixtures. Print trace tables if devices are unavailable.

## Workflow and evidence

Predict on paper; implement one function from starter.py; run tests; explain a failed case. Copy starter.py as solutions.py in a separate working directory and copy test_solutions.py beside it. Run python -m unittest -v there. The checked-in solutions.py is the teacher reference, not the starting submission. To test repository answers from its root use python -m unittest discover -s topics/02-communication -p "test_*.py". Keep a table of input, expected output, actual output and explanation. There are 27 test methods; some use subtests.

## A — Routing around a failed link (25 minutes)

Use the graph in test_solutions.py. Draw A–S, B–S, S–R1, R1–R2, R2–D, R1–R3, R3–R2. All edges are undirected and have equal cost. shortest_route(graph, source, destination) must return a fewest-link path, using alphabetical neighbour order to break ties. Return None if no path exists; raise ValueError for unknown endpoints or edges to unknown nodes. An endpoint's route to itself is a one-node list. Use a queue, not repeated random walks.

Before coding predict A→D normally, after removing R1–R2 in both directions, and after removing A–S. Expected: A,S,R1,R2,D; then A,S,R1,R3,R2,D; then None. Explain why the mesh does not protect A's only access link. Our program combines abstract host/switch/router nodes; real Ethernet switching and IP routing are different layers, not literally this one algorithm.

Challenge: assign positive costs and find a case where fewest hops is not least total cost. Teacher check: a direct A–D cost 9 loses to A–B–D costs 2+2. A breadth-first answer is wrong for that extension; do not alter the reference contract.

## B — Ordered delivery (10 minutes)

assemble(packets, count) takes (sequence, text) pairs numbered 0..count−1. Join payloads in sequence order. Missing records, duplicates, non-text payloads, non-integer/out-of-range sequences or invalid counts raise ValueError; count zero and no records returns empty text. Trace [(2,"now"),(0,"Send "),(1,"it ")],3 → "Send it now". Do not silently accept duplicates: this deliberately strict model exposes malformed input. Challenge: propose a policy for identical retransmissions and explain why conflicting duplicates cannot just be overwritten. Teacher guidance: accept identical duplicates only under a newly stated contract, reject conflicts, and add tests. This is not a full protocol implementation.

## C — Does a bigger buffer solve it? (20 minutes)

stream_trace(arrivals, rate, initial=0) models whole one-second steps in Mbit. Add that second's arrival, then consume rate only if enough is present. On a stall consume nothing. Return (list of buffer levels, list of stalled seconds starting at 1). Initial/arrivals must be non-negative integers; rate must be a positive integer; otherwise ValueError. Infinite capacity and fixed rate are simplifying assumptions.

Predict [3]*7, rate=4, initial=6: levels [5,4,3,2,1,0,3], stalls [7]. Predict [1,3,0], rate=2: levels [1,2,0], stalls [1]. Compare initial buffers 0,6,12 over 20 seconds. A larger buffer delays the first stall, not the long-term deficit. Challenge: add finite capacity and count discarded excess. Teacher check: cap 5, initial 0, arrivals [8], rate 2 gives three discarded and buffer 3 under arrival/cap/consume ordering. State that ordering before comparing answers.

## D — Address and name reasoning (20 minutes)

same_subnet(first, second, prefix=24) compares IPv4 prefixes using the ipaddress module. It is not a ping, firewall test or guarantee a host exists. Prefix must be an integer 0..32; invalid input raises ValueError. Test .40.23 and .40.90 versus .41.90 under /24, then .40.63 versus .40.64 under /26. Explain why /26 changes the boundary.

dns_lookup(url, records) uses urllib.parse.urlsplit; accept HTTP(S) with a hostname and no user-info. Use the lowercase hostname as the dictionary key; return the fixture address, raise KeyError if absent, ValueError for unsupported/malformed input. Example records: {"data.example.org":"192.0.2.20"}. Path, query and fragment must not become part of the DNS key. This model does not implement the DNS hierarchy, caching, address selection or a connection. Challenge: add a simulated integer TTL cache, with tests immediately before and at expiry. Teacher check: a record cached at t=10 with TTL=5 is valid at 14 but must be refreshed at 15 under a half-open lifetime.

## E — Backoff is not a guarantee (10 minutes)

retry_slot(collision_slot, backoff_a, backoff_b) reserves one slot after a collision, then adds each supplied non-negative integer backoff. Return (A retry slot, B retry slot, equal). Invalid slots raise ValueError. (4,0,3) → (5,8,False); (4,2,2) → (7,7,True). This is an abstract timing comparison, not the Ethernet backoff algorithm. Explain how equal random choices can recur. Challenge: enumerate all pairs of choices 0..3. Teacher check: 16 pairs, four equal, so probability 1/4 under independent uniform choices. No real network is probed.

## Exit reflection

Which model assumptions make these programs easy to test? Name one behaviour real networks need that each model omits. Marks for explanations are separate from program output. Teacher solutions are in solutions.py; expected outputs and automated checks are in test_solutions.py.
