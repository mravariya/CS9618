# After class — retrieval and feedback

Use paper first, then check. Retry any wrong item after 48 hours and one week; explain the correction in a sentence. Submit working, not only answers. Each set takes about 12 minutes.

## L1: representations
1. Convert 93 to eight-bit binary and hex.
2. Write decimal 93 in BCD.
3. Express 3072 bytes in KiB and kB.
**Key:** 01011101, 5D; BCD 1001 0011; 3 KiB, 3.072 kB. Different meanings require different interpretations.

## L2: signed arithmetic
1. Encode −37 in eight-bit one's complement and two's complement.
2. Calculate 18−31 in eight-bit two's complement, showing the addition.
3. Does 01111111+00000001 overflow as signed? As unsigned?
**Key:** +37=00100101, one's=11011010, two's=11011011. 00010010+11100001=11110011=−13. Signed true (+128 cannot fit); unsigned false (128 fits).

## L3: characters and code
1. A supplied table says R=82. Show R as an eight-bit binary byte.
2. Why might a byte from one extended-ASCII code page display incorrectly under another?
3. Use Python to compare len('café') with len('café'.encode('utf-8')).
**Key:** 01010010. The code-to-symbol mappings differ. Python gives 4 code points and 5 bytes for this string; do not generalise len(text) to number of visible symbols for every Unicode string.

## L4: graphics
1. Estimate payload bytes for 100×80 pixels at 4 bits per pixel, ignoring headers/padding.
2. Now double both dimensions. How does size change?
3. Give two object properties, other than type, for a vector rectangle.
**Key:** 4000 bytes. 16000 bytes, fourfold. Accept position, width/height, fill, stroke, layer order.

## L5: audio
1. Estimate uncompressed bytes for 5 seconds of mono, 16000 Hz, 8-bit samples.
2. Keep everything else fixed but use 16 bits per sample: size?
3. Which improves amplitude precision: rate or depth?
**Key:** 80000 bytes; 160000 bytes; depth (more permitted levels). Explain the independent roles.

## L6: compression
1. RLE-encode BBBBAAC under (count,symbol).
2. At two bytes per pair and one per source symbol, calculate percentage saving.
3. Would exact school attendance records be suitable for lossy compression?
**Key:** [(4,B),(2,A),(1,C)]; original 7, compressed 6, saving 1/7×100≈14.29%; no, exact recovery matters.

## One week later: mixed retrieval (10 minutes)
Explain, with one counterexample each: (a) an outgoing carry proves signed overflow; (b) a vector is always smaller; (c) RLE always compresses; (d) Unicode always uses two bytes. Use −1+1; a very complex vector; alternating symbols; UTF-8 A. Score one for a valid counterexample and one for its explanation (8 total). At 6/8 or lower, revisit the relevant worked examples before the summative assessment.
