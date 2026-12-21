"""Implement the five labs in a separate working copy. Do not replace solutions.py.
No real keys, credentials, network requests or home-made ciphers are needed.
See practicals.md for contracts and examples. Python 3.10+.
"""
from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class CertificateFacts:
    hostname: str
    not_before: datetime
    not_after: datetime
    chain_verified: bool
    server_auth: bool = True

def key_plan(purpose, owner):
    raise NotImplementedError("Lab 1: return the two role labels")

def client_context():
    raise NotImplementedError("Lab 2: use ssl.create_default_context")

def certificate_policy(facts, expected_host, now):
    raise NotImplementedError("Lab 3: return ordered reason tuple")

def manifest(payload):
    raise NotImplementedError("Lab 4: SHA-256 of bytes")

def matches_manifest(payload, expected):
    raise NotImplementedError("Lab 4: compare to trusted manifest")

def audit_session(events):
    raise NotImplementedError("Lab 5: compare evidence trace")
  
