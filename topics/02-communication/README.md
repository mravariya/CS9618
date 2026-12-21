# Topic 2 — Communication

**Status: COMPLETE — original classroom pack**

Cambridge 9618, examinations 2027–2029, syllabus version 3. Section 2.1 (networks including the Internet). AS; Paper 1 theory. Independent teaching material, not endorsed by Cambridge.

## Teaching destination
Plan a network, justify its trade-offs and explain how a named message reaches its destination. The instructor manual maps every component of 2.1 to teaching and assessment evidence; no syllabus objectives are copied here.

## Materials
- [36 offline teaching slides](slides.html) — six lesson blocks, diagrams/traces, answer reveals, teacher notes, keyboard navigation and print styling.
- [Student reading](reading.md) — original explanations and worked examples.
- [Instructor manual](instructor.md) — six timed 60-minute lessons, evidence map, misconceptions, pedagogy and differentiation.
- [Pre-class tasks and teacher key](pre-class.md).
- [Post-class retrieval/transfer and teacher key](post-class.md).
- [Python practicals and challenges](practicals.md) — five offline modelling labs with predictions, expected outcomes and extension guidance.
- [Python starter](starter.py), [reference solutions](solutions.py), [27-method test suite](test_solutions.py).
- [20 formative checks and teacher key](quiz.md).
- [Original 40-mark assessment](assessment.md) and [separate marking guidance](mark-scheme.md).
- [Curated free resources and videos](resources.md) — verified publisher listings; playback availability on school devices is not guaranteed.

## Start here
Download the repository ZIP, extract it and open the root [launcher](../../index.html) or this folder's slides.html in a browser. GitHub's HTML preview shows source, not a running slide presentation. No server, external scripts, fonts or packages are needed. Scroll works with scripting disabled. With scripting enabled use Previous/Next or Left/Right, Page Up/Down, Home/End; Teacher notes toggles prompts. Check answer reveals model answers. Print includes teacher notes, so check settings before printing student handouts.

Read instructor.md before class. Give students the task files but remove teacher keys/solutions when assessing; answers in this public repository cannot be hidden. Suggested teaching time: six 60-minute lessons plus a 60-minute assessment. These are local planning suggestions, not a Cambridge scheme of work.

From repository root, run:

~~~sh
python -m unittest discover -s topics/02-communication -p "test_*.py" -v
python tools/validate.py
~~~

Python 3.10+, standard library only. Labs use synthetic data and no live network access. Topic 2 is assessed as Paper 1 theory; these simulations support understanding. Paper 3 is Advanced Theory; Paper 4 is the programming Practical.

## Completion gate and verification
Completed 21 December 2026. All 13 planned artefacts are present. Reference tests and repository checks passed in the read-only [validation workflow](https://github.com/mravariya/CS9618/actions/runs/50703790736); validation now checks every complete/candidate pack, not just Topic 1. The committed 36-slide HTML was rendered privately at desktop (1280×800) and phone (390×844) sizes; navigation, notes and answer reveals worked without reported page errors or horizontal overflow. External resource listings were checked; video playback was not tested. See resources.md for scope and access caveats.

Next unfinished topic: [Topic 3 — Hardware](../03-hardware/README.md), sections 3.1–3.2. Its skeleton gate remains unchanged.

Official references: [Cambridge overview](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/) · [2027–2029 version 3 syllabus](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf), 2.1 pp.16–17 · [official past-paper listings](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/). All questions, rubrics and explanations are original; no official assessment text or PDFs are mirrored.
