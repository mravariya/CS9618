# Topic 4 — five modelling laboratories

Python 3.10+; no packages, network, device or administrative privileges. These are transparent teaching abstractions, not a real processor, real assembler or safety controller. Use a copy of starter.py. Reference functions are in solutions.py; read them only after attempting a task. To test a student copy, copy it into a disposable directory as solutions.py alongside test_solutions.py. Do not overwrite the repository reference. Run python3 -m unittest discover -s . -v in that directory.

## Lab 1 (4.1): make fetch visible — 25 minutes
Implement fetch_trace(pc, memory). Return a list of named register/value pairs, in the order MAR, MDR, CIR, PC. Memory is a dictionary; missing locations read zero. Addresses are 0..255; this simplified PC wraps at 255. Start with PC=9 and memory[9]=77. Predict: MAR=9, MDR=77, CIR=77, PC=10. Explain which value crosses which bus, and why the PC is not an instruction. Test zero and 255 and reject -1. Challenge: add an execute trace for LDD 90 without confusing its second memory read with the instruction fetch. Write the READ signal explicitly on paper; the function does not simulate electrical timing.

## Lab 2 (4.2): one operand, different destinations — 25 minutes
Implement effective(mode, operand, memory, ix=0, next_pc=0). For immediate return a literal, for other modes return an address; the caller then reads memory. With operand=20, memory[20]=90, IX=3, next_PC=10 and relative displacement=-3, expected results are literal 20, direct address 20, indirect address 90, indexed address 23, relative address 7. Populate distinct data at those addresses and predict the different ACC values. Reject calculated addresses outside 0..255 rather than wrapping them silently. Challenge: explain why a relative offset must state whether its base is the current or next instruction.

## Lab 3 (4.2): assembler and trace interpreter — 60 minutes plus extension
First manually assemble the programme below. Pass 1 removes labels/comments and assigns sequential word addresses, including data; pass 2 resolves labels and forms instruction tuples. Expected symbols: loop=1, done=6, count=8. The model is word-addressed, starts at zero and has one-word instructions. It does not claim a real binary encoding.

    LDM #3
    loop: SUB #1
    CMP #0
    JPE done
    JMP loop
    OUT
    done: STO count
    END
    count: 0

The unreachable OUT is intentional. Predict final count=0, ACC=0 and no output. Trace old PC, opcode, ACC, IX, equality and next PC after each executed instruction. Implement LDM, SUB, CMP, JMP, JPE, STO, END first; then the remaining instructions documented in reading.md. Preserve equality except at comparisons. Add ASCII input/output; IN; ADD #1; OUT; END maps C to D. Use a step limit for a deliberate JMP 0 loop. Extensions: implement forward references, duplicate/undefined-label diagnostics, LDI/CMI, LDX and indirect-address range checks. Do not remove the step limit to make a failing programme terminate. END stops this educational interpreter; a real environment returns control to its OS.

## Lab 4 (4.3): fixed-width shift bench — 30 minutes
Implement shift(value,count,kind,direction) for logical, arithmetic and cyclic, left/right. Use unsigned bytes externally; use two's complement only to interpret arithmetic-right sign extension. Predict for 10010110 and one place: logical-left 00101100; logical-right 01001011; arithmetic-left 00101100 (overflow); arithmetic-right 11001011; cyclic-left 00101101; cyclic-right 01001011. Test count=0, 8 and 11, and both sign-bit values. Challenge: prove by exhaustive testing that rotate-left then rotate-right by the same count restores every byte; show why logical shifts cannot have that property. Left shifts multiply by two only when the interpretation/range makes the result representable.

## Lab 5 (4.3): model a status/control register — 30 minutes
Implement bit(value,position,action), numbering from rightmost bit zero. test returns a Boolean; set/clear/toggle return a byte. Begin status=10010100. Check bit 2, set bit 1, clear bit 2, toggle bit 7 independently from the original status: expected True, 10010110, 10010000, 00010100. Assign bit 2=door sensor and bit 1=lamp command in a fictional demonstration register. Write a polling loop in pseudocode that tests bit 2 and sets/clears only bit 1. Challenge: preserve all other bits for all 256 inputs and explain why XOR is unsuitable for forcing a lamp on (two requests would turn it off again). This model provides no physical safety assurance.

## Evidence and test scope
Submit predictions, code, a failing test you designed, corrected trace and a short explanation of each abstraction. The 27 reference methods include exhaustive rotate/mask properties and invalid-input checks. They are regression tests, not a proof of syllabus understanding or of emulator completeness. Test missing input, address overflow and undefined symbols deliberately. Compare written evidence against the instructor map; passing tests cannot assess ports, interrupt explanation or performance reasoning.
