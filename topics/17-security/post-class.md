# After class — Topic 17

Allow 40 minutes after the six-lesson sequence. Close the reference answers first.

## Retrieval (10 minutes)
A. Give a complete privacy key path and a complete public-verification key path for a museum.
B. Explain why sharing a public certificate is acceptable but sharing its corresponding private key is not.
C. Identify four independent certificate acceptance checks.
D. Describe why an application may use asymmetric operations and symmetric protection in the same session.

## Transfer (15 minutes)
A volunteer says, “Our portal shows HTTPS, so every record stored on our laptops is encrypted and every notice is accurate.” Write a four-sentence correction, naming channel endpoints. Then compare TLS for the portal to a proposed QKD deployment: purpose, one potential benefit and two practical drawbacks. Keep QKD distinct from post-quantum algorithms.

## Practical reflection (15 minutes)
Run the five labs. Explain why a successful context configuration is not a successful connection; why a passed certificate-policy model is not a real chain validation; why a digest is not a signature; and why a passing event trace does not validate actual TLS packets. Supply a failing test case for each misconception.

## Feedback
A. Privacy: encrypt with museum public encryption key, decrypt with museum private key. Public verification: sign with museum private signing key; verify with its authenticated public verification key. Do not swap the operations or call signing encryption.
B. A certificate is a signed public binding. The private key enables protected private operations; disclosing it undermines the identity/control assumptions. The certificate contains no private key.
C. Requested hostname versus certified names; validity period and suitable current time; chain signatures to an accepted trust anchor; permitted usages and policy. Additional status/revocation handling depends on deployment.
D. Authenticated key establishment supports session traffic keys; efficient symmetric authenticated encryption protects bulk data. A TLS 1.3 certificate key authenticates the exchange rather than universally transporting an encrypted session key.
Transfer: HTTPS protects an HTTP channel between TLS endpoints. Storage protection is separate. A dishonest endpoint may supply false content. Human account authentication and authorisation remain necessary. QKD establishes key material using specialised quantum communication and an authenticated classical channel; it can offer disturbance-detection properties under assumptions, but cost/hardware and distance/noise constrain deployment. It is not a software-only TLS replacement or the same category as post-quantum cryptography.
Reflection: configuration contacts nobody; the model trusts a supplied chain flag; an unkeyed digest has no publisher secret; labels are not packets. A wrong-host model example and a missing peer_proof_ok event are useful counterexamples without attacking any system.

Teacher follow-up: repeat the two key-path diagrams if ownership is confused. Use the certificate case table when pupils accept dates alone. Extend with a deployment checklist rather than cryptographic implementation.
