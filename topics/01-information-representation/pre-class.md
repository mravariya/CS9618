# Before each lesson — 10 minutes maximum

No video or paid account is required. Read the named part of reading.md. Write an attempt; uncertainty is useful diagnostic evidence.

| Lesson | Read | Prepare |
|---|---|---|
| 1 | 1.1A–B | Expand 109 in binary place values; predict whether decimal 24 has the same binary and BCD patterns. |
| 2 | 1.1C | Write the unsigned range for four bits. Predict whether a negative value needs a new physical kind of bit. |
| 3 | 1.1D | Find a text message with a non-English letter. Predict whether one visible character always means one byte. |
| 4 | 1.2A | Sketch a circle as a list of properties and as an 8×8 pixel grid. Which description scales more naturally? |
| 5 | 1.2B | Draw amplitude axes and mark four equally spaced measurement times. Which direction is time? |
| 6 | 1.3 | Encode five adjacent A symbols in a notation of your own; explain how a reader knows when the count ends. |

## Diagnostic key (teacher or self-check after attempting)
1. 109=64+32+8+4+1 → 01101101. Decimal 24 is 00011000 unsigned binary, 00100100 BCD.
2. 0–15 unsigned. Negatives use an agreed interpretation of ordinary bits; four-bit two's complement range is −8 to +7.
3. No: encoding matters. In UTF-8, A takes one byte and é takes two.
4. A vector object can be re-rendered after coordinate scaling. A fixed grid needs interpolation to enlarge, which cannot guarantee new detail.
5. Horizontal axis is time, vertical is amplitude. Quantisation will later limit permitted vertical values.
6. A count and symbol works only if the format is unambiguous. Our exercises specify (count,symbol) pairs, not concatenated decimal strings.

Access alternative: all preparation can be printed in monochrome. Bring no device for Lessons 1–2; Python practicals use paired devices later.
