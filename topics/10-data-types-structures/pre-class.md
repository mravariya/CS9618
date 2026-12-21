# Pre-class preparation — Topic 10

20–25 minutes, before lesson1. No coding experience with ADTs is assumed. Read the first section of [reading](reading.md), then attempt without reference answers. All examples are original.

## Student tasks
1. Choose and justify types for a kit code "004Q", count of lenses, measured mass, a one-letter bay, returned/not-returned and a due day. Explain why a numeric-looking identifier need not be numeric.
2. Describe what groups the fields of one loan. Is a type definition the same as one stored record?
3. Sketch five cells with indices3..7. State the lower bound, upper bound and number of elements.
4. A program ends after collecting three notes. Explain why a later run cannot rely on the old in-memory array alone.
5. Bring a written prediction: newest command undone first versus earliest waiting print job served first. Which order does each need? No ADT implementation code required.
6. Setup: confirm Python3.10+ if available; download/extract the repository and locate index.html and this topic's starter.py. If no computer is available, bring paper traces; do not create an account or install third-party packages.

## Readiness self-check
Can a Boolean contain the text "FALSE"? Is index0 necessarily valid? Does an empty file mean a missing file? Write one uncertainty to revisit. Do not open solutions/marking guidance until after your attempt.

---
## Teacher feedback — separate before distribution
1. STRING preserves zeros/letters; INTEGER whole count; REAL measurement; CHAR one symbol; BOOLEAN two states; DATE calendar value. Credit a contextual reason, not just a name.
2. A record instance stores one set of related named fields, possibly mixed types. The definition describes that shape; many instances can share it.
3. Bounds3 and7, inclusive count7-3+1=5. Index is a position, not the value in the cell.
4. Ordinary process memory is not retained for the next run; a saved file can persist. Saving is not equivalent to a backup guarantee.
5. Latest-first suggests stack; arrival-first suggests queue. A justification must mention which item should be removed first.
6. Offline operation requires extraction, not viewing HTML source on GitHub. Written alternatives are acceptable for preparation; practical execution can be paired in class.
Self-check: BOOLEAN uses logical values rather than arbitrary text; declared bounds determine whether0 is valid; an empty file exists with no lines whereas a missing file is absent. Use these responses diagnostically, not as a graded selection test.
