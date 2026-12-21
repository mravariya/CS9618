"""Topic 14: replace each TODO independently; use synthetic data only.
Copy into a separate work folder as solutions.py to use the supplied tests.
Do not overwrite the repository reference while studying.
Read contracts in practicals.md before implementation.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Packet:
    sequence: int
    total: int
    payload: bytes

def layer_trace(message):
    raise NotImplementedError("Lab 1: nested conceptual layers")

def protocol_for(purpose):
    raise NotImplementedError("Lab 1: exact purpose mapping")

def mailbox(initial, operations):
    raise NotImplementedError("Lab 2: independent snapshots")

def packetise(data, capacity):
    raise NotImplementedError("Lab 3: byte slices")

def reassemble(packets):
    raise NotImplementedError("Lab 3: strict complete-set reconstruction")

def wire_size(data, capacity, header):
    raise NotImplementedError("Lab 3: fixed toy header accounting")

def shortest_route(graph, source, destination):
    raise NotImplementedError("Lab 4: fewest-hop route or None")

def circuit_budget(capacity, per_session, requested):
    raise NotImplementedError("Lab 5: integer reservations")
