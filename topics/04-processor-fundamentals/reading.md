# Topic 4 — Processor fundamentals

Original independent reading for 9618 (2027–2029, version 3), sections 4.1–4.3; Paper 1 theory. Paper 3 is Advanced Theory and Paper 4 is Practical. Read in this order: architecture, assembly, bit manipulation. Worked examples here are invented, not examination extracts.

## 4.1 — A stored programme and its processor
In the von Neumann model, instructions and data share addressable main memory (the Immediate Access Store, IAS). A stored programme is represented in memory so that the processor can fetch its instructions, not physically rewired for every task. Identical bit patterns can be interpreted as an instruction or a data value according to context. The shared memory path can become a bottleneck. Secondary storage is not the IAS.

The ALU performs arithmetic, comparisons and bitwise operations. The CU decodes the instruction and coordinates transfers/control signals. The system clock supplies timing pulses; one pulse is not necessarily one instruction. General-purpose registers hold working values; special-purpose registers have assigned roles. In this course's accumulator instruction model, ACC is the one general-purpose working register, while PC, MAR, MDR, CIR, IX and status have dedicated roles. Architecture terminology can vary; explain the role rather than assuming every chip has the same registers.

| Register | What is held | A useful distinction |
|---|---|---|
| PC | Address of the next instruction to fetch | An address, not the instruction itself |
| MAR | Address of the memory location currently selected | Can select instruction or data |
| MDR | A word read from or about to be written to memory | Holds contents, not necessarily an address |
| CIR | Instruction currently being decoded/executed | Stable while later data is fetched through MDR |
| ACC | ALU working operand/result | Not a whole memory bank |
| IX | Index added to a base address for indexed access | Changes the effective address, not the stored base |
| Status | Flags about an operation/condition, such as equality, carry or overflow | A flag is not a programme counter |

Data path (read arrows as transfers, not literal wiring): PC → MAR → address bus → IAS; IAS ↔ data bus ↔ MDR; MDR → CIR on fetch, or MDR ↔ ACC for data; CU → control signals; ACC ↔ ALU. IX contributes to address calculation. The address bus carries a selected address outward from the CPU in this simple model; the data bus transfers words both ways; the control bus carries signals such as read/write and interrupt requests, with signal-dependent directions. A bus is a set of signal pathways, not a memory location.

### Fetch then execute: explicit register-transfer notation
Let PC=40, memory[40] be LDD 90 and memory[90]=23. In this word-addressed teaching model each instruction occupies one address. Use M[x] to mean contents of location x; an arrow means copy, not equality.

1. MAR ← PC (MAR becomes 40).
2. CU issues READ; MDR ← M[MAR] (instruction word LDD 90 crosses data bus).
3. CIR ← MDR; PC ← PC + 1 (PC becomes 41).
4. CU decodes CIR: direct load from address 90.
5. MAR ← address field of CIR (90); CU issues READ; MDR ← M[90] (23).
6. ACC ← MDR (23). CIR still contains LDD 90 and PC still contains 41.

Implementations can overlap/reorder some micro-operations; preserve dependencies and state any model convention. For STO 91 the execute phase is MAR ← 91; MDR ← ACC; CU issues WRITE; M[MAR] ← MDR. For JMP 18 the decoded execute phase is PC ← 18, overriding the incremented sequential address.

### Interrupts: respond without continuous busy waiting
A timer tick, a ready input device, an I/O completion or an exceptional condition can request attention. At an instruction boundary in the simple F-E model, the CPU checks pending enabled requests. It saves the return PC and required processor state, selects the appropriate interrupt service routine (ISR), branches to it, services/acknowledges the cause, restores state and resumes the interrupted programme. A request can arrive during execution even though this model checks it after that instruction. Masking and priorities prevent inappropriate interruption/nesting; details are machine-dependent. An interrupt is not necessarily a fault and the ISR is not the requesting peripheral. A branch is a programme instruction; an interrupt is an asynchronous service request. Do not put a full general-purpose OS scheduling lesson into this trace.

### Performance: explain a mechanism, not a slogan
Higher clock frequency offers more cycles per second, but work per instruction, heat limits and other bottlenecks prevent simple comparisons across processor types. More cores can help independent parallel tasks; a strictly sequential dependency chain cannot use them all. A wider data bus can transfer more bits per transfer; a wider address bus permits more distinct addresses (n bits → 2^n addresses), not automatically faster execution. Cache holds recently/frequently used blocks close to the CPU: hits avoid slower main-memory access, but more cache does not guarantee a faster workload. Processor design/instruction implementation changes the work completed per cycle. State what is held constant and use workload evidence.

### Ports and peripherals
USB is a digital general-purpose connection for peripherals such as keyboards or external storage and can also supply power; actual capability depends on version/device. HDMI carries digital video and typically audio to a display. VGA is an analogue video connection and does not carry an audio channel. A shape/adaptor alone does not guarantee a desired signal or conversion. A passive plug adaptor cannot perform every analogue/digital conversion. Choose a port from the required signal/device, not a memorised ranking of 'speed'.

## 4.2 — From mnemonics to executable instructions
Machine code uses the processor's binary instruction encoding; assembly represents operations with mnemonics and symbolic addresses. An assembler translates one processor's assembly to its machine code. It is not a high-level compiler, and assembly is not normally portable unchanged between instruction sets. Opcode specifies an action; operand supplies a value, address, displacement or register as the instruction requires. Labels name addresses; they do not execute as separate instructions.

### Two passes and a forward reference
Use address zero, one word per instruction or data item:

    LDD total
    ADD #3
    STO total
    END
    total: 11

