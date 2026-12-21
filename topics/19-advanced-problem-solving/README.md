# Topic 19 — Advanced problem-solving
Status: COMPLETE

Cambridge 9618, examinations 2027–2029, version 3. §19.1 Algorithms then §19.2 Recursion, checked against official printed p.37 on 21 December 2026. A Level: Paper 3 Advanced Theory; Paper 4 programming Practical. Independent original teaching pack, not endorsed by Cambridge.

## Open the lesson
Download/extract the repository ZIP, open [launcher](../../index.html), then Topic 19; or open slides.html directly. GitHub previews HTML source. No server, CDN, packages, fonts or network assets needed by the deck.

Teacher: start with [six-lesson manual](instructor.md), timing, pedagogy, misconceptions and component map. Students: [reading](reading.md), [pre-class](pre-class.md), [post-class](post-class.md), [five labs/challenges](practicals.md), [starter](starter.py), [20 formative checks](quiz.md), [original 40-mark assessment](assessment.md). Teacher reference: [solutions](solutions.py), [28 test methods](test_solutions.py), [original marking guidance](mark-scheme.md), [primary resources/two free video selections](resources.md).

## Section map and operation boundaries
- 19.1: linear/binary searches; insertion/early-exit bubble sorts; algorithms to find linked-list/BST items, insert stack/queue/list/BST items, delete stack/queue/list items; implementations of stack, queue, linked list, dictionary and binary tree; conceptual graph features/use; time/space comparisons with Big O.
- 19.2: recursive features/code/traces/uses, compiler support through runtime activation records, stacks and unwinding; factorial, index-based sum/binary search and inorder examples.

Graph structure CODE is not required; tree deletion is outside this pack's required set. Fixed-capacity array models make pointer/full/free invariants explicit. Dictionary is implemented from a pair list, not assumed hashing. BST is unbalanced, so worst search is linear. Sort functions return copies: O(n) extra storage for the wrapper, even though in-place cores use O(1) auxiliary memory. Small invented data only; no network, accounts, personal data or third-party Python modules. Avoid deep recursion and do not alter interpreter limits.

## Slide access and controls
36 self-contained slides with original tree/graph SVGs, labelled flows, trace tables, a question/feedback and teacher prompt per slide. Previous/Next, slide selector, Home/End and arrows navigate when focus is not on controls; N toggles notes, A toggles all. Buttons provide touch access. Long slides scroll normally. No-JavaScript reading fallback and print styles included. Text explains diagrams; dedicated assistive-technology testing is not claimed. Teacher notes/reveals/answers/tests are PUBLIC, not secure examination storage.

## Verification, 21 December 2026
The unchanged read-only validation workflow passed the complete Topic 19 candidate in [run 341](https://github.com/mravariya/CS9618/actions/runs/50795095447), commit 9ebb6dada5eb09a5fffb42f3f70894fdb28d3891, before completion-gate upgrade. Its raw job log showed all 28 AlgorithmTests methods passing, Ran 28 tests / OK, and the repository-wide PASS for gates, local Markdown/HTML links, offline assets and reference tests. All 13 committed artefacts matched authored source (trailing-newline normalisation for text comparisons). Immutable committed-source browser frames checked all 36 slide positions at 390px and 1280px with feedback/notes shown: no horizontal overflow. Selector, Previous/Next, Home/End and Show all/return worked in these frame checks. GitHub CSP required explicit execution of the unchanged deck script in the frames. Separate isolated phone/desktop previews fetched the same immutable public source and automatically ran its script; buttons, notes, feedback and all/return worked with no reported page errors. Keyboard shortcuts ignore focused controls by design. Actual local ZIP extraction, printing, screen-reader behaviour and third-party video playback/caption accuracy were not tested. Nothing was published.

Run from repository root:

    python -m unittest discover -s topics/19-advanced-problem-solving -p 'test_*.py' -v
    python tools/validate.py

Public tests are bounded functional evidence, not exhaustive proof, graph-code assessment or marks for written explanations. The implementation/contracts and limitations are described in reading/practicals. Topics 1–18 retained unchanged. Topic 20 remains SKELETON ONLY; continue there next after rechecking scope.

## Copyright and official sources
All new explanations/questions/guidance/code/diagrams are original, not reproduced Cambridge materials. Official scope and past-paper listings are linked, not mirrored: [official syllabus](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf), [Cambridge overview](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/), [official past papers](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/).
