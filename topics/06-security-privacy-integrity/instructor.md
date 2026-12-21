# Topic 6 instructor manual

Original six-lesson plan, 60 minutes each; this is a local teaching sequence, not Cambridge's scheme of work. Teach 6.1 Data Security before 6.2 Data Integrity. Map: Cambridge 9618, 2027–2029 version 3, section 6; Paper 1. Paper 3 is Advanced Theory and Paper 4 the programming Practical. Prior knowledge: Topic 2 networks, Topic 5 OS security services; binary counting and Python functions/lists help in labs. No real credentials, malicious software, biometric collection or live-system testing.

## Component map
| Component | Slides | Reading focus | Practice / evidence | Assessment |
|---|---|---|---|---|
| Security/privacy/integrity; system and data protection | 1–6 | Three questions; clinic case | pre-class diagnostic; threat/control sorting | quiz 1–3; Q1 |
| Accounts, credentials, biometrics, signatures, rights | 7–12 | Identity, authority, evidence | Lab A permission table | quiz 4–8; Q2 |
| Firewall, endpoint tools, encryption, threats and mitigation | 13–18 | Layer controls; threat recognition | synthetic scenario reasoning, no attacks | quiz 9–11; Q2–3 |
| Validation and its limits; all seven methods | 19–25 | Validation table; check-digit trace | Labs B/C | quiz 12–16; Q4–5 |
| Entry verification, byte/block parity | 26–31 | Entry comparison; parity diagrams | Lab D; source comparison | quiz 17–19; Q6–7 |
| Checksums, integration and retrieval | 32–36 | Checksum and import example | Lab E; post-class transfer | quiz 20; Q7–8 |

## Lesson 1 — distinguish goals (slides 1–6)
0–8: collect pre-class answers anonymously; ask whether an accurate file can still violate privacy. 8–20: model the three properties with a clinic appointment list. 20–35: groups classify lost laptop, mistyped date and excessive sharing; require consequence as well as label. 35–48: contrast protecting the workstation with protecting the file. 48–55: build a two-column system/data control plan. 55–60: exit ticket: one control and one limitation. Reteach if students say encryption makes input correct. Stretch: an authorised user may misuse an allowed export; discuss minimisation and review. Evidence: quiz 1–3.

## Lesson 2 — establish identity, limit authority (slides 7–12)
0–6: retrieve authentication versus authorisation. 6–18: model individual accounts, long unique passwords and independent factors; never ask for students' passwords. 18–28: discuss biometric false accept/reject, accessibility and non-replaceable traits. 28–38: digital-signature purpose diagram; separate signing from encrypting. 38–53: Lab A and a complete permission table. 53–60: paired explanation of why the policy function cannot authenticate anyone. Use paper role cards for students without Python access. Evidence: quiz 4–8. Misconception: a scanned signature is cryptographic evidence; show the distinction verbally, not through key-attack demonstrations.

## Lesson 3 — layered security (slides 13–18)
0–8: retrieval of roles and signature limits. 8–20: firewall/anti-virus/anti-spyware/encryption cards: what each controls and what it cannot promise. 20–33: virus, spyware and unauthorised access scenarios. 33–43: distinguish phishing from pharming using fictional text only; no clickable imitation links. 43–54: propose a layered plan for a school office with a stand-alone PC and networked laptops. 54–60: quiz 9–11 and one justified control tradeoff. Intervene if students equate a padlock with a trustworthy organisation or think offline PCs need no protection. Stretch: access rights after decryption and key recovery planning.

## Lesson 4 — rule-based acceptance (slides 19–25)
0–7: show a plausible wrong age; can validation find the truth? 7–18: classify range versus single limit; include exact endpoints. 18–30: presence/length/format/existence with AB042 and a branch lookup table. 30–43: Lab B pairs predict before running. 43–53: check-digit worked trace, then Lab C start. 53–60: exit test with 0000 payload and one malformed value. Finish Lab C after class if needed. Evidence: quiz 12–16. Differentiate: provide weights and a trace grid; stretch with independent test cases, not cryptanalysis. Misconceptions: existence means non-empty; Python bool is an acceptable stock integer; fixed length implies numeric structure.

## Lesson 5 — copying and transfer checks (slides 26–31)
0–8: independent double entry of synthetic records and compare against source. 8–18: visual checking protocol and common-source error. 18–28: even versus odd parity with four-bit and eight-bit data. 28–42: row/column parity grid, explicitly include corner; simulate one ordinary noise bit on paper. 42–54: Lab D in pairs. 54–60: exit explanation: report the failing row/column, then state the single-error assumption and why a passing check is not a guarantee. Evidence: quiz 17–19. Do not extend into intentional tampering or error patterns designed to evade security; these are transmission teaching models, not cryptographic protections.

## Lesson 6 — integrate and assess (slides 32–36)
0–8: checksum trace 270 mod 256. 8–20: Lab E receiver comparison; distinguish checksum mismatch handling from authentication. 20–30: mixed import scenario linking validation, verification, access rights and encryption. 30–38: retrieve misconceptions with the final slide and quiz 20. 38–55: short selected practice response and peer feedback using only the relevant rubric. 55–60: explain post-class tasks and next lesson assessment. Administer the separate 40-mark assessment in a subsequent 50-minute slot, plus 10 minutes reflection; do not squeeze it into the remaining lesson minutes. Timing is adjustable for programming experience; reserve a clinic for unfinished lab tests.

## Questioning, misconceptions and intervention
- “It passed, so it is true.” Ask for a rule-passing value that differs from a synthetic source, and identify the missing evidence.
- “Verification is just another range check.” Ask what is being compared: source/copy, or value/rule?
- “A firewall stops all malware.” Have students identify an allowed service and explain why endpoint controls and behaviour still matter, without executing malicious code.
- “Biometrics are perfect passwords.” Contrast false accept/reject and the difficulty of replacing a physical trait; no class scans.
- “Signature means secret.” Return to origin/integrity versus confidentiality. Do not present signature verification as proof of truth.
- “Checksum means cryptographic integrity.” Insist on accidental-error language and established authenticated mechanisms for real security.
- “Correct a row/column intersection automatically.” Demand the stated single-error model first; otherwise flag/retransmit.

Use mini-whiteboards before answer reveals. Require a mechanism plus contextual benefit for explain questions. For compare questions, insist on a paired distinction. Accept technically equivalent wording rather than one memorised phrase. Do not count the same point twice. For calculation errors, apply the separate mark-scheme method policy.

## Preparation and classroom delivery
Download the repository ZIP, extract it, open index.html and choose Topic 6. GitHub previews HTML source rather than running the deck. Core slides need no network; resource/video links do. Preview next/back, slide selector, Home/End, answer details, notes and show-all on the classroom machine. Print all-slide view as a fallback. Student handouts are assessment.md and relevant tasks only: do not include solutions, tests containing answers, mark-scheme.md, teacher notes or the public repository link for a closed assessment. All answers are public, so high-stakes use requires new local questions.

Reference tests run from this folder with python -m unittest -v test_solutions.py; repository validation also checks local links, pack files and offline assets. Review test coverage limitations manually; passing automation does not verify pedagogical quality. See resources.md for checked official/free sources and the explicit limits on video inspection.