Pass 1 counts locations and builds total→4, even though the first line refers forward. Pass 2 resolves total and encodes each opcode/operand; the first instruction addresses location 4, not the literal 4 as a value. Execution changes total from 11 to 14. In a real assembler, pass sizes follow its instruction format and directives; this model has no variable-size instructions. Report duplicate labels, undefined symbols, wrong operand kind and invalid instructions instead of guessing an address.

### Addressing modes: separate address calculation from data access
Let operand=20, M[20]=90, M[90]=7, IX=3 and M[23]=44. Immediate loads the literal 20; direct uses address 20 and loads 90; indirect reads a pointer at 20 then loads M[90]=7; indexed uses address 20+3 and loads 44. Relative addressing adds a signed displacement to a defined PC base: if next_PC=10 and displacement=-3, the target is 7. Always state whether the base is the current or already incremented PC. Do not confuse indirect (contents as another address) with indexed (base plus IX). Relative addressing is taught conceptually; the sample mnemonic table does not supply a relative-branch mnemonic, so no new 'Cambridge opcode' is invented here.

### Instruction vocabulary (paraphrased behaviour, not an official table)
Our reference interpreter uses familiar syllabus example mnemonics, with its own explicitly limited machine model. A supplied examination instruction table always takes precedence. # introduces decimal immediate data, B binary data and & hexadecimal data. Bare numeric/symbolic operands identify addresses unless the opcode expects a register.

- Movement: LDM #n puts a literal in ACC; LDD a reads M[a]; LDI a reads M[M[a]]; LDX a reads M[a+IX]; LDR #n sets IX; MOV IX copies ACC to IX; STO a writes ACC to M[a].
- Arithmetic: ADD/SUB with an address use its contents; immediate operands use their value. INC/DEC ACC or IX alter that register by one. The model wraps arithmetic to eight bits; flag behaviour must not be inferred for a real machine.
- Comparison: CMP compares ACC with a literal or directly addressed data. CMI compares with indirectly addressed data. Neither replaces ACC with a subtraction result; our only comparison flag is equal/not-equal.
- Control: JMP always changes PC; JPE branches after a true equality comparison; JPN after a false one; otherwise control falls through. JPN here means not equal, NOT negative. END returns control to the OS in the instruction description; our interpreter simply stops.
- Character I/O: IN reads one ASCII character code into ACC; OUT displays the character represented by ACC. Input '7' gives code 55, not numeric seven. ADD #1 then OUT displays '8'.
- Bitwise: AND, OR, XOR combine corresponding bits with an immediate or addressed word; LSL #n and LSR #n are logical shifts. Other shift kinds below are conceptual/Python operations, not newly invented official mnemonics.

### A complete loop trace
For the loop in practicals.md: after LDM, ACC=3 and PC=1. Each SUB reduces ACC; CMP #0 sets equality false for 2 and 1, true for 0. JPE falls through twice to JMP 1; on the third comparison it jumps to address 6. STO writes zero at address 8 and END stops. The OUT at 5 is never reached. Include the PC and flag in a trace: listing ACC alone hides the reason for the branch. Compare instructions must precede the branches that rely on them.

## 4.3 — Fixed-width words, shifts and device registers
For all examples use eight bits and number bit positions 7..0 from left to right. Leading zeroes matter. Begin with 10010110 (150 unsigned, -106 in two's complement).

| One-place operation | Result | Reason |
|---|---|---|
| Logical left | 00101100 | Lose leftmost bit, introduce zero at right |
| Logical right | 01001011 | Lose rightmost bit, introduce zero at left |
| Arithmetic left | 00101100 | Same bit movement here; signed result overflows |
| Arithmetic right | 11001011 | Replicate sign bit; signed result -53 |
| Cyclic left | 00101101 | Lost high bit returns at low end |
| Cyclic right | 01001011 | Lost low bit (zero here) returns at high end |

Use 10010111 as a contrast: cyclic-right gives 11001011, logical-right gives 01001011. Repeating a rotation eight places restores any byte. Logical shifts destroy shifted-out information. Arithmetic-right of negative odd values need not behave like rounding division toward zero; state the convention. Arithmetic-left represents multiplication by two only if no signed overflow occurs. Python integers have arbitrary precision: mask with &255 after left shifts and convert to signed deliberately for arithmetic-right. A logical right shift of an unsigned byte and Python right shift of a negative integer are not interchangeable.

### Masks preserve unrelated bits
With status=10010100 and mask=00000100, AND gives 00000100: bit 2 is set. To test, compare the masked result with zero, not with 1. OR with 00000010 sets bit 1; AND with 11111011 clears bit 2; XOR with 10000000 toggles bit 7. OR is idempotent for setting; XOR is not. To preserve other bits, do not overwrite the entire word with the mask.

A fictional status/control byte has door-sensor bit 2 and lamp-command bit 1. Read the status; isolate sensor bit 2 with AND; if nonzero, OR in bit 1, otherwise AND with 11111101. Write the updated byte while preserving the other positions. Real interfaces may have separate input/output registers and read-modify-write hazards; this is a paper model, not safe device-control code. Monitoring can poll a register; interrupts instead notify a CPU of an event. Distinguish testing a bit from setting a bit.

## Review evidence
Explain one full fetch and one execute phase, manually resolve a forward label, trace both branch outcomes, calculate all five address modes, compare all six shift directions/kinds and design a mask that changes only one intended bit. Then use quiz.md and the original assessment. See resources.md for official scope and free supplementary materials; no official questions, mark schemes or syllabus prose are copied here.
