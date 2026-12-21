# Topic 1 — Student reading

Original explanations; map: 9618 sections 1.1, 1.2, 1.3. Read alongside worked examples, not instead of practising on paper. All bit patterns below specify an interpretation.

## 1.1A Bits, quantities and place value
A bit has two possible values. In this course a byte has eight bits. A stored pattern does not carry a unique meaning: 01000001 could be unsigned 65 or a character under an agreed code. The program and format supply the interpretation. Two stable electronic states can be distinguished despite small disturbances; binary digits describe these states, not tiny printed zeroes inside a chip.

| Prefix | Bytes per unit | Prefix | Bytes per unit |
|---|---:|---|---:|
| kB (kilo) | 10^3 = 1000 | KiB (kibi) | 2^10 = 1024 |
| MB (mega) | 10^6 | MiB (mebi) | 2^20 |
| GB (giga) | 10^9 | GiB (gibi) | 2^30 |
| TB (tera) | 10^12 | TiB (tebi) | 2^40 |

Use B for bytes and b for bits. Do not silently treat kB as KiB. A 4096-byte payload is 4 KiB but 4.096 kB. A storage device labelled 1 TB contains 10^12 bytes (before formatting); expressed in TiB this is 10^12 / 2^40, about 0.9095 TiB. A smaller displayed number need not mean missing physical storage.

In a positional base b, a digit d at position p contributes d × b^p, counting positions from zero on the right. The eight unsigned binary columns are 128, 64, 32, 16, 8, 4, 2, 1.

**Worked conversion:** 10110110₂ = 128 + 32 + 16 + 4 + 2 = 182₁₀. To go back, subtract the largest fitting power of two: 182−128=54, −32=22, −16=6, −4=2, −2=0. Mark those columns with 1; all others are 0. Repeated division by two is another valid method: read the remainders upwards.

Hexadecimal uses 0–9 then A–F for values 10–15. Four bits have 16 possible patterns, so group from the right in fours: 1011 0110₂ = B6₁₆. Check: 11×16+6=182. A leading zero changes width, not unsigned value. Hex is a compact human notation for bits, useful for memory addresses, diagnostic dumps and RGB colour components; the hardware has not switched to sixteen stable states.

**Check A:** Convert 6D₁₆ to eight-bit binary and denary. Answer: 0110 1101₂; 6×16+13=109.

## 1.1B Decimal digits are not the same as a binary integer
Binary coded decimal (BCD) stores each decimal digit separately in four bits. Decimal 58 becomes 0101 1000 in BCD, but 0011 1010 as an eight-bit binary integer. The BCD nibbles 1010–1111 are not valid decimal digits in this simple unsigned format. Digit-oriented decimal displays and decimal data entry can use BCD because each digit can be handled independently; the cost is unused patterns and, for many values, more bits. Do not claim BCD is always smaller or that BCD itself is an arithmetic algorithm.

**Check B:** Decimal 204 in BCD is 0010 0000 0100 (12 bits); its unsigned binary form is 11001100 (8 bits). No sign nibble is assumed.

## 1.1C Signed representations and arithmetic
Always state the width before forming a complement. At eight bits, +19 is 00010011. Its one's complement negative is 11101100: invert every bit. One's complement has two zero patterns, 00000000 and 11111111, and range −127 to +127. If adding in this representation, an outgoing carry is added back at the low end (end-around carry); do not use that rule for two's complement.

For two's complement −19, invert +19 and add one: 11101100 + 1 = 11101101. In n bits the leftmost column has weight −2^(n−1); other columns retain their positive weights. Decode 11101101 as −128+64+32+8+4+1 = −19. The range is −2^(n−1) to 2^(n−1)−1; in eight bits it is −128 to +127. There is only one zero. The most negative value has no positive counterpart within the same width. A leading 1 is not simply a minus sign attached to the remaining unsigned digits.

