# Topic 17 — Original summative assessment

**40 marks · suggested 55 minutes · Paper 3 Advanced Theory style · §17.1.** This is original independent practice, not a Cambridge paper or prediction. All scenarios and questions are newly written. No code, mathematics of cryptographic primitives or attack method is required. State assumptions; distinguish mechanism from claimed service. Teachers: keep mark-scheme.md, solutions and public feedback out of closed student handouts.

## 1. The field station's archive [6]
A research station sends a large private observation archive to an approved partner. Both already have an authenticated means of establishing a shared secret.

(a) Explain plaintext and ciphertext using this archive. [2]
(b) Describe the symmetric key roles and one practical benefit for this transfer. [3]
(c) State one operational issue that remains even if the archive is encrypted. [1]

## 2. Private applications and public notices [8]
A theatre receives private performer applications and publishes public audition notices. It has appropriate authenticated public keys for its services.

(a) Explain the asymmetric key path for an applicant to send an application privately to the theatre. Name the owner and role of both keys. [3]
(b) Explain how the theatre creates a digitally signed public notice and how readers verify it. Include what readers must trust about the verification key. [3]
(c) Explain two claims that signature verification does not establish about the notice. [2]

## 3. Certification lifecycle [8]
A community archive is deploying a service at catalogue.example. Its operator wants a browser-trusted certificate.

(a) Describe an appropriate acquisition sequence, including private-key handling, the public key and the CA's validation/signing roles. [4]
(b) A client has a certificate whose date range includes today. Explain two further independent checks before accepting the service identity. [2]
(c) Explain why the certificate may be public and why displaying it does not by itself prove the server controls the corresponding private key. [2]

## 4. The booking portal [10]
A college uses a fresh certificate-based TLS 1.3 connection for its HTTPS booking portal. A pupil says, “The server's certificate encrypts every record; HTTPS also guarantees the booking message is true and protects the database after decryption.”

(a) Outline how negotiation, server authentication, key establishment and protected application records relate in this connection. Do not describe an obsolete SSL exchange as universal TLS behaviour. [5]
(b) Explain why this is an appropriate use of TLS. [2]
(c) Correct three distinct misconceptions in the pupil's statement. [3]

## 5. A specialist link proposal [8]
A consortium is considering quantum key distribution for a specialist inter-site link. A manager proposes using the same method for every ordinary school browser without changing hardware.

(a) Explain QKD's intended purpose and its relationship to ordinary data encryption. [2]
(b) Explain one potential benefit and one condition or limitation on that benefit. [2]
(c) Explain two deployment drawbacks relevant to the proposal. [2]
(d) State one remaining authentication requirement and distinguish QKD from post-quantum cryptography. [2]

**Review:** Have all key roles named owners? Is privacy kept distinct from signature verification? Are certificate acceptance checks independent? Does the answer distinguish channel protection, endpoint storage and content truth? No official past-paper question or mark scheme has been reproduced.
