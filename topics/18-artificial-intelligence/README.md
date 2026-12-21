# Topic 18 — Artificial intelligence

**Status: COMPLETE** — checked 21 December 2026.

Cambridge International AS & A Level Computer Science 9618, examinations 2027–2029, syllabus version 3, §18.1, printed p.36. Independent original teaching pack, not endorsed by Cambridge. **Paper 3 is Advanced Theory; Paper 4 is the programming Practical.**

## Scope and route through the pack
Graph purpose/structure; Dijkstra and A* traces; neural networks and machine learning; supervised/unsupervised, deep and reinforcement learning; backpropagation and regression. Graph setup/access/search code is not required by this section. Our five Python activities are optional, bounded numerical models, not added graph-programming requirements.

1. Download/extract the repository ZIP and open [the launcher](../../index.html), then Topic 18, or open [slides.html](slides.html) directly. GitHub's HTML preview shows source. No server, packages, CDN or network assets are needed by the deck.
2. Teacher: start with [instructor.md](instructor.md), including six timed lessons, pedagogy, misconceptions and the component evidence map.
3. Students: [reading](reading.md), [pre-class](pre-class.md), [post-class](post-class.md), [five practicals/challenges](practicals.md), [starter.py](starter.py), [20 formative checks](quiz.md), [original 40-mark assessment](assessment.md).
4. Teacher reference: [solutions.py](solutions.py), [28 tests](test_solutions.py), [marking guidance](mark-scheme.md), [resources and two video selections](resources.md).

## Slide controls and access
36 self-contained slides with an original weighted-graph SVG, trace tables, labelled learning flows and feedback. Previous/Next, selector, Home/End and arrows navigate; N toggles notes; A toggles all slides. Buttons provide touch access. Long slides scroll normally. Reveal feedback is deliberately public. A no-JavaScript reading fallback and print styles are included; printing itself was not verified. Written notes/tasks are text alternatives.

## Verification
The unchanged read-only validation workflow passed the complete Topic 18 candidate in [run 323](https://github.com/mravariya/CS9618/actions/runs/50786514929), commit eba3bc7045cbd54b9d358ac108a1471e81c693d5, before completion-gate upgrade. Its raw job log showed all 28 AITests methods passing, Ran 28 tests / OK, and the repository-wide PASS for gates, local links, offline assets and reference tests. All 13 committed artefacts matched authored source after trailing-whitespace normalisation. Immutable committed-source browser frames checked all 36 slide positions at 390px and 1280px with notes/reveals shown: no horizontal overflow. Selector, Previous/Next, Home/End, arrows and Show all/return worked. GitHub CSP required explicit execution of the unchanged deck script in those frames. Separate isolated previews fetched the public committed deck and ran it automatically, showing the phone graph and desktop feedback/notes with no reported page errors. Nothing was published. Actual local ZIP extraction and third-party video playback/caption accuracy were not tested.

Run from the repository root with Python 3.10+:

```sh
python -m unittest discover -s topics/18-artificial-intelligence -p 'test_*.py' -v
python tools/validate.py
```

## Model limits and teaching integrity
The standard-library activities rank supplied frontier rows, evaluate a threshold unit, make linear predictions/measure MSE, perform one linear-unit gradient update and score a finite reward sequence. They do not construct/search graphs, train a multilayer network or learn a reinforcement policy. Tests sample the documented tiny-data contracts; extreme floating-point overflow, every possible input and written explanations are not proved by a green suite. No real data, network, accounts or third-party packages are used.

Student starters are copied into a separate working folder as solutions.py; do not overwrite the teacher reference. Teacher answers, tests, notes and reveals are public: omit them from classroom handouts as appropriate but do not claim secure unseen assessment. All questions, explanations and guidance are original, not Cambridge questions or official marking material. Official materials are linked, not mirrored.

[Official syllabus](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) · [Cambridge overview](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/) · [Official past-paper listings](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/)
