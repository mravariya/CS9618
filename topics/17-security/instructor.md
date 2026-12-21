# Topic 17 instructor manual

## Position, preparation and teaching boundaries
§17.1 of Cambridge 9618 2027–2029 version3, checked against official printed p.36 on 21 December2026. Paper3 Advanced Theory; Paper4 is the programming Practical. Six suggested 60-minute lessons are this repository's plan, not Cambridge's mandated teaching hours. Complete Topic16 first; retrieve Topic6's security/integrity distinctions. All scenarios, questions and guidance here are original. Link official material; do not distribute mirrored examination content.

Download/extract repository ZIP and open ../../index.html locally, then Topic17 slides. GitHub previews source. No server, CDN or slide-library installation. Python3.10+ standard library only. Open reading, slides and labs ahead of class. Maintain a separate student workspace so starter changes do not overwrite reference solutions. Public notes, quiz feedback, tests and marking guidance cannot serve as hidden examination answers. Remove teacher files/reveals from closed handouts; even then the public repository remains discoverable.

Security boundaries: no real credentials, secret keys, network connections, certificate issuance or cryptographic primitive implementations. Use invented .example labels and messages. These are safe role/policy models plus actual library configuration. Do not teach disabling hostname/certificate checks. A diagram of signing is not permission to invent a signature algorithm. QKD discussion stays conceptual; no quantum algorithms, attack methods or hardness analysis.

## Lesson 1 — What service is required? Slides1–6
0–5: use pre-class item1 to elicit plaintext; accept photograph bytes. 5–15: compare confidentiality, integrity, origin and availability with an archive scenario. 15–25: model the encryption/decryption path on the board with explicit inputs and outputs. 25–40: pairs classify archive/notice/login needs and justify one missing service per mechanism. 40–52: explain symmetric shared-secret roles, efficient bulk use and safe key establishment as an assumption. 52–60: formative1–4; exit sentence must name one benefit and one operational issue.
Pedagogy: ask pupils to say the service before choosing an operation. Misconceptions: ciphertext is always text; encoding is secrecy; encryption guarantees availability. Scaffold with a four-column service table; extension is an endpoint trust-boundary discussion, not a cipher implementation. Evidence: individual annotated archive path and corrected pre-class responses.

## Lesson 2 — Two different public-key stories. Slides7–12
0–5: retrieve shared-secret caveat. 5–15: demonstrate parent→clinic private delivery using labelled key cards. 15–25: reverse goal to public notice without reversing terms blindly. 25–40: Lab1 role planner; pairs alternate recipient/publisher and say whose key is used. 40–50: discuss signature verification, authenticated public keys and limits. 50–60: checks5–9 plus a two-diagram exit task.
Misconceptions: sender's public key is always used; public keys should be hidden; signatures conceal text; signing universally means private-key encryption. Feedback: name owner, operation and purpose separately. Support: fill key-owner column before role. Extension: explain why a public key's label alone is insufficient evidence of ownership. No cryptographic mathematics needed.

## Lesson 3 — Certificates as checked bindings. Slides13–18
0–5: ask how the clinic public key is authenticated. 5–15: compare certificate fields with information deliberately absent. 15–25: stage operator→CA→certificate acquisition; protect private-key card throughout. 25–40: work through independently failing name/date/chain/usage cases. 40–52: start Lab3 decision table, using trusted-library chain flag rather than “implementing” a validator. 52–60: checks11–15, peer explanation of copied-certificate limitation.
Misconceptions: CA receives private key; domain validation proves business honesty; valid dates are sufficient; self-signed means automatically trusted. Support: one failing condition at a time before combined failures. Extension: identify omitted production validation without constructing it. Evidence: reason tuples, explained trust anchor and required private-key possession.

