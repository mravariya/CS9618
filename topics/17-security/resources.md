# Topic 17 — Free resources and viewing guide

§17.1, Cambridge 9618 examinations2027–2029, version3. Links checked21December2026. All repository explanations, questions and marking guidance are original. Third-party material remains under its own licence; link rather than copy. Reading alternatives below mean no pupil needs a third-party account.

## Official alignment and examination access
- [Cambridge9618 overview](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/) — authoritative qualification navigation.
- [Official2027–2029 syllabus](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) — printedp36, §17.1. Consult the document for authoritative scope; its prose is not reproduced here.
- [October2026 update](https://www.cambridgeinternational.org/Images/747147-2027-2029-syllabus-update.pdf) — check version information before teaching.
- [Official past-paper listing](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/) — use official listings for authorised access; no questions or marking text mirrored here.
- [Repository assessment guide](../../curriculum/assessment.md) — Paper3 Advanced Theory; Paper4 programming Practical. Our Python models support theory learning, not a reassignment of assessment papers.

## Primary technical reading
- [Python ssl documentation](https://docs.python.org/3/library/ssl.html) — Lab2 library/context behaviour and security considerations. Read the defaults and version notes for the installed Python/OpenSSL combination. Creating a context is not a network test.
- [Let's Encrypt: How It Works](https://letsencrypt.org/how-it-works/) — CA/domain-control and automated certificate lifecycle example. Ask what is validated and what stays private. Domain validation is not business endorsement.
- [RFC9846: TLS1.3](https://www.rfc-editor.org/info/rfc9846/) — standards reference for teachers; the inspected page identifies the July2026 revision and obsoletes RFC8446. Read conceptual overview/handshake context, not cryptographic mathematics. This pack uses a simplified fresh certificate-based flow, not every mode or packet detail.
- [Cloudflare: What happens in a TLS handshake?](https://www.cloudflare.com/learning/ssl/what-happens-in-a-tls-handshake/) — implementer explanation comparing flows; distinguish older transport stories from TLS1.3. Use as supplementary explanation, not as Cambridge marking guidance.

## Two free video selections
The creator's public listings were read; this is not a playback/caption-accuracy audit. Streaming may depend on school filtering, region, advertising and accessibility. Preview before class. Do not redistribute videos or require accounts.

1. [What are Digital Signatures? — Computerphile](https://www.youtube.com/watch?v=s22eJ1eVLTU). Creator listing describes DrMikePound discussing identity verification. Use after slides10–16. Viewing task: name the signer's private key and verifier's authenticated public key; distinguish origin/integrity from secrecy. Always use a maintained signature scheme; do not turn introductory shorthand into a homemade implementation. Written alternative: reading§4–5 and quiz7–15.
2. [Transport Layer Security (TLS) — Computerphile](https://www.youtube.com/watch?v=0TLDTodL7Lc). Use after slides19–24. Viewing task: identify the intended endpoints, certificate role and session-data protection; distinguish historical SSL and modern TLS. Older video examples may describe earlier deployment details; current protocol/policy references take precedence. Written alternative: reading§6 and the slide21 conceptual diagram.

For conceptual quantum cryptography use reading§7 and the official scope. Focus on key distribution, authenticated classical communication, conditional physical benefits and deployment constraints. No quantum algorithms, cryptanalytic demonstrations or mathematical-hardness assessment are required or included. QKD and classical post-quantum algorithms are distinct categories.

## Classroom checklist
Check links and accessibility immediately before a lesson. Supply reading/slides as offline alternatives. Keep private keys and real personal data out of demonstrations. Do not disable TLS verification. Public teacher notes, quiz feedback and reference tests are visible; separate them from student assessment handouts. A link listing is not evidence that playback, captions, localZIP extraction or a real TLS connection was tested.
