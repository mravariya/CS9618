"""Topic 17: offline defensive models, NOT cryptographic implementations.
Python 3.10+. No sockets, key generation, signatures or encryption are performed.
"""
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import ssl


def key_plan(purpose, owner):
    """Return role labels only. owner is recipient for privacy, signer for origin."""
    if not isinstance(owner, str) or not owner.strip():
        raise ValueError("owner must be a non-empty label")
    plans = {
        "private": (f"encrypt for {owner}: public key", f"decrypt by {owner}: private key"),
        "verified": (f"sign by {owner}: private key", f"verify {owner}: public key"),
        "shared": (f"encrypt: shared secret of {owner}", f"decrypt: shared secret of {owner}"),
    }
    if purpose not in plans:
        raise ValueError("unknown purpose")
    return plans[purpose]


def client_context():
    """Use established platform trust defaults; create no connection."""
    context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
    context.minimum_version = ssl.TLSVersion.TLSv1_2
    return context


@dataclass(frozen=True)
class CertificateFacts:
    hostname: str
    not_before: datetime
    not_after: datetime
    chain_verified: bool
    server_auth: bool = True


def certificate_policy(facts, expected_host, now):
    """Fictional exact-name policy, not a real X.509 validator.
    The chain_verified flag represents evidence already supplied by a trusted
    library. Wildcards, IDNA, SAN parsing and revocation are deliberately absent.
    """
    if not expected_host or not facts.hostname:
        raise ValueError("host labels must not be empty")
    for instant in (now, facts.not_before, facts.not_after):
        if instant.tzinfo is None or instant.utcoffset() is None:
            raise ValueError("timezone-aware instants required")
    if facts.not_after < facts.not_before:
        raise ValueError("reversed validity interval")
    reasons = []
    if facts.hostname.lower().rstrip(".") != expected_host.lower().rstrip("."):
        reasons.append("hostname")
    if not facts.not_before <= now <= facts.not_after:
        reasons.append("validity")
    if not facts.chain_verified:
        reasons.append("chain")
    if not facts.server_auth:
        reasons.append("usage")
    return tuple(reasons)


def manifest(payload):
    """Unkeyed digest for byte-integrity comparison, not authentication."""
    if not isinstance(payload, bytes):
        raise TypeError("bytes required")
    return hashlib.sha256(payload).hexdigest()


def matches_manifest(payload, expected):
    """Assumes expected came through an independently trusted channel."""
    return manifest(payload) == expected


def audit_session(events):
    """Check a small teaching trace. No TLS packets are sent or parsed.
    Each event is one label, exactly once and in the required order. Real TLS
    overlaps steps and may resume sessions; this is a simplified evidence map.
    """
    required = ("negotiate", "certificate_ok", "peer_proof_ok", "keys_ready", "finished_ok", "application_data")
    trace = tuple(events)
    if trace == required:
        return (True, "model checks satisfied")
    if len(set(trace)) != len(trace):
        return (False, "duplicate evidence")
    missing = tuple(x for x in required if x not in trace)
    if missing:
        return (False, "missing: " + ", ".join(missing))
    if any(x not in required for x in trace):
        return (False, "unknown event")
    return (False, "wrong order")
  
