# Topic 4 — original summative assessment

**40 marks; suggested 50 minutes.** Independent exam-style material for 9618 (2027–2029 version 3), sections 4.1–4.3, Paper 1. Not a Cambridge paper or reproduced past-paper question. Write explanations and traces; no Python execution required. Use eight-bit unsigned words unless a signed interpretation is explicitly requested. Memory is word-addressed, instructions occupy one word, and the PC increments before execute. All numerical contexts below are invented.

## 1 — processor and fetch/execute [10]
(a) Explain the stored-programme idea in a von Neumann system. [2]
(b) Give distinct roles for CIR and IX. [2]
(c) PC initially contains 60. M[60] contains LDD 110 and M[110] contains 29. Write an ordered fetch-and-execute trace in register-transfer notation, naming MAR, MDR, CIR, PC and ACC and including the read signals. Identify which bus carries the selected address and which carries the instruction/data word. [6]

## 2 — system behaviour [8]
(a) Explain why changing a four-core processor to eight cores may give little benefit for a programme whose next operation always needs the previous result. [2]
(b) Explain one way cache can improve performance, and one reason a faster clock alone does not prove that a different processor completes the same task sooner. [2]
(c) A display needs digital video and sound through one connection. Choose HDMI or VGA and justify the choice. [1]
(d) An I/O completion request arrives during execute. Describe its handling and return to the main programme in this topic's simple interrupt model. [3]

## 3 — assembly and addressing [8]
(a) Explain the relationship between an assembly mnemonic and machine code. [1]
(b) Manually apply two assembler passes to this programme. State n's address, explain how the first operand can be resolved, and give n's final value. [3]

    LDD n
    ADD #4
    STO n
    END
    n: 9

(c) For operand 30, M[30]=80, M[80]=6, IX=3 and M[33]=21, give the ACC result for immediate, direct, indirect and indexed loads. [4]

## 4 — tracing and control [6]
A comparison sets only equality and does not alter ACC. JPE branches when equal; JPN branches when not equal. IN reads one ASCII character and OUT displays the ASCII character whose code is in ACC. Character A has code 65; B has code 66.

    0 IN
    1 CMP #65
    2 JPN other
    3 ADD #1
    4 OUT
    5 JMP done
    6 other: OUT
    7 done: END

(a) For input A, state ACC and equality immediately after CMP, whether JPN branches, and the output character. [3]
(b) For input B, state whether JPN branches and the output character; explain why JMP done exists on the A route. [2]
(c) Give a relative displacement from incremented PC=6 to target address 7. [1]

## 5 — shifts and device-byte masks [8]
(a) For byte 10010111 give one-place logical-right, arithmetic-right and cyclic-left results. [3]
(b) Interpret 10010111 as signed two's complement and explain why its arithmetic-left result does not represent twice that signed value in eight bits. [2]
(c) A fictional device byte begins 10010100. Bit 2 is a sensor; bit 1 is a lamp command. Give an AND test for bit 2 and its result, then an operation and resulting byte that sets bit 1 while preserving the other bits. Explain why XOR with the same setting mask is not a reliable 'force on' operation. [3]

End of assessment. Teacher guidance is in a separate mark-scheme.md; do not distribute it with a supervised student copy. Answers are publicly available in this repository, so use supervision/fresh equivalent values when gathering independent evidence.
