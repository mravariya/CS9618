# Topic 4 — consolidate, transfer, reflect

Complete after each pair of lessons; 20–30 minutes per section. Original tasks. Reference responses below are teacher guidance, not Cambridge marking instructions.

## After 4.1
A. PC=52, M[52]=STO 96, ACC=14. Write fetch transfers then execute transfers. State final PC, CIR and M[96].
B. A single sequential task is slow. Compare replacing a two-core processor with an eight-core one against reducing memory stalls with cache. State one limitation of each prediction.
C. Draw an interrupt timeline where a device becomes ready during execute. Label request arrival, boundary check, state save, ISR, restore and resumed next instruction.
D. Choose ports for a keyboard, digital audio/video display and an older analogue monitor. Explain why changing plug shape may not convert a signal.

## After 4.2
E. For M[30]=60, M[60]=9, IX=2 and M[32]=17, find results for immediate 30, direct 30, indirect 30 and indexed 30. With next_PC=12 and displacement=-5, find the relative target.
F. Manually assemble: LDD n; ADD #2; STO n; END; n: 6 (one item per line). Give n's address and final value. Explain why pass 1 must precede resolution of the first operand.
G. Write a programme that reads an uppercase ASCII character, advances its code by one and outputs it. State what happens for Z; do not pretend this is a correct wraparound alphabet transformation.

## After 4.3
H. Apply all six one-place shifts to 10010111. Interpret the arithmetic-right answer as signed.
I. Design test/set/clear/toggle masks for bit 5. Show one example starting from 00101100. Explain why testing the AND result against 1 is wrong for this position.
J. Integrate: describe how an interrupt can signal a ready status byte and how masking then selects one sensor's state. Explain the different roles rather than saying 'an interrupt is an AND'.

## Reference responses
A: MAR←52; READ; MDR←M[52]; CIR←MDR; PC←53. Decode STO 96. MAR←96; MDR←ACC; WRITE; M[96]←MDR. PC=53; CIR=STO 96; M[96]=14. No ACC change.
B: cores help only exploitable parallelism; a sequential bottleneck may gain little. Cache hits reduce slow-memory transfers, but hit rate/workload matters and a larger cache is not guaranteed faster.
C: save return PC and required state at boundary, branch to ISR, service/acknowledge, restore and resume; the original instruction finishes in this simple model. Real priorities/masking vary.
D: USB; HDMI; VGA. Analogue/digital conversion needs suitable active hardware, not just changed geometry.
E: 30, 60, 9, 17; relative target 7 (incremented PC base).
F: n=address 4; value becomes 8. Pass 1 discovers a forward symbol before pass 2 resolves it.
G: IN; ADD #1; OUT; END. Z (90) becomes '[' (91); handle boundaries explicitly for alphabet wrap.
H: logical-left/arithmetic-left 00101110; logical-right 01001011; arithmetic-right 11001011 (-53); cyclic-left 00101111; cyclic-right 11001011. Signed left multiplication overflows. Arithmetic-right of -105 here rounds toward negative infinity.
I: mask 00100000. AND tests (nonzero); OR sets (00101100 unchanged); AND 11011111 clears (00001100); XOR toggles (00001100). A set bit yields 32, not 1.
J: interrupt schedules CPU attention/service, while AND selects bits within the status value. Neither alone interprets every device bit or guarantees physical safety.

Reflection: choose one wrong prediction, diagnose its cause, repair it and state a new test that would have caught it. Follow up with the formative quiz and the separate original assessment. Answers and model code are public; teachers should adapt numbers for supervised evidence.
