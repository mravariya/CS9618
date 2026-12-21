# Before class — Topic 17

Allow 25 minutes. Read reading.md §§1–4 and draw two arrows diagrams on paper. No accounts, network services or secret keys required.

1. A parent sends a private form to a school office. Label the plaintext, ciphertext, encryption key owner and decryption key owner.
2. The office publishes a notice everybody may read. Which property is wanted now, and who holds each key used for signing/verification?
3. Sort: Base64 encoding, encrypting a backup using an established library, calculating a plain digest, digitally signing a notice. State a purpose and a non-purpose for each.
4. Predict whether a browser should accept a certificate for library.example when visiting fees.example, even if the dates are current.
5. Write one question about how the browser knows which public key belongs to the school. Bring it to the first discussion.

## Feedback after attempting
1. Office public encryption key → encryption; office private decryption key → decryption. Ciphertext is transmitted; plaintext is input/recovered content. The public key must be authenticated.
2. Origin/integrity evidence, not secrecy: office private signing key, authenticated office public verification key.
3. Base64 represents bytes as text, not secrecy. Encryption supports confidentiality but not truth. A plain digest compares byte integrity with a trusted expected value, not publisher identity by itself. A signature supports origin/integrity checking, not confidentiality.
4. No: the certified name must match the requested host under real library rules. Do not disable verification.
5. A certificate and trusted issuer chain help bind a key to the required name. A label or downloaded file alone does not settle trust.

Instructor diagnostic: distinguish “has a public key” from “has the correct authenticated public key.” Do not score the personal question. Use misunderstandings to select examples, not to omit later material.
