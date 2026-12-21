"""Offline models for 9618 section 2.1; Python 3.10+, standard library only.
No sockets, real DNS queries, packet capture or live network access.
"""
from collections import deque
from ipaddress import IPv4Address, IPv4Network


def shortest_route(graph, source, destination):
    """Fewest links; neighbours sorted for deterministic equal-cost ties.

    graph is a dict of node -> iterable of neighbouring nodes. Missing
    endpoints raise ValueError; unreachable destinations return None.
    The caller supplies symmetric edges for an undirected network.
    """
    if source not in graph or destination not in graph:
        raise ValueError("unknown endpoint")
    if any(n not in graph for ns in graph.values() for n in ns):
        raise ValueError("edge to unknown node")
    queue = deque([[source]])
    seen = {source}
    while queue:
        path = queue.popleft()
        if path[-1] == destination:
            return path
        for node in sorted(graph[path[-1]]):
            if node not in seen:
                seen.add(node)
                queue.append(path + [node])
    return None


def assemble(packets, count):
    """Join (sequence, text) records numbered 0..count-1.

    Arrival order may vary. Duplicate, missing, invalid sequences raise
    ValueError. This is a teaching convention, not a real protocol parser.
    """
    if type(count) is not int or count < 0:
        raise ValueError("non-negative integer count required")
    parts = {}
    for sequence, payload in packets:
        if type(sequence) is not int or not 0 <= sequence < count:
            raise ValueError("sequence outside range")
        if sequence in parts or not isinstance(payload, str):
            raise ValueError("duplicate sequence or non-text payload")
        parts[sequence] = payload
    if len(parts) != count:
        raise ValueError("missing packet")
    return "".join(parts[i] for i in range(count))


def stream_trace(arrivals, rate, initial=0):
    """Return (buffer_after_each_second, stalled_second_numbers).

    All amounts are integer Mbit. Each arrival occurs before playback in
    its second. A stall consumes nothing in that second. Infinite buffer;
    no adaptation, retransmission or startup threshold is modelled.
    """
    arrivals = list(arrivals)
    if any(type(x) is not int or x < 0 for x in arrivals + [initial]):
        raise ValueError("amounts must be non-negative integers")
    if type(rate) is not int or rate <= 0:
        raise ValueError("positive integer rate required")
    buffer = initial
    levels, stalls = [], []
    for second, amount in enumerate(arrivals, 1):
        buffer += amount
        if buffer >= rate:
            buffer -= rate
        else:
            stalls.append(second)
        levels.append(buffer)
    return levels, stalls


def same_subnet(first, second, prefix=24):
    """IPv4 prefix comparison, not a reachability or permission test."""
    if type(prefix) is not int or not 0 <= prefix <= 32:
        raise ValueError("prefix must be 0..32")
    a, b = IPv4Address(first), IPv4Address(second)
    return IPv4Network((a, prefix), strict=False) == IPv4Network((b, prefix), strict=False)


def dns_lookup(url, records):
    """Offline URL -> fixture address. No resolver, cache or HTTP requests.

    Accept only HTTP(S) URLs with hostnames and no user-info. Missing host
    records raise KeyError. Fragments/paths/queries are not DNS keys.
    """
    from urllib.parse import urlsplit
    parts = urlsplit(url)
    if parts.scheme not in ("http", "https") or not parts.hostname or parts.username is not None:
        raise ValueError("expected HTTP(S) URL without user-info")
    return records[parts.hostname.lower()]


def retry_slot(collision_slot, backoff_a, backoff_b):
    """Abstract shared-medium retry after one collision; not real timings.

    One slot is reserved for collision handling, then each supplied
    non-negative backoff is added. Equal retry slots can collide again.
    Returns (A retry slot, B retry slot, repeated collision possible).
    """
    if any(type(x) is not int or x < 0 for x in (collision_slot, backoff_a, backoff_b)):
        raise ValueError("non-negative integer slots required")
    a = collision_slot + 1 + backoff_a
    b = collision_slot + 1 + backoff_b
    return a, b, a == b


if __name__ == "__main__":
    print(stream_trace([3] * 7, rate=4, initial=6))
    print(assemble([(2, "now"), (0, "Send "), (1, "it ")], 3))
  
