# Topic 17 — Security

**Status: COMPLETE** — checked 21 December 2026. Cambridge 9618 examinations 2027–2029, syllabus version 3, §17.1, Paper 3 Advanced Theory. Independent original teaching materials; not endorsed by Cambridge.

## Scope and section order
17.1 Encryption, Encryption Protocols and Digital Certificates: plaintext/ciphertext and encryption/decryption; symmetric/asymmetric key roles; private delivery and verified public messages; conceptual quantum-cryptography purpose/benefits/drawbacks; SSL/TLS purpose, client/server use and suitable scenarios; digital-certificate acquisition and its public-key binding for digital signatures. Scope rechecked against official printed p.36 before authoring. No copied syllabus objectives, past-paper questions or official marking text. Paper 4 is the programming Practical; these safe Python models support Paper 3 understanding.

## Open the lesson
Download/extract the repository ZIP and open [the launcher](../../index.html), then [36 offline slides](slides.html). GitHub displays HTML source rather than running it. No external assets, server or slide framework. Begin with [instructor manual](instructor.md): six timed lessons, pedagogy, misconceptions, accessibility and component evidence map. Controls: Previous/Next, selector, arrows/Home/End, teacher notes, feedback reveals and Show all/return.

## Complete teaching pack
| Component | File and purpose |
|---|---|
| Slides | [slides.html](slides.html): 36 original slides, tables/diagrams, notes and feedback |
| Reading | [reading.md](reading.md): substantial explanation and worked scenarios |
| Teaching | [instructor.md](instructor.md): six 60-minute lessons and evidence map |
| Before class | [pre-class.md](pre-class.md): diagnostic preparation and feedback |
| After class | [post-class.md](post-class.md): retrieval/transfer/reflection and feedback |
| Practice | [practicals.md](practicals.md): five Python labs with contracts/challenges |
| Starter | [starter.py](starter.py): intentionally incomplete student stubs |
| Reference | [solutions.py](solutions.py): bounded defensive models/library configuration |
| Tests | [test_solutions.py](test_solutions.py): 28 functional test methods |
| Formative | [quiz.md](quiz.md): 20 checks with feedback/diagnostic routes |
| Summative | [assessment.md](assessment.md): original 40 marks, suggested 55 minutes |
| Guidance | [mark-scheme.md](mark-scheme.md): separate original marking/moderation |
| Resources | [resources.md](resources.md): official/primary links and two free video selections |

## Verification and limits
The unchanged read-only validation workflow passed the full Topic 17 candidate in [run 305](https://github.com/mravariya/CS9618/actions/runs/50780959087), commit bc6b1585da8ddcf920dfea89f32d2a33725ab52c, before gate upgrade. The raw job log showed all 28 SecurityTests methods passing, Ran 28 tests / OK, and the repository-wide PASS for gates, local links, offline assets and reference tests. All 13 committed sources matched authored content after trimming trailing whitespace; the final slide CSS revision was read back separately and matched. Immutable committed-source browser frames at 390px and 1280px checked all 36 positions with notes/reveal states, with no horizontal overflow. Selector, Previous/Next, Home/End, arrow navigation and Show all/return worked. The phone private-delivery diagram and revised desktop TLS diagram were visually inspected. GitHub CSP required explicit execution of the unchanged deck script in the private frame; no preview was published. Actual local ZIP extraction, third-party video playback/caption accuracy and live TLS interoperability were not tested.

## Safe practical contracts
Python 3.10+, standard library only. From root: python -m unittest discover -s topics/17-security -p 'test_*.py' -v; then python tools/validate.py. Tests import reference solutions.py; use a separate student workspace. Models cover named key roles, a real secure-default SSLContext without connections, exact-name/date certificate-policy facts, established SHA-256 byte comparison and a six-label conceptual handshake evidence trace. They do not implement encryption, signatures, certificate parsing/chain verification or a real TLS protocol. No real keys, credentials or personal records. A digest is not a signature; a model pass is not security certification. Quantum discussion is conceptual, with no cryptanalysis or hardness assessment.

Public teacher notes/reveals, quiz feedback, tests and answers cannot be hidden. Remove teacher files from closed handouts and use new secure assessments where needed. The source remains public. Check video accessibility and current library/protocol policy before lessons.

Next unfinished: Topic 18, §18.1 Artificial Intelligence. Topics 18–20 retain skeleton-only gates. Topics 1–16 retained unchanged.
