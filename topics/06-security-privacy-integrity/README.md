# Topic 6 — Security, privacy and integrity

**Status: COMPLETE — 21 December 2026**

Cambridge International AS & A Level Computer Science 9618, examinations 2027–2029, syllabus version 3 (October 2026). Independent original teaching, not Cambridge-endorsed. Main assessment: Paper 1. Paper 3 is Advanced Theory; Paper 4 is the programming Practical.

## Teach in syllabus order
1. **6.1 Data Security** — security/privacy/integrity; system and data protection; accounts, passwords, biometrics, digital signatures, access rights; firewall, anti-virus, anti-spyware and encryption; viruses/spyware, unauthorised access, phishing/pharming and defensive measures.
2. **6.2 Data Integrity** — all seven validation methods; source verification by visual checking/double entry; byte/block parity and checksums for accidental transfer errors.

## Classroom pack
| File | Contents |
|---|---|
| [Offline slides](slides.html) | 36 slides with worked traces, responsive control/verification diagrams, navigation, selector, reveals, notes and all-slide view |
| [Student reading](reading.md) | Full explanations, examples, assumptions and limitations in section order |
| [Instructor manual](instructor.md) | Six timed lessons, component evidence map, pedagogy, differentiation and misconceptions |
| [Pre-class](pre-class.md) / [Post-class](post-class.md) | Diagnostic, retrieval, application and worked feedback |
| [Practicals](practicals.md) | Five safe Python labs/challenges with expected outputs and testing instructions |
| [Starter](starter.py) / [Solutions](solutions.py) / [Tests](test_solutions.py) | Matching interfaces and 28 reference test methods; Python 3.10+, standard library only |
| [Formative quiz](quiz.md) | 20 original checks with feedback |
| [Student assessment](assessment.md) | Original 40-mark practice, 50-minute suggested slot |
| [Teacher marking guidance](mark-scheme.md) | Separate rubric with method-credit and feedback guidance |
| [Free resources and videos](resources.md) | Official Cambridge links, NCSC, Python docs and Code.org video listings |

## Delivery and safety
Download ZIP from the repository's Code menu, extract, open ../../index.html and select Topic 6, or open slides.html directly. GitHub previews HTML source. No server/network assets are required by the core deck. Source links and videos require internet access. Actual local ZIP extraction and video playback/captions were not tested; committed-source rendering was tested privately at 390px phone and 1280px desktop widths. Navigation, Home/End, selector, reveals, notes and show-all were exercised; block-parity wrapping was inspected on phone. No preview was published.

Run from this folder: python -m unittest -v test_solutions.py. The unchanged read-only [validation workflow](https://github.com/mravariya/CS9618/actions/workflows/rebuild-classroom.yml) passed the full candidate in [run 97](https://github.com/mravariya/CS9618/actions/runs/50721327197) before this gate upgrade. It checks files, local links, offline assets, compileall and reference tests. Tests establish example behaviour, not universal correctness/security.

All activities use invented in-memory data: no real authentication, credentials, biometric collection, malware, network probing, cipher construction or cryptanalysis. The role table is policy, not identity enforcement. Check digits/parity/simple checksums are accidental-error models, not cryptographic integrity/authentication. Signature/encryption teaching covers purposes and safe established use, not attacks.

All questions/explanations/rubrics are original. Official syllabus/past-paper materials are linked, never copied. Teacher answers and tests are public: do not bundle them, notes or quiz feedback with closed student assessments; public practice cannot be a secure high-stakes paper.

Official scope: [syllabus section 6](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) · [past-paper listing](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/).
