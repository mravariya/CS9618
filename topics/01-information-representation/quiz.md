# Formative checkpoints — 15 marks

Original low-stakes questions; 1 mark each. Use Q1–5 after Lesson 2, Q6–10 after Lesson 5 and Q11–15 after Lesson 6 (5 minutes each). Collect explanations orally even when the mark is binary. Cut off the answer section for student handouts.

1. Convert 00101110₂ to denary.
2. Write decimal 46 as unsigned BCD, preserving both digit nibbles.
3. State the smallest eight-bit two's complement value.
4. True/false: an outgoing carry always proves signed overflow.
5. How many bytes are in 2 KiB?
6. A supplied table assigns M the value 77. Write its eight-bit binary code.
7. Does Unicode require exactly two bytes for every character?
8. How many distinct pixel codes can 5 bits represent?
9. Estimate bytes for a 40×20 bitmap at 4 bits/pixel, no headers/padding.
10. Name which audio parameter controls the number of available amplitude codes per sample.
11. Encode AAABB using (count,symbol) pairs.
12. If source symbols cost 1 byte and pairs cost 2 bytes, how many bytes does that encoding use?
13. Calculate bytes for 1 second, 8000 Hz, 8-bit mono PCM, no header.
14. Name the compression class required to restore program source exactly.
15. Name the more natural source representation for a geometric crest enlarged from badge to banner.

---
## Answer key and next teaching move
1. 46. If wrong, return to weighted columns rather than decimal concatenation.
2. 0100 0110. If 00101110, separate the two digits physically with cards.
3. −128. If −127, compare one's complement with two's complement.
4. False. Demonstrate −1+1 at eight bits.
5. 2048. Contrast kB.
6. 01001101. Mapping supplied; no memorised code required.
7. No. Use UTF-8 A and é as counterexamples.
8. 32. Distinguish number of values from maximum unsigned value (31).
9. 400. Check the division by 8.
10. Sampling resolution / bit depth. Contrast rate with a time-axis sketch.
11. [(3,A),(2,B)]. Accept a clear equivalent pair notation with count first.
12. 4. Two pairs, not five pairs.
13. 8000. Do not divide samples/second by eight before multiplying depth.
14. Lossless. Ask why a single changed symbol can matter.
15. Vector. Ask for the scaling reason.

Suggested response: at 4/5 or 5/5 on a checkpoint, attempt the matching practical extension. At 3/5, correct and explain both mistakes. At 0–2/5, use the worked example with a partner before moving on. These are teaching decisions, not official grade thresholds.
