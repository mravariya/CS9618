# Topic 1 summative assessment — student paper

**Original practice paper: not produced or endorsed by Cambridge.** Sections 1.1–1.3, Paper 1 style. 60 minutes, 40 marks. No calculator. Answer every question, show working, include units and respect the stated bit widths. No internet or code execution. This is a topic assessment, not a full 75-mark examination.

## 1 Numbers and storage [8]
(a) Convert denary 154 to eight-bit unsigned binary [2] and hexadecimal [1].
(b) Represent denary 47 using two BCD digit nibbles [2]. Explain how this differs from representing 47 as one binary integer [1].
(c) A payload contains 6144 bytes. Express this exactly in KiB [1] and kB [1].

## 2 Signed arithmetic [8]
(a) Represent −26 in eight-bit one's complement [1] and eight-bit two's complement [1].
(b) Calculate 14−27 using eight-bit two's complement arithmetic. Show the encoded negative operand, the binary addition and the denary interpretation of the stored result [3].
(c) Add 90 and 60 in eight-bit two's complement. Give the stored pattern [1], state whether signed overflow occurs [1], and explain using the representable range [1].

## 3 Characters [4]
(a) A supplied character table maps Z to denary 90. Give the eight-bit binary representation [2].
(b) An archive contains text in several writing systems. Explain one benefit of Unicode compared with relying on a single eight-bit extended-ASCII code page [2]. Do not claim that Unicode has a fixed byte length.

## 4 Graphics [8]
(a) An uncompressed bitmap contains 240×160 pixels at 5 bits per pixel. Ignore headers, palettes and padding. Calculate its payload size in bytes, showing working [3].
(b) Both pixel dimensions are doubled, with unchanged depth. State the factor by which payload grows [1].
(c) Recommend a source representation for a geometric school crest and a different representation for a photograph of the school, justifying each choice [2].
(d) Describe the role of a bitmap file header, naming one useful item it may store [2].

## 5 Sound [6]
(a) A mono recording lasts 8 seconds, with 22050 samples per second and 16 bits per sample. Ignore headers. Calculate uncompressed bytes, showing working [3].
(b) Distinguish the effect of increasing sampling rate from increasing sampling resolution on recorded information [2].
(c) At unchanged rate, depth and duration, stereo uses twice the mono payload. Give the new payload in bytes [1].

## 6 Compression [6]
Use (count,symbol) RLE. Each source symbol costs one byte; each encoded pair costs two bytes, no header.
(a) Encode CCCCCCDDDAA [2].
(b) Calculate the encoded size [1] and percentage saving relative to the original size; an exact fraction ×100 is acceptable [1].
(c) State why a lossless method is appropriate for storing program source [1].
(d) Give a four-character input for which this RLE format uses more bytes than the original [1].

**End: 40 marks.** Recheck signed/unsigned interpretation and bits/bytes before handing in.