Unsigned n-bit range: 0 to 2^n−1. An eight-bit pattern 11101101 is therefore either 237 unsigned or −19 signed two's complement. Write the interpretation in your answer.

**Addition:** add columns with carries. At eight bits, 00101101 + 00010110 = 01000011, so 45+22=67. For 23+(−9), encode −9 as 11110111, then 00010111+11110111 = 1 00001110. Keep the eight result bits: 00001110 = 14. In two's complement the ninth carry is discarded; it alone does not establish signed overflow.

**Subtraction:** compute A−B as A plus the two's complement of B, keeping width fixed. For 17−29: 00010001 + 11100011 = 11110100. Decode −128+64+32+16+4 = −12. Verify against denary arithmetic rather than merely trusting the procedure.

**Overflow:** the mathematical result is outside the chosen range. With eight-bit signed arithmetic, 100+40 produces 10001100, interpreted as −116. Both inputs were positive but the stored result is negative: signed overflow. With eight-bit signed 127+1, overflow occurs even though there is no outgoing ninth carry. Conversely −1+1 produces an outgoing carry but no signed overflow. For signed addition, equal input signs and a different result sign indicate overflow. For subtraction, compare the mathematical difference with the range; the addition rule applies after forming A+(−B), with care at the minimum negative boundary.

**Check C:** Four-bit two's complement 0110 + 0011 gives 1001, which decodes as −7; the true answer 9 exceeds +7. This is not a valid stored answer to 6+3.

## 1.1D Characters and encodings
A character set assigns numbers to characters; an encoding determines how those numbers are stored. Original ASCII uses seven bits for 128 codes, including control characters. So-called extended ASCII is not one worldwide agreed eight-bit table: different code pages may interpret the same byte differently. Unicode assigns code points across many writing systems; UTF-8 is one encoding of those points and uses a variable number of bytes. Unicode does not mean every character occupies 16 bits. A visible symbol may even involve multiple code points; this last detail is enrichment, not a required code-table memorisation exercise.

Given a table in an examination, look up the supplied code and show the requested representation. For example, if the supplied table maps Q to decimal 81, Q is 01010001 as an eight-bit stored byte. We supply the mapping here: no memorised character code is needed. UTF-8 stores A in one byte and é in two bytes. A document of three displayed characters need not be three bytes. Metadata stating an encoding prevents incorrect interpretation; a larger repertoire alone cannot fix reading a file under the wrong encoding.

## 1.2A Bitmaps and vectors
A bitmap is a grid of pixels. Each pixel is assigned a coded colour. An image's pixel dimensions describe its stored grid, while screen resolution describes a display's pixel grid: showing a low-resolution image on a high-resolution screen does not invent missing detail. A file header may describe dimensions, bit depth and format.

With d bits per pixel there are at most 2^d distinct pixel codes. For a simplified uncompressed bitmap, payload bits = width × height × d; divide by eight for bytes. If asked for actual format storage, row padding, palettes and headers may matter. Do not invent them when a question explicitly says to ignore them, and do not apply this formula to the size of a compressed JPEG.

**Worked size:** 320×200 pixels, 6 bits per pixel, packed contiguously and with no header/padding: 320×200×6 = 384000 bits = 48000 bytes = 48 kB = 46.875 KiB. Increasing to 12 bits per pixel doubles the payload and permits more colour codes; it does not change the number of pixels. Doubling both dimensions multiplies pixel count, and therefore this payload, by four. Neither change guarantees the source actually contains extra useful detail.

A vector drawing stores objects and properties, such as a circle with centre (20,30), radius 8, fill red and stroke black. A drawing list specifies the objects, coordinates, colours and layer order. Rendering turns those descriptions into display pixels. Scaling coordinates allows clean enlargement of suitable shapes, whereas enlarging an existing bitmap may reveal its grid. Vectors are effective for logos, diagrams and technical drawings; bitmaps naturally represent detailed photographs. Vectors are not guaranteed smaller: a very complex drawing list can be large. A vector graphic is not a sequence of instructions containing every individual pixel.

