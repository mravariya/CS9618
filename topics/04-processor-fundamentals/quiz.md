# Topic 4 — twenty formative checks

Original retrieval/application prompts, not Cambridge items. Use after the matching lesson; ask for a reason as well as a short answer. Hide the key when distributing a student-only copy.

## Questions
1. Why can one memory location in a von Neumann model hold an instruction at one time and data at another?
2. Distinguish PC and CIR using the phrase 'address' correctly.
3. During an LDD execute phase, why does fetching data through MDR not destroy the instruction still needed by the CU?
4. Name the roles of ALU, CU, clock, ACC, IX and status register in one sentence each.
5. A timer request arrives during instruction execution. Describe the next boundary check and the ISR return sequence.
6. Explain why adding cores may not speed up a single dependency-bound calculation.
7. Distinguish the effects of a wider address bus, a wider data bus, greater clock frequency and more cache. Give one caveat for performance claims.
8. Choose a connection for a USB keyboard, digital display with sound and analogue monitor without sound. Explain the signal distinction.
9. In LDD total, distinguish opcode, symbolic operand and the value eventually loaded.
10. A forward label is not defined until the fifth word. How do two assembler passes make the first instruction resolvable?
11. M[25]=70, M[70]=8, IX=2 and M[27]=19. Give the ACC result for immediate 25, direct 25, indirect 25 and indexed 25.
12. A relative branch uses incremented PC=18 and displacement=-6. What is its target? Why must the PC convention be stated?
13. Starting ACC=4: ADD #3; STO result; CMP #7. State ACC, result and equality, then describe JPE target and JPN target.
14. What does MOV IX do? How is LDR #5 different from LDM #5?
15. IN reads character '7'. After ADD #1 and OUT, what appears? Why is the input value not seven?
16. Show one-place logical-left, logical-right, arithmetic-left and arithmetic-right for 10010110 in eight bits. Which signed multiplication claim fails?
17. Show one-place cyclic-left and cyclic-right for 10010111. Explain one difference from logical shifting.
18. Starting byte 10100000, show the AND mask and result that test bit 5. Why compare with zero, not one?
19. From 10100000 independently, set bit 2, clear bit 5 and toggle bit 7. Give operations and results.
20. A fictional byte uses bit 2 as a sensor and bit 1 as a lamp command. Explain a read/test/update process that changes no other bits, and distinguish it from an interrupt.

## Teacher key and feedback
1. Instructions/data use the same addressable store; interpretation follows context/processor action, not a physical 'instruction-only' envelope. Retrieve stored-programme concept if confused.
2. PC contains the next fetch address; CIR holds current instruction. Do not accept 'PC stores the programme'.
3. CIR retains the decoded instruction while MDR receives a subsequent data word. Ask the student to trace the two reads separately.
4. ALU computes; CU decodes/coordinates; clock times activity; ACC holds a working operand/result; IX contributes an index to effective address calculation; status holds condition flags. Clock pulses need not equal instructions.
5. Finish current instruction in this model; check pending enabled requests, save return PC/needed state, transfer to ISR, service/acknowledge, restore, resume. Arrival and detection are distinct.
6. Sequential dependencies limit exploitable parallel work; core count alone does not remove that chain.
7. More address bits allow more distinct addresses; data width allows more bits per transfer; clock frequency supplies more cycles per second; cache hits reduce slow-memory accesses. Architecture/workload/stalls/thermal limits prevent a universal ranking.
8. USB, HDMI, VGA respectively. HDMI is digital audio/video; VGA analogue video; plug shape alone is not conversion.
9. LDD is operation; total names an address resolved by assembler; ACC receives that location's contents, not the spelling of the label.
10. Pass 1 records locations/symbol addresses; pass 2 substitutes resolved symbols and encodes/checks instructions. In a zero-based one-word model the fifth word is at address 4.
11. 25, 70, 8, 19. Diagnose each incorrect value as missing dereference or missing addition.
12. 12; using a different PC base can change the target by an instruction length.
13. ACC=7; result=7; equality true. JPE takes branch; JPN falls through under the documented equal/not-equal convention. CMP leaves ACC unchanged.
14. MOV IX copies ACC into IX. LDR sets IX; LDM sets ACC. No reverse-copy inference.
15. '8'; ASCII '7' is 55, then becomes 56. This model uses character I/O, not integer parsing.
16. 00101100; 01001011; 00101100; 11001011. Arithmetic-left cannot represent -212 in signed eight bits. The arithmetic-right result represents -53.
17. 00101111 and 11001011. Rotated-out bit reappears at the other end, unlike a discarded logical-shift bit.
18. AND 00100000 gives 00100000, decimal 32. Testing nonzero detects the selected set bit.
19. OR 00000100 → 10100100; AND 11011111 → 10000000; XOR 10000000 → 00100000. Each starts from the original byte.
20. Read status, AND with 00000100 and compare with zero; OR 00000010 to set lamp if needed, otherwise AND 11111101 to clear; preserve other positions on write. An interrupt requests processor attention; masking selects bits inside a value. This is not a physical safety controller.

Follow-up: require a repaired trace or a fresh number example for every misconception. Passing Python tests does not assess these verbal explanations. See assessment.md for a separate original summative task.
