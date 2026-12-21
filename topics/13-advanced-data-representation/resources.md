# Topic13 — Curated free resources

Checked21 December2026. These links supplement original teaching; they are not mirrored files. Core slides work offline; external sites and videos require a connection. Listings/pages were inspected, but end-to-end playback and caption accuracy were not verified. Preview for the class; language versions and external availability may change.

## Authoritative Cambridge references
- [9618 overview](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/) — syllabus and assessment context.
- [2027–2029 syllabus, version3](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) — printed pp.32–33, sections13.1–13.3. Cover and update page identify version3; use its exact scope, not this pack as authority. Paper3 is Advanced Theory; Paper4 is Practical.
- [2027–2029 pseudocode guide](https://www.cambridgeinternational.org/Images/721401-2027-2029-pseudocode-guide.pdf) — user-defined types, references, records and file notation. Original examples here use new names/scenarios; no guide pages are copied.
- [Official past-paper listings](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/) — lawful source for official practice and schemes. Older series are not proof of current alignment. No past-paper question or marking scheme is reproduced in this topic.

## Primary documentation and reading
- [Python Enum](https://docs.python.org/3/library/enum.html) — official description of named alternatives. Before lab1, explain why a State member differs from the integer used internally.
- [Python floating-point tutorial](https://docs.python.org/3/tutorial/floatingpoint.html) — representation error and output display. After lab5, explain why a displayed decimal is not necessarily the exact stored rational. Python's usual float model is NOT our tiny two's-complement classroom format.
- [Python Fraction documentation](https://docs.python.org/3/library/fractions.html) — exact rational arithmetic for independent lab oracles. Construct the target from integer numerator/denominator; converting an already approximate float preserves that approximation, not necessarily the intended decimal rational.

## Free video lessons — institutional listing pages
1. [MIT OpenCourseWare6.006, Lecture8: Hashing with Chaining](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-fall-2011/resources/lecture-8-hashing-with-chaining/) — free video/download listing about hash tables and collision chains. Use selected collision/addressing discussion after lab3; chaining is an alternative to our linear probing. Question: why must a lookup distinguish full keys after computing an address? Complexity notation is optional extension, not a replacement for file-organisation reasoning.
2. [Harvard CS50x2024, Data Types short](https://cs50.harvard.edu/x/2024/shorts/data_types/) — free short-video listing with associated materials. Use after13.1 to contrast built-in representation limits with problem-specific types. The language is C and its sizes/pointers differ from Python and our model; do not ask beginners to perform unsafe pointer arithmetic. Question: which facts depend on language/runtime and which belong to the domain design?

Teacher choice: the two video pages are supplementary, not required homework. Provide reading.md and a drawn/printed trace as accessible alternatives. No claim is made that either video alone covers the current Cambridge topic, or that captions have been checked. Do not copy externally licensed slides/video into the repository.