**Check D:** Choose a format for a school crest used on a badge and a large banner: vector source, because geometric objects can be re-rendered at different sizes. A scanned photograph of the sports day is naturally bitmap data. Explain the properties of the actual task, not just 'higher quality'.

## 1.2B Sound
An analogue signal varies continuously. Sampling measures its amplitude at regularly spaced instants. Quantisation assigns each measurement to one of a finite set of permitted levels; the resulting digital values are encoded as bits. Sampling rate, in Hz, is samples per second per channel. Sampling resolution (bit depth) is bits per sample; d bits allow 2^d possible codes.

Increasing rate records samples more frequently and can preserve a wider frequency range when the recording chain is appropriate. Increasing bit depth permits finer amplitude steps, reducing quantisation error. Neither changes the other quantity. Joining sample points with a staircase is a diagram convention, not a literal description of the reconstructed sound wave.

For uncompressed audio: bits = rate × duration × bit depth × channels. Divide by eight for bytes. This ignores headers and assumes fixed-width samples.

**Worked size:** 12 s of stereo at 24000 Hz and 16 bits per sample: 24000×12×16×2 = 9216000 bits = 1152000 bytes = 1.152 MB. Mono would halve the payload. Doubling duration or rate doubles payload; raising depth from 8 to 12 bits multiplies payload by 1.5, not by 2. More samples do not increase the number of amplitude codes per sample. A high sampling rate cannot repair clipping already present in a source recording.

## 1.3 Compression
Compression uses fewer stored or transmitted bits for a representation, when the data permits it. Benefits include lower storage use and transfer time at fixed bandwidth; decompression adds computation and some formats are unsuitable for editing. No lossless method can shrink every possible input: its descriptions and overhead must also be represented.

Lossless compression allows exact recovery of the original encoded data. Use it for program source or text records where a changed symbol could change meaning. Lossy compression discards selected detail so the decoded version is not bit-for-bit identical; it can be suitable for listening copies of music when a small file is more important than exact recovery. Repeated lossy saves may introduce further degradation. Lossy does not mean random corruption, and lossless does not mean no reduction in size.

Run-length encoding (RLE) replaces repeated adjacent values with a value/count description. We will use an explicitly defined format: (count, symbol). Thus AAAAABBCCCC gives (5,A),(2,B),(4,C). Counts total 11. Keep the pair order specified by a question; do not assume every real file uses this exact layout.

**Worked storage:** suppose each original symbol is one byte, each count is one byte, and each symbol in a pair is one byte. Original = 11 bytes; three pairs = 6 bytes. Define compression ratio here as original/compressed: 11/6 ≈ 1.83:1. Percentage saving = (11−6)/11 × 100 ≈ 45.45%. State the convention: some sources report compressed/original instead. For ABCD, four pairs occupy 8 bytes, worse than the original 4. A run of 300 identical bytes must be split if a count is limited to 255: (255,A),(45,A), costing four bytes.

Text can exploit repeated runs, strings or symbol patterns with lossless methods. Bitmap areas of one colour can benefit from RLE; a noisy photograph often will not. Vector files can use compact/reused object descriptions and lossless compression of the stored descriptions. Simplifying curves or removing objects is lossy and may be unacceptable for an engineering drawing. Audio may use lossless prediction/redundancy reduction (e.g. FLAC) or lossy perceptual coding for distribution. Learn the principle and task trade-off; codec internals are not needed here.

**Decision frame:** identify the data, state whether exact reconstruction matters, name the expected redundancy or expendable detail, then explain the consequence for size and use. 'Use compression because it is better' earns no useful explanation.

## Independent retrieval
Without looking back: explain why the same byte can represent −1 or 255; distinguish sampling rate and depth; calculate a bitmap payload; predict RLE expansion; justify one lossy and one lossless use. Check reasoning against the examples above and use post-class.md for spaced practice.
