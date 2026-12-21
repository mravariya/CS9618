# Curated resources — Topic 10

Checked 21 December 2026. Original explanations/tasks in this pack are independent and not Cambridge-endorsed. These are links, not redistributed PDFs/videos. Core slides/code work offline; these supplementary sources require internet. Public pages were read without a paid subscription; video playback, captions and every downstream download were not tested. Link availability is not a guarantee of future availability.

## Official alignment first
- [Cambridge 9618 overview](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/): choose the examination year, not a textbook's publication year.
- [2027–2029 syllabus, version3](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf): Topic10 sections10.1–10.4, pp28–29. Scope/order rechecked. Use the official document for precise requirements; this pack paraphrases and teaches through original examples rather than mirroring objectives. AS10.4 requires ADT use/traces and array representation explanations, not writing ADT pseudocode.
- [2027–2029 pseudocode guide](https://www.cambridgeinternational.org/Images/721401-2027-2029-pseudocode-guide.pdf): scalar declarations, arrays (section3), record notation (section4) and text files (section9.1). Use for notation; Python is a different language.
- [Official past-paper, examiner-report and specimen listings](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/): public selection includes older specimens; Cambridge cautions that older questions may not reflect the current syllabus. Recheck alignment before assigning. Link students to the listing rather than copying questions/mark schemes into this repository. No official question or marking prose is reproduced here. Additional School Support Hub access is school-controlled, not needed for this original pack.
- [Repository assessment alignment](../../curriculum/assessment.md): Paper3 is Advanced Theory; Paper4 is the programming Practical. Topic10 is AS Paper2 preparation.

## Free primary Python references
- [Python tutorial — Data Structures](https://docs.python.org/3/tutorial/datastructures.html): list operations, stacks, queue discussion and nested lists. Read alongside Labs2/3/5. Python lists are dynamic and can hold mixed types; the lab's fixed-capacity array contract is imposed, not automatically guaranteed. The tutorial's deque recommendation is useful for real Python queues but does not replace explaining an array-backed queue here.
- [Python tutorial — Input and Output](https://docs.python.org/3/tutorial/inputoutput.html): reading/writing text, modes, with blocks and file iteration for Lab4. Never experiment with overwrite mode on personal files.
- [Python dataclasses reference](https://docs.python.org/3/library/dataclasses.html): record-like class support for Lab1. Annotations are not a validation system; frozen=True is the reference model's immutable-copy choice, not a restriction on examination records. Avoid newer-version-only options when using Python3.10.

## Free video/course listings with guided viewing
- [Harvard CS50P Week6 — File I/O](https://cs50.harvard.edu/python/weeks/6/): public lecture/video, notes, transcript and subtitle listings were visible. Focus on open/with and line iteration; pause to predict the empty-file and blank-line results. CSV/PIL portions go beyond this topic's required line-file model. No certificate purchase is needed to read the public listing.
- [Harvard CS50x Week5 — Data Structures](https://cs50.harvard.edu/x/weeks/5/): public lecture and Shorts listings include Structures, Singly-Linked Lists, Stacks and Queues. Use the diagrams/order ideas for section10.4; the course's C pointers, trees, hash tables and tries go beyond this AS introduction. Follow the page's named Shorts links as needed. Translate diagrams to our array indices; do not assume raw C addresses are array positions.

These are two checked video listings, not a claim that videos were watched or accessibility tracks tested. Before class, choose an excerpt, verify playback/caption quality on the classroom connection and provide the pack's reading/trace alternative. No transcript or media is copied into the offline slides.

## Suggested study path
1. Read the matching subsection of reading.md and attempt its original trace.
2. Consult official notation only to resolve syntax; do not copy official examples as submitted work.
3. Use one relevant primary reference/video excerpt, then close it and solve a new case.
4. Return to quiz/post-class feedback and record a corrected rule with a counterexample.

For a final independent check, solve a new trace without the reference page open.
