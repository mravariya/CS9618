# Python laboratory — predict, implement, test, explain

Original exercises for Topic 1 understanding, not official Paper 4 tasks. Python 3.10+, no packages or internet. Pair roles: driver writes; navigator predicts and checks. Swap every 10 minutes. Start with starter.py; solutions.py is a reference only after a genuine attempt.

## Setup and evidence
Copy starter.py into a working directory. Work in functions, not an input menu. For the repository tests, edit the repository's starter.py copy then run from the root:

`CS9618_STUDENT=1 python -m unittest discover -s topics/01-information-representation -p 'test_*.py'`

Windows PowerShell: set `$env:CS9618_STUDENT='1'` first, then run the same Python command without the environment prefix. Clear the variable afterwards with `Remove-Item Env:CS9618_STUDENT`. To run reference tests, leave it unset. Early NotImplementedError failures are expected until tasks are implemented.

For every lab submit a prediction, a trace of one example, the source, a normal/boundary/invalid test table, actual results and one explanation of a failure you fixed. No screenshots are required where text test logs are clearer.

## A — representation workbench (Lesson 3, 25 minutes)
Implement to_base(value, base) using repeated division. Do not call bin, hex or format inside this function. Accept non-negative integers and bases 2 or 16; reject negative/non-integer inputs with ValueError. Special case zero. Explain why remainders are collected in reverse order.

Expected: (182,2) → '10110110'; (182,16) → 'B6'; (0,2) → '0'; (−1,2) rejected. Extension: implement the reverse conversion without int(text,base) and reject invalid digits.

Implement signed_value(bits): decode a non-empty binary string as two's complement. For a leading 1, subtract 2^width from the unsigned value. Expected '11101101' → −19, '00000000' → 0, '10000000' → −128; '102' rejected. Investigate why Python integers do not automatically overflow at eight bits.

## B — fixed-width arithmetic (Lesson 3, 10 minutes plus homework)
Implement add_fixed(a,b,width), returning the stored bit string and a Boolean signed-overflow flag. Check input ranges first; then wrap the sum modulo 2^width. Compute overflow by comparing the mathematical sum with the signed range, not by checking the outgoing carry.

Expected (100,40,8) → ('10001100', True); (−1,1,8) → ('00000000',False); (−128,−1,8) → ('01111111',True); (128,0,8) rejected. Challenge: exhaustively test all four-bit input pairs and explain why both wraparound and the overflow flag are useful information.

## C — media budget (Lesson 4, 15 minutes; Lesson 5, 15 minutes)
Implement bitmap_bytes(w,h,d) and audio_bytes(rate,seconds,depth,channels). Bitmap dimensions/depth and audio rate/depth/channels are positive whole integers; duration is a non-negative whole integer. These are simplified contiguous bitstreams, no headers/padding. Round the final total up to bytes: (bits+7)//8, not each factor separately. Fractional duration and real format padding are deliberately out of scope.

Expected bitmap(320,200,6) = 48000; bitmap(1,1,1)=1. Audio(24000,12,16,2)=1152000; duration zero yields zero. Negative duration is rejected. Make a table comparing doubling width, doubling both dimensions, doubling sampling rate and doubling channels.

Challenge: for a 2000000-byte limit, how many whole seconds of 24000 Hz, 16-bit stereo fit, ignoring headers? Derive before coding. Expected floor(2000000/96000)=20 seconds, using 1920000 bytes.

## D — RLE that can expand data (Lesson 6, 20 minutes)
Implement rle_encode(text) → list of (count,symbol) pairs and rle_decode(pairs) → text. Split runs above 255. Empty input returns empty output. Decoder rejects counts outside 1..255, Boolean counts and symbols not exactly one character. This in-memory exercise is not a general file format: its two-byte cost model applies only to single-byte symbols. Unicode round-trip testing is useful, but do not pretend every Unicode symbol costs one byte.

Expected 'AAAAABBCCCC' → [(5,'A'),(2,'B'),(4,'C')]; 'A'*300 → [(255,'A'),(45,'A')]. Compare 'ABABAB' (6 source bytes, 12 encoded bytes under our cost model) with 12 A symbols (12 source bytes, 2 encoded bytes).

Challenge: implement a framed binary RLE format for byte values 0..255, rejecting corrupt/truncated pairs. Document length limits and demonstrate lossless round trips. This is compression/error handling, not encryption.

## Practical feedback rubric (12 marks, separate from theory test)
- Correct required behaviour across the four labs: 4 (one per lab group A/B/C/D).
- Meaningful normal, boundary and invalid tests with actual results: 3 (one each).
- Clear function names and no unnecessary repetition: 1.
- Working trace and explanation connecting code to representation: 2.
- Honest error analysis and a justified improvement: 2.

Teacher response: fix the model before the syntax. A fully functioning script without an explanation does not demonstrate full theoretical understanding.