## Lesson 4 — TLS and the endpoint boundary. Slides19–24
0–5: retrieve certificate vsprivate-key distinction. 5–17: distinguish historical SSL from supported TLS and HTTPS. 17–30: use the fresh TLS1.3 conceptual sequence; certificate key authenticates exchange, traffic keys protect records. 30–45: Lab2 safe context configuration and inspection. 45–53: classify portal, mail submission and storage claims. 53–60: checks16–18 and explain one endpoint limitation.
Misconceptions: all TLS sends a session key encrypted with certificate key; context creation is a successful connection; HTTPS authenticates every human; TLS protects disk storage automatically. Do not connect to a real service in this pack. Support: colour labels for public binding, handshake evidence and traffic protection. Extension: discuss a TLS-terminating proxy as a separate endpoint, not protocol internals. Evidence: context settings and three-sentence boundary explanation.

## Lesson 5 — Integrity and evidence. Slides25–30
0–5: compare public notice and private record. 5–15: contrast plain digest with digital signature; trusted expected bytes vsorigin proof. 15–30: Lab4 digest comparison, explicitly no algorithm investigation. 30–48: Lab5 event audit; missing proof, reordered evidence, duplicate/unknown events. 48–55: relate both lab limitations to real maintained libraries. 55–60: checks10/15/18 with a counterexample.
Misconceptions: hash is encryption; digest is a signature; event labels validate real TLS packets. Support: require an “assumes/does not prove” box on each submission. Extension: design more functional test cases for the stated contracts without changing cryptographic algorithms or analysing attacks. Evidence: tests plus a written account of what they do not test.

## Lesson 6 — Quantum context and assessment synthesis. Slides31–36
0–5: recall channel vsendpoint. 5–17: QKD's key-distribution purpose, specialised quantum link and authenticated classical channel. 17–25: weigh conditional disturbance-detection benefit against hardware, cost, loss/distance and deployment constraints. 25–33: distinguish QKD from classical post-quantum algorithms without security-hardness discussion. 33–43: complete checks19–20 and selected retrieval items from all earlier checks. 43–55: plan one response to the original40-mark paper, with paired critique of key owners and limitations. 55–60: exit comparison and set post-class.
Administer the suggested55-minute assessment in a separate assessment period, not squeezed into these60minutes. Offer reading aloud/accessible digital text under centre policy; do not confuse literacy support with giving the technical explanation. Use mark-scheme.md for moderation, not as student task text.

## Component evidence map
| Scope within17.1 | Slides | Reading | Practice/checks | Summative |
|---|---|---|---|---|
| Plain/ciphertext; symmetric encryption/decryption and shared key | 2–6 | §§1–2 | Lab1; quiz1–4 | Q1 |
| Asymmetric private delivery with named key owners | 7–9 | §3 | Lab1; quiz5–6 | Q2a |
| Verified public message; public/private signing roles and limits | 10–12,25–26 | §4 | Labs1/4; quiz7–10 | Q2b–c |
| Certificate acquisition and signing-key binding | 13–16 | §5 | Lab3; quiz11–12/15 | Q3a/c |
| Acceptance, chain, name, dates, usage and proof | 17–18 | §5 | Lab3; quiz13–15 | Q3b/c |
| SSL/TLS purpose/client-server/suitable contexts | 19–24,27–30 | §6 | Labs2/5; quiz16–18 | Q4 |
| Quantum purpose/benefits/drawbacks | 31–35 | §7 | Case discussion; quiz19–20 | Q5 |
| Compare mechanisms and communicate limitations | 36 | §8 | Pre/post tasks and all checks | All |

## Practical management and feedback
Five labs total about115minutes, distributed across lessons and independent work. Lab3 can finish after lesson3; the first20minutes are guided in class. Practicals.md gives exact contracts, error precedence, examples and challenges. Starter stubs intentionally fail; reference tests import solutions.py. Twenty-eight methods include subcases; they are bounded correctness evidence, not security or interoperability proof. Run tests from root with python -m unittest discover -s topics/17-security -p 'test_*.py' -v, then python tools/validate.py.

Give feedback on both output and assumptions: a correct tuple with a claim of real certificate validation needs correction. Re-teach key owners before marking longer prose if needed. Award assessment marks only according to the original guidance and relevant equivalent answers; do not invent Cambridge grade thresholds. Check video accessibility/captions before teaching, supply the written reading as an alternative, and do not require pupils to open third-party accounts. See resources.md for viewing limits and official references.
