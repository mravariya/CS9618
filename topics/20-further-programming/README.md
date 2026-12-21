# Topic 20 — Further programming
Status: COMPLETE

Cambridge 9618, examinations 2027–2029, version 3. §20.1 Programming Paradigms then §20.2 File Processing and Exception Handling. Official printed p.38 was downloaded and directly checked before authoring on 21 December 2026. Independent original teaching pack, not endorsed by Cambridge. **Paper 3 is Advanced Theory; Paper 4 is the programming Practical. Low-level and declarative programming are excluded from Paper 4.**

## Open the lesson
Download and extract the repository ZIP, open the [launcher](../../index.html), then Topic 20; or open [slides.html](slides.html) directly. GitHub previews HTML source rather than executing it. No server, CDN, package installation, external font or network asset is needed by the deck.

Teacher: start with the [six-lesson manual](instructor.md), including timing, pedagogy, misconceptions, support/stretch and the section/component map. Students: [substantial reading](reading.md), [pre-class diagnostic](pre-class.md), [post-class retrieval/transfer](post-class.md), [five labs and challenges](practicals.md), [starter](starter.py), [20 formative checks and feedback](quiz.md), [original 40-mark assessment](assessment.md). Teacher reference: [solutions](solutions.py), [28 test methods](test_solutions.py), [separate original marking guidance](mark-scheme.md), [primary documentation and two optional free videos](resources.md).

## Section map
- **20.1:** paradigm versus language; low-level code with immediate, direct, indirect, indexed and relative addressing; imperative/procedural variables, constructs, procedures/functions; OOP class design, objects/instances, attributes/properties, methods, inheritance, polymorphism, containment/aggregation, encapsulation, getters and setters; declarative facts, rules and goals with bindings/failure.
- **20.2:** read/write/append modes and resource closure; record reading/writing; serial, sequential and random-file processing; exception meaning, appropriate handling, raising, specific handlers and cleanup.

Worked low-level examples use an explicitly declared toy accumulator notation, next-instruction PC and word-address units. Do not assume its syntax/conventions apply to another machine. OOP examples use Item/Kit/Basket to distinguish is-a from has-a and shared object references. Python underscore attributes are a convention, not enforced privacy.

## Practical boundaries and safety
The low-level Python helper models operand resolution, not assembly execution; the declarative Python helper is a fixed relational join returning a set, not a Prolog interpreter. Small Prolog-style facts/rules/goals are taught separately for Paper 3. File models use validated CSV and a bounded direct-address 16-byte binary slot format (not hashing); sequential merge insertion is a challenge, not an implemented reference feature. File writes are not transaction-safe or concurrent database operations. Small invented data, temporary directories and Python standard library only; no network/accounts/personal data. Public answers and tests are not secure assessment storage. Low-level and declarative programming are excluded from Paper 4.

The record schema restricts labels to 1–8 printable ASCII characters; integer keys/quantities have stated signed-32-bit limits. Random capacity is capped at 1000 slots. Modes w/wb truncate, so run only in disposable scratch paths. The automated tests use TemporaryDirectory. A passing suite checks specified cases, not every possible input or the quality of written explanations.

## Slide access
36 self-contained slides with original trace tables, address/data arrow flows, code examples, a check/feedback and teacher prompt per slide. Previous/Next, slide selector, Home/End and arrows navigate when focus is not inside controls; N toggles notes and A toggles all. Buttons provide touch alternatives. Long slides scroll normally. No-JavaScript reading fallback and print styling are included; dedicated screen-reader/printing testing is not claimed. Do not hand out the public answer sections during an assessed attempt.

## Verification — 21 December 2026
The unchanged read-only validation workflow passed the complete Topic 20 candidate in [run 359](https://github.com/mravariya/CS9618/actions/runs/50801956424), commit 0c2190dcbeeac2ce8a82e39c4fc93be7a825b893, before the completion-gate upgrade. Its raw job log showed all 28 new ProgrammingTests methods passing, Ran 28 tests / OK, and the repository-wide PASS for gates, local Markdown/HTML links, offline assets and reference tests. All 13 committed artefacts matched authored source after trailing-newline normalisation. Separate private previews fetched the committed public deck and automatically ran its script at 390px and 1280px; all 36 slide positions were checked with notes and feedback open, with no horizontal overflow. Previous/Next, selector, Home/End/arrows, notes and Show all/return checks passed; the desktop preview reported 10/10 control checks. Touch/button and feedback interactions also worked in the previews, with no reported page errors. Nothing was published. Actual local ZIP extraction, printing, screen-reader behaviour and third-party video playback/caption accuracy were not tested.

Run from repository root:

    python -m unittest discover -s topics/20-further-programming -p "test_*.py" -v
    python tools/validate.py

Starter stubs deliberately raise NotImplementedError. To test personal work, follow the scratch-folder instructions in practicals.md rather than overwrite the committed reference.

## Official sources and copyright
[Cambridge 9618 overview](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/) · [official syllabus, printed p.38](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) · [official past-paper listings](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/) · [assessment/component guide](../../curriculum/assessment.md).

All new questions, explanations and marking guidance are original. No official questions, schemes or syllabus prose are mirrored. Topic 20 ends the subject-content sequence: all 20 topics are now complete; no Topic 21 is implied.
