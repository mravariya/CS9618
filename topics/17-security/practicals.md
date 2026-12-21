# Five offline Python labs — Topic 17

Python 3.10+, standard library only. Use fictitious .example hostnames and invented messages. No network connections, real certificates, private keys or personal data are needed. These labs model roles and policy, not cryptographic primitives. Do not write a cipher, signature scheme or certificate parser. Keep TLS verification enabled. Save student work separately; the repository validator imports the reference solutions, not starter.py.

From the repository root: python -m unittest discover -s topics/17-security -p 'test_*.py' -v. Run python tools/validate.py for repository checks. To test a student's solution in isolation, copy their implementation to a separate folder as solutions.py with test_solutions.py; do not overwrite the repository reference. Tests are public learning feedback, not a secure assessment.

## Lab 1 — Give every key an owner (20 minutes)
Implement key_plan(purpose, owner). Return a pair of strings exactly as follows for owner Clinic:
* private: ('encrypt for Clinic: public key', 'decrypt by Clinic: private key')
* verified: ('sign by Clinic: private key', 'verify Clinic: public key')
* shared: ('encrypt: shared secret of Clinic', 'decrypt: shared secret of Clinic')
Unknown purpose or a non-string/blank owner raises ValueError. Other labels are preserved. Trace a parent writing privately to Clinic, then Clinic publishing a signed appointment policy. Explain why the recipient owns the privacy key pair but the publisher owns the signing pair. Challenge: add a displayed purpose column without changing this contract. Feedback: if the parent uses the parent's own public key, the role plan targets the wrong recipient. No encryption or signing actually happens.

## Lab 2 — Configure a real library safely (20 minutes)
Implement client_context() using ssl.create_default_context(ssl.Purpose.SERVER_AUTH). Require certificate verification and hostname checks. Set minimum_version to TLSv1_2; the platform may negotiate newer versions in an actual application. Return the context; never create a socket. Inspect type, verify_mode, check_hostname and minimum_version. Explain why the creation of a context proves no remote certificate was validated. Challenge: write a deployment checklist for certificate renewal and OS trust-store updates. Feedback: CERT_NONE and disabling check_hostname are not solutions to a warning. This exercise uses a maintained library's configuration, not real server interoperability tests.

## Lab 3 — Certificate facts policy (30 minutes)
Use CertificateFacts(hostname, not_before, not_after, chain_verified, server_auth=True). Datetimes must be timezone-aware; reversed validity or empty host labels raises ValueError. certificate_policy(facts, expected_host, now) returns a tuple of failing labels in this order: hostname, validity, chain, usage. Compare exact host labels case-insensitively, ignoring trailing dots. Dates are inclusive at both ends in this model. Return () when these model checks pass.
Example: valid school.example facts, correct dates, chain_verified=False and expected other.example → ('hostname', 'chain'). The chain flag means a trusted library already checked the chain; do not invent signature verification code. Challenge: explain three missing production checks (SAN/wildcard rules, policy constraints, revocation/status handling, for example). Feedback: a passing tuple is only a model verdict, not a valid certificate. The code does not parse or validate X.509.

## Lab 4 — Integrity without claiming identity (20 minutes)
manifest(payload) requires bytes and returns a SHA-256 hexadecimal digest using hashlib. Non-bytes raises TypeError. matches_manifest(payload, expected) compares to the expected hex string. Use b'notice' and b'Notice' to demonstrate comparison, not to investigate the hash algorithm. Explain why an unkeyed digest does not authenticate a publisher when the supposed trusted manifest is also untrusted. Challenge: annotate where an independently trusted distribution channel would be needed. Feedback: do not label the digest a signature or invent a signing scheme. The exercise only checks functional correctness of established hashing.

## Lab 5 — Audit an evidence trace (25 minutes)
audit_session(events) returns (True, 'model checks satisfied') only for these six labels exactly once and in order: negotiate, certificate_ok, peer_proof_ok, keys_ready, finished_ok, application_data. Otherwise prioritise: duplicate event → (False, 'duplicate evidence'); absent required events → (False, 'missing: ' plus absent labels in required order joined by comma-space); extra labels → (False, 'unknown event'); remaining permutations → (False, 'wrong order').
Example: ['negotiate'] reports all other five missing. Swap certificate_ok and peer_proof_ok in a complete trace: wrong order. Challenge: explain why real TLS can interleave evidence or resume a session, so this trace checker cannot validate a packet capture. Feedback: certificate availability is not the same as certificate acceptance or private-key possession. No packet data is consumed.

## Review and evidence
Submit role explanations, context settings, the certificate decision table, digest comparison and trace verdicts with assumptions. For each lab include normal, boundary and invalid cases. The reference suite has 28 test methods, with additional subcases; it does not prove security, test a live handshake or mark the written explanations. Discuss these limits before reuse.
