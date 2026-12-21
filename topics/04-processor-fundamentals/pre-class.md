# Topic 4 — pre-class preparation

Original diagnostic, 15–20 minutes. Read the matching section of reading.md before each lesson. No video required.

## Before 4.1 (lessons 1–2)
1. Convert 10010110 to unsigned decimal and signed eight-bit two's complement.
2. A memory card says address 20 contains 90. Name which number is the address and which is the contents.
3. Sketch a CPU connected to memory; use three differently labelled arrows for address, data and control. Do not label every arrow 'data'.
4. Suggest one reason a CPU should respond to a ready input device without repeatedly asking it whether it is ready.

## Before 4.2 (lessons 3–4)
5. Read the five-line total example. Number its locations from zero; predict where total is stored.
6. Distinguish the characters '7' and the integer 7; find their ASCII/value meanings from reading.md.
7. With next_PC=10 and displacement=-3, predict a relative target. Record the PC convention.

## Before 4.3 (lessons 5–6)
8. Write the eight-bit mask that selects only bit 2, numbering rightmost as zero.
9. Predict one-place logical-left and logical-right of 10010110, showing the lost bit.
10. Explain why setting a single bit should preserve unrelated bits in a device-control byte.

## Teacher key — remove from a student-only handout
1: 150 unsigned; -106 signed. 2: address 20, contents 90. 3: address outward CPU→memory, data bidirectional, named read/write requests and responses/interrupt direction as appropriate; not all control lines point the same way. 4: interrupt notification avoids a busy-wait polling loop and permits other work between events. 5: total at address 4. 6: character '7' is ASCII 55, integer seven is a quantity encoded as 00000111 here. 7: target 7 using incremented PC. 8: 00000100. 9: 00101100 (high 1 lost), 01001011 (low 0 lost). 10: other bits may control other functions; overwriting the byte could change them unintentionally.

Use wrong answers to plan support: address/contents → memory cards; signed/unsigned → Topic 1 retrieval; bit indexing → label positions 7..0 before shifting. These are diagnostic prompts, not official questions.
