# Topic 1 — original marking guidance

Teacher copy, separate from student handouts. This is not an official Cambridge mark scheme. Award each point once, accept equivalent sound reasoning, and reward correct working even where an arithmetic slip follows. Do not award a claimed final value when it contradicts the shown method. No negative marks. Record error categories for reteaching rather than treating these marks as official grade boundaries.

## Q1 [8]
(a) 10011010 [1 correct high nibble 1001, 1 correct low nibble 1010]; 9A [1].
(b) 0100 [1] 0111 [1]; BCD codes each decimal digit separately rather than weighting the whole pattern as a base-two integer [1]. Binary-integer 47 would be 00101111; this is supporting explanation, not an extra mark.
(c) 6 KiB [1], 6.144 kB [1]. Units required.

## Q2 [8]
(a) +26=00011010, so one's complement 11100101 [1]; two's complement 11100110 [1].
(b) −27=11100101 [1]; 00001110+11100101=11110011 [1]; interpretation −13 [1]. Allow the addition mark after an incorrect operand only if the binary addition is correct for that operand and the method is explicit.
(c) 10010110 [1]; yes [1]; 150 exceeds the signed maximum +127 (range −128..127), so it cannot be represented [1]. A positive+positive → negative explanation with the stated signed interpretation also earns the explanation mark. Stored signed value is −106, not 150; not required separately.

## Q3 [4]
(a) 0101 [1] 1010 [1].
(b) Unicode provides a repertoire covering many writing systems [1], enabling the archive to represent them under a consistent agreed coding system rather than changing/relying on a limited code page [1]. Do not award 'more bytes' alone. Accept a correct encoding-interoperability explanation.

## Q4 [8]
(a) 240×160×5 [1] =192000 bits [1]; /8=24000 bytes [1]. Method marks available with a single arithmetic error.
(b) Four times [1].
(c) Vector crest because object geometry can be scaled and rendered cleanly [1]; bitmap photograph because a pixel grid represents its detailed sampled colour variation naturally [1]. Each mark requires representation plus contextual reason. Do not accept 'vector always smaller'.
(d) Metadata describing how to interpret the image data [1]; a valid example such as width/height or colour depth [1]. Header contents vary by format.

## Q5 [6]
(a) 22050×8×16×1 [1]; 2822400 bits [1]; /8=352800 bytes [1].
(b) Rate: more frequent time samples / potentially wider representable frequency range [1]; depth: more amplitude levels / finer quantisation [1]. Not merely 'better quality' twice.
(c) 705600 bytes [1]. Allow double the candidate's Q5(a) byte answer if units and doubling are clear (error carried forward).

## Q6 [6]
(a) [(6,C),(3,D),(2,A)] [2 for all three correct; 1 for two correct runs in order; 0 otherwise].
(b) 6 bytes [1]; (11−6)/11×100 = 500/11% ≈45.45% [1]. Accept exact fraction ×100. State any error-carried-forward award if using a plausible pair count from (a); negative saving is legitimate for an expanding encoding, not for this correct input.
(c) Exact code recovery is necessary; changing a symbol can change behaviour or validity [1].
(d) ABCD, ABAB, or another four-character input with at least three runs [1]. Three runs cost six bytes; four runs cost eight bytes, both exceed four source bytes.

## Feedback and moderation
Totals: Q1 8 + Q2 8 + Q3 4 + Q4 8 + Q5 6 + Q6 6 = 40. Suggested local mastery target: at least 32/40 **and** no missing section. At 24–31, reteach the two weakest error categories and reassess with new values; below 24, repeat guided examples and practical predictions before an alternative task. These bands guide teaching only.

Error categories: representation convention; fixed width/sign; arithmetic; units; contextual justification; encoding/compression distinction. Moderate a high/middle/low script with another teacher when available. Give 'one successful method, one precise correction, one next attempt' rather than a score alone.
