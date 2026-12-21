# Formative checks — Topic 17

Twenty original checks; use one point per check for diagnosis, not an official grade. Attempt first; feedback follows each item so this public file is not a secure test. §17.1, Paper 3. No cryptographic implementation or attacks required.

1. A photograph is input to an encryption program. Can its bytes be plaintext? **Feedback:** Yes; plaintext means unencrypted input, not necessarily readable prose.
2. A school Base64-encodes a report. Has that made the report confidential? **Feedback:** No; encoding is representation, not encryption with a secret-controlled operation.
3. Name the shared secret roles in symmetric encryption. **Feedback:** The authorised endpoints use the shared secret for the selected encryption/decryption scheme; it must not be distributed openly with the data.
4. Give a benefit of symmetric protection for a large archive. **Feedback:** Efficient bulk processing; explain why this suits many bytes, rather than claiming that “symmetric is always secure.”
5. A family writes privately to a clinic. Whose public encryption key is needed? **Feedback:** The clinic's authenticated public encryption key; the clinic controls the matching private decryption key.
6. The clinic uses its public encryption key to publish an announcement. Does that provide public proof of who wrote it? **Feedback:** No. Public-key encryption for privacy and private-key signing for origin/integrity are different roles.
7. A museum publishes a signed notice. Which private key creates its signature? **Feedback:** The museum's private signing key, not each reader's key.
8. What key and assumption does a reader need to verify that notice? **Feedback:** The museum's authenticated public verification key; a bare key labelled “museum” does not authenticate itself.
9. Does a digital signature conceal the notice? **Feedback:** No. It supports checking origin/integrity of signed bytes, not confidentiality.
10. Is a plain digest of a download a digital signature? **Feedback:** No; no publisher-controlled private signing operation is involved. A digest comparison needs a trusted expected value to establish the intended bytes.
11. State two items a certificate may contain and one it must not expose. **Feedback:** Certified names and public key (also issuer/validity/usages); not the subject's private key.
12. What does domain-control validation establish? **Feedback:** Control of the named domain under a CA process, not that the organisation is honest or all its content is correct.
13. A certificate is current but names a different service. Accept it? **Feedback:** No; validity alone does not satisfy hostname authentication. Do not bypass verification.
14. Why does a client need an accepted trust anchor? **Feedback:** A chain must terminate in a locally accepted basis of trust, not merely a self-signed certificate presented by an unknown server.
15. Why is possession of a copied public certificate insufficient? **Feedback:** The authenticated handshake also needs proof using the corresponding private key, which the certificate does not reveal.
16. Is “SSL/TLS” in the syllabus a reason to enable old SSL? **Feedback:** No; SSL is historical. Deploy supported TLS using maintained libraries and appropriate policy.
17. Give an appropriate TLS use and the protected boundary. **Feedback:** HTTPS for a school login protects traffic between TLS client and server endpoints; storage and human account checks are separate.
18. In a common TLS 1.3 certificate-based flow, does the certificate key simply encrypt all application records? **Feedback:** No; it authenticates the exchange, while established/derived traffic keys support symmetric authenticated record protection.
19. What is QKD intended to distribute, and what channel does it still require? **Feedback:** Shared key material; an authenticated classical channel as well as the specialised quantum link. It does not replace all data encryption.
20. A school proposes QKD by installing one Python package. Identify two problems. **Feedback:** Specialist hardware/infrastructure is required and cost/link distance/noise constrain deployment. QKD is not ordinary software-only post-quantum cryptography.

## Diagnostic routes
Missed 1–4: return to reading §§1–2 and slide 2's service table. Missed 5–10: redraw both key paths with explicit owners and repeat Lab 1/4. Missed 11–15: use the independent certificate-check table and Lab 3. Missed 16–18: explain the handshake diagram in words; a passed context configuration is not a successful connection. Missed 19–20: compare QKD purpose, physical deployment and remaining authentication needs without quantum algorithms. Ask for a reason when a one-word answer is guessed.
