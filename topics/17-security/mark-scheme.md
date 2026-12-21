# Topic 17 — Original marking guidance

40 marks; independent teacher guidance, not Cambridge marking text. Award whole marks up to each part's maximum for technically equivalent points. Credit linked explanations, not repeated keywords. Do not require implementation names or cryptographic mathematics. Examples below are indicative; valid alternatives may earn credit. A contradiction removes only the point it contradicts. No negative marking. Do not credit “signature encrypts data with private key” as a universal description.

## 1. Archive [6]
(a) 1: plaintext is the archive's input bytes before encryption. 1: ciphertext is the encrypted output intended to conceal those bytes without the appropriate key. [2]
(b) 1: authorised endpoints share the secret. 1: that shared secret is used in the selected symmetric encryption/decryption scheme. 1: efficient bulk processing suits the large archive. [3]
(c) 1 for a relevant separate issue: secret distribution/protection/rotation; authorised endpoint access; availability/backups; storage after decryption. Mere repetition of “must encrypt” earns no point. [1]

## 2. Applications/notices [8]
(a) 1: applicant encrypts for the theatre using the theatre's public encryption key. 1: theatre uses its matching private decryption key. 1: the public key must be authenticated as the theatre's (or private-key control linked to intended recipient confidentiality). [3]
(b) 1: theatre signs using its private signing key and an established signature algorithm. 1: reader verifies signature against signed message with theatre public verification key. 1: that public key needs an authenticated binding to the theatre, for example a correctly validated certificate. [3]
(c) 1 each, any two distinct nonclaims: confidentiality; factual truth; harmlessness; currentness without separate context; authorised human use of a compromised endpoint. Explain enough to distinguish the property. Origin/integrity of the signed bytes is not a valid nonclaim when verification and trust assumptions hold. [2]

## 3. Lifecycle [8]
(a) 1 each: operator securely generates appropriate pair and protects private key; supplies public key/names in certification request; demonstrates required domain control/identity to CA under its policy; CA signs/returns the certificate binding after validation. A CA should not receive the operator's private key. [4]
(b) 1 each for two independent checks beyond dates: required hostname matches certified names; chain signatures lead to accepted trust anchor; key usages/policy suitable; applicable status/revocation policy. Do not count issuer label alone as chain validation. [2]
(c) 1: certificate holds a public binding, not the private key. 1: handshake proof requires private-key possession; copying certificate data does not provide that ability. [2]

## 4. Portal [10]
(a) 1 each: client/server negotiate compatible parameters; certificate chain/name/policy checked for intended server; server proof verified using authenticated public key; key establishment/derivation supplies session traffic keys; handshake confirmation precedes symmetric authenticated protection of application records. Accept a sound conceptual sequence without packet names. Do not require TLS1.3 byte-level details. No credit for universally asserting certificate-key encryption/transport of a ready-made session secret. [5]
(b) 1: credentials/bookings may contain sensitive data in transit. 1: TLS gives channel confidentiality/integrity and intended-server authentication under correct validation, linked to that client/server use. [2]
(c) 1 each: certificate authenticates a key binding/handshake rather than itself encrypting all records; HTTPS does not establish the factual truth of a booking message; TLS channel protection ends at the TLS endpoint and does not automatically encrypt stored database contents. [3]

## 5. Specialist link [8]
(a) 1: QKD establishes/distributes shared key material using specialised quantum communication. 1: suitable ordinary data encryption still uses that material; QKD is not simply bulk file encryption. [2]
(b) 1: physical quantum properties can support detection of disturbance during key distribution. 1: claim is conditional on system/protocol/device assumptions and affected by noise/imperfections; it is not a guarantee against every incident. No attack construction required or rewarded. [2]
(c) 1 each for two deployment drawbacks with relevance: specialist hardware/link infrastructure not in ordinary browsers; cost; distance/loss/noise constraints; operational complexity. Do not double-count “expensive” and “costs money.” [2]
(d) 1: authenticated classical channel/party authentication still required. 1: post-quantum cryptography consists of classical algorithms for ordinary computing systems, a different category from physical QKD links. No hardness claims or quantum algorithms required. [2]

## Moderation and next teaching
Check sums: 6+8+8+10+8=40. Sample two scripts jointly; agree what a linked explanation looks like before marking the set. Use marks diagnostically rather than mapping to official grade thresholds. Key-owner errors → Lab1; certificate checklist errors → Lab3; channel-boundary errors → Lab5 and reading§6; QKD/PQC confusion → reading§7. Practical code tests do not mark these written answers and a high score is not a security certification.
