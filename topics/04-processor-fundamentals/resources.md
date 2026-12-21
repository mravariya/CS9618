# Topic 4 — curated free resources and videos

Link review: 21 December 2026. These are optional supplements, not a replacement for the original offline pack. Pages/listings were inspected; video playback, captions, regional availability and downloads were not tested. No external file is mirrored here. Course architectures differ: do not copy Hack or Beta register conventions into a 9618 question with its own instruction table.

## Official scope and practice sources
- [Cambridge 9618 syllabus, 2027–2029, version 3](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf): Topic 4.1–4.3, printed pp.19–22. Authoritative scope and example instruction notation. Linked, not reproduced.
- [October 2026 update notice](https://www.cambridgeinternational.org/Images/747147-2027-2029-syllabus-update.pdf): confirms version 3 and the page-43 link update. Check for future updates before teaching a cohort.
- [Official past-paper listing](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/): use lawfully through Cambridge. Older series are practice, not proof of 2027 alignment. Never redistribute questions or official marking files through this repository. Paper 3 is Advanced Theory; Paper 4 is Practical. See ../../curriculum/assessment.md for the course assessment map.

## Architecture and assembly extension
- [Nand2Tetris project 4: machine language](https://www.nand2tetris.org/project04): free author-published project page for exploring a different instruction set and CPU emulator. Ask students to identify how its registers/format differ from the accumulator model before trying it.
- [Nand2Tetris project 5: computer architecture](https://www.nand2tetris.org/project05): optional advanced construction of a CPU/memory system. Compare with our labelled data path; building its HDL platform is not required for Topic 4.
- [Nand2Tetris project 6: assembler](https://www.nand2tetris.org/project06): extension for students ready to implement symbol handling/translation. Its Hack encoding is not Cambridge's sample instruction set.
- [Python integer bitwise operations](https://docs.python.org/3/library/stdtypes.html#bitwise-operations-on-integer-types): language reference for Lab 4–5. Python integers are not inherently eight-bit registers; discuss why our model deliberately masks results.

## Free video lesson listings (MIT OpenCourseWare, Chris Terman)
- [14.2 Caches and the Memory Hierarchy — topic videos](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c14/c14s2/): teacher-select an introductory cache segment for 4.1; ask how a hit avoids a slower access. Later cache design details exceed this AS topic.
- [18.2 Devices and Interrupts — topic videos](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c18/c18s2/): use to compare polling with interrupt notification in 4.1. Return to the simpler boundary/save/ISR/restore trace required by this pack.
- [10.2 Assembly Language, Models of Computation — topic videos](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c10/c10s2/): conceptual enrichment for 4.2, not a source of 9618 mnemonics. Ask students to separate general translation/control-flow ideas from Beta-specific conventions.

All core learning is available in reading.md, slides.html and the local Python tasks if any link/video is unavailable. These external authors retain their own licensing; link rather than rehost. No Cambridge endorsement is implied.
