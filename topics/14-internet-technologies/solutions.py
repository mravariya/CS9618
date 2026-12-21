"""Synthetic Topic 14 models. No networking, I/O or third-party packages.
Python 3.10+. Contracts are deliberately narrower than real protocols.
"""
from collections import deque
from dataclasses import dataclass


def positive_int(value, name):
    if type(value) is not int or value <= 0:
        raise ValueError(name + " must be a positive integer")


def layer_trace(message):
    """Return conceptual sender nesting, outer layer first; not wire encoding."""
    if not isinstance(message, str) or not message:
        raise ValueError("non-empty text required")
    return ("Link", ("Internet", ("Transport", ("Application", message))))


def protocol_for(purpose):
    """Choose by a precisely stated classroom purpose, not a generic app name."""
    choices = {"web_resource": "HTTP", "client_server_file": "FTP",
               "send_mail": "SMTP", "download_mail": "POP3",
               "sync_mailbox": "IMAP", "peer_file": "BitTorrent"}
    if not isinstance(purpose, str) or purpose not in choices:
        raise ValueError("unknown purpose")
    return choices[purpose]


def mailbox(initial, operations):
    """Two independent local state views; sync reads the simulated server state.
    Operations are ('read', id), ('sync', None), ('download', None).
    Download creates a snapshot without deleting the server copy.
    Return (server_read_ids, synced_read_ids, downloaded_read_ids).
    """
    if not isinstance(initial, dict) or any(type(k) is not str or type(v) is not bool
                                           for k, v in initial.items()):
        raise ValueError("map text identifiers to booleans")
    server = dict(initial)
    synced = set()
    downloaded = set()
    for action, key in operations:
        if action == "read" and type(key) is str and key in server:
            server[key] = True
        elif action == "sync" and key is None:
            synced = {k for k, read in server.items() if read}
        elif action == "download" and key is None:
            downloaded = {k for k, read in server.items() if read}
        else:
            raise ValueError("invalid operation")
    return {k for k, read in server.items() if read}, synced, downloaded


@dataclass(frozen=True)
class Packet:
    sequence: int
    total: int
    payload: bytes


def packetise(data, capacity):
    """Empty data produces no packets. Capacity counts payload bytes only."""
    if type(data) is not bytes:
        raise ValueError("bytes required")
    positive_int(capacity, "capacity")
    total = (len(data) + capacity - 1) // capacity
    return [Packet(i, total, data[i*capacity:(i+1)*capacity]) for i in range(total)]


def reassemble(packets):
    """Strict complete-set model: reject duplicates, missing/inconsistent data.
    [] represents the empty message. Does not retransmit or implement TCP.
    """
    items = list(packets)
    if not items:
        return b""
    if any(not isinstance(p, Packet) for p in items):
        raise ValueError("Packet values required")
    total = items[0].total
    positive_int(total, "total")
    seen = {}
    for p in items:
        if (type(p.total) is not int or p.total != total or
                type(p.sequence) is not int or not 0 <= p.sequence < total or
                type(p.payload) is not bytes or not p.payload or p.sequence in seen):
            raise ValueError("invalid or duplicate envelope")
        seen[p.sequence] = p.payload
    if len(seen) != total:
        raise ValueError("missing envelope")
    return b"".join(seen[i] for i in range(total))


def wire_size(data, capacity, header):
    """Toy fixed-header arithmetic, excluding replies/setup/retries/link trailers."""
    if type(header) is not int or header < 0:
        raise ValueError("header must be a non-negative integer")
    packets = packetise(data, capacity)
    return len(data) + len(packets) * header


def shortest_route(graph, source, destination):
    """Fewest-hop path in a directed unweighted graph; None when disconnected.
    All nodes, including sinks, must be dictionary keys. Neighbour list order
    breaks ties. Real internet routers do not run this global model per packet.
    """
    if (not isinstance(graph, dict) or any(type(k) is not str for k in graph) or
            type(source) is not str or type(destination) is not str or
            source not in graph or destination not in graph):
        raise ValueError("known text endpoints required")
    if any(not isinstance(ns, (tuple, list)) or
           any(type(n) is not str or n not in graph for n in ns)
           for ns in graph.values()):
        raise ValueError("all neighbours must be known nodes")
    pending = deque([(source, [source])])
    visited = {source}
    while pending:
        node, path = pending.popleft()
        if node == destination:
            return path
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                pending.append((neighbour, path + [neighbour]))
    return None


def circuit_budget(capacity, per_session, requested):
    """One bottleneck, identical integer reservations, no oversubscription.
    Return (admitted, blocked, unused_capacity) for simultaneous requests.
    """
    positive_int(capacity, "capacity")
    positive_int(per_session, "per_session")
    if type(requested) is not int or requested < 0:
        raise ValueError("requested must be a non-negative integer")
    admitted = min(requested, capacity // per_session)
    return admitted, requested - admitted, capacity - admitted * per_session
