# Topic 1 instructor manual

## Readiness and coverage
Six 60-minute lessons plus a 60-minute topic assessment. These are **local suggested timings**, not a Cambridge scheme of work. Prerequisites: multiplication/division, powers, negative integers; minimal Python syntax can be supplied by paired programming. Use section 1.1 in Lessons 1–3, 1.2 in Lessons 4–5 and 1.3 in Lesson 6. Paper 1 is the main assessment destination; Python practicals are learning tools, not evidence that Topic 1 belongs to the Practical paper. The practical paper is Paper 4.

Materials: extracted repository, projector/browser, printed student tasks, mini-whiteboards, bit-column cards, optional paired Python 3.10+ computers. No internet, Manim, presentation framework or package installation is required. Read assessment.md and mark-scheme.md before teaching, and keep teacher answers out of handouts. This public repo cannot secure answers.

## Lesson sequence (every row totals 60 minutes)
| Lesson / deck block | Timed sequence | Checkpoint and response |
|---|---|---|
| 1 — L1, slides 1–6 | 0–5 diagnostic 109 place value; 5–15 model binary and hex with columns; 15–25 paired conversions; 25–35 contrast BCD/integer; 35–45 prefixes and units; 45–55 independent worked problems; 55–60 exit ticket. | Ask for decimal 58 in both encodings and a reason they differ. If many confuse them, postpone speed drills and separate decimal digit cards. |
| 2 — L2, slides 7–12 | 0–5 retrieval; 5–15 fixed-width signed models; 15–25 complements; 25–35 guided addition; 35–45 subtraction; 45–55 overflow counterexamples; 55–60 Quiz Q1–5. | Require width and interpretation before every calculation. If carry is used as the signed test, contrast 127+1 with −1+1. |
| 3 — L3, slides 13–18 | 0–5 retrieval of signed range; 5–15 ASCII/code-page demonstration; 15–20 Unicode/encoding; 20–45 Lab A; 45–55 Lab B start; 55–60 explain a failed test. | Hold a supplied code table; do not test memorised ASCII codes. Finish B as homework if needed. |
| 4 — L4, slides 19–24 | 0–5 pixel-grid sketch; 5–15 model bitmap storage; 15–25 independent calculation; 25–35 vector object list; 35–40 contextual choice; 40–55 Lab C bitmap function; 55–60 exit ticket. | Ask whether doubling both dimensions doubles size. Use a physical grid to repair a 'times two' answer. |
| 5 — L5, slides 25–30 | 0–5 retrieval; 5–15 sampling/quantisation sketch; 15–25 rate versus depth; 25–35 model size; 35–50 Lab C audio function; 50–55 Quiz Q6–10; 55–60 correct one misconception. | Separate time spacing from amplitude steps visually. Accept equivalent diagrams without relying on colour. |
| 6 — L6, slides 31–36 | 0–5 choose an exact-recovery scenario; 5–15 compression trade-offs; 15–25 RLE trace; 25–45 Lab D; 45–50 compare expanding inputs; 50–55 Quiz Q11–15; 55–60 justify a final choice. | Require an input that expands under the stated cost model. Missing this is a model error, not just arithmetic. |

After each lesson use post-class.md; before each use pre-class.md. Revisit missed items after 48 hours and one week. Assessment session: 0–5 instructions, 5–55 independent work, 55–60 final checks and collection. Suggested question time split within the 50 working minutes: Q1 9, Q2 11, Q3 5, Q4 10, Q5 8, Q6 7. Allow additional access arrangements according to the centre's policy; this is not administrative examination advice.

## Evidence map
| Section | Reading and slides | Practical | Formative / summative |
|---|---|---|---|
| 1.1 | Reading 1.1A–D; L1–L3 | A: conversions/signed decode; B: arithmetic | Quiz 1–7; assessment 1–3 |
| 1.2 | Reading 1.2A–B; L4–L5 | C: bitmap/audio budgets | Quiz 8–10,13,15; assessment 4–5 |
| 1.3 | Reading 1.3; L6 | D: RLE and expansion | Quiz 11–12,14; assessment 6 |

## Pedagogy: model → predict → explain → generalise
Use concrete column cards before formulas. Give a partially completed example, ask students to complete one step, then remove the scaffold. Ask for a prediction before running Python: a correct output without a mental model can conceal a misconception. Pair programming must include individual exit tickets so a strong partner cannot mask gaps. Use 'claim, because, example' for contextual justifications. Distinguish naming a property from explaining its consequence.

## Misconceptions and repair prompts
- **'Leading 1 means negative.'** Under what interpretation? Decode 11101101 both unsigned and signed.
- **'Two's complement means invert.'** Compare one's complement and two's complement for −19; add the missing one and verify by weighted columns.
- **'There are 256 positive values in signed eight-bit.'** Lay out −128..127 and count the zero once.
- **'Overflow equals carry.'** Pair 127+1 with −1+1; compare the true sum to the signed range.
- **'BCD is a shorter binary.'** Encode 204 digit by digit and compare widths.
- **'Unicode is fixed 16-bit.'** Compare UTF-8 A and é, avoiding the stronger and also false claim that one visible symbol is always one code point.
- **'More screen pixels adds image detail.'** Enlarge a small grid; distinguish original image data from display interpolation.
- **'Depth and sampling rate are the same.'** Change vertical levels while keeping horizontal points fixed, then reverse.
- **'Compression always shrinks.'** Cost ABCD at two bytes per RLE pair. State overhead assumptions.
- **'Lossy means invalid.'** Compare a listening copy with program source: acceptable loss is contextual.

## Differentiation and inclusion
Support: give 128..1 columns, a nibble lookup card, one worked example with a missing step and a units ladder. Read symbol-heavy prompts aloud. Use high contrast and labels, not colour alone. Deck can be scrolled on a phone or printed; all core text is in Markdown. Students without devices trace the same functions using input/output tables and pair with a device user later.

Stretch: exhaustive four-bit tests, the −128 negation boundary, chunked RLE counts and adversarial *compression inputs* (not security attacks). Do not extend into floating-point before Topic 13. No cryptanalytic activity is included.

## Marking and quality control
Use the separate original rubric, credit equivalent correct methods, and annotate carried-forward arithmetic explicitly. Grade by evidence of the intended concept, not by whether a student used our phrasing. Local mastery bands are not Cambridge grade thresholds. Re-teach the two largest misconception categories before retesting with fresh numbers.

Run reference tests before the first lab. Check link availability before assigning optional videos. Slide speaker notes carry prompts and worked answers; use the Notes button, and reveal each Check answer only after an attempt. Student screen should not display the notes or solutions during independent work.
