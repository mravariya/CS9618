# Topic 4 — original marking guidance

Local teaching rubric for the original 40-mark assessment, not a Cambridge mark scheme. Award each independent point once. Accept equivalent accurate wording or explicit consistent register-transfer scheduling that preserves dependencies. The supplied machine conventions take precedence over a different architecture. Do not double-penalise a single transcription error where subsequent working demonstrates the correct mechanism; record any follow-through judgement. Totals: 10+8+8+6+8=40.

## 1 [10]
(a) Instructions are represented/stored in memory [1]; that addressable main store also holds data and instructions are fetched for execution rather than rewiring the task [1].
(b) CIR holds the currently decoded/executing instruction [1]; IX contributes an index to the effective address for indexed access [1]. Merely expanding the register names earns no point.
(c) MAR←PC (=60) [1]; READ with MDR←M[MAR], then CIR←MDR (LDD 110) [1]; PC←PC+1 (=61) before execute [1]; decode and MAR←110, READ with MDR←M[110] (=29) [1]; ACC←MDR (=29), with no claim that CIR becomes 29 [1]; address bus carries address and data bus carries instruction/data words [1]. CU coordinates read/control signals; do not require a single clock-level ordering for transfers that have no dependency conflict. Max six.

## 2 [8]
(a) Dependency chain means little work can run concurrently [1]; additional cores therefore may be unused/do not remove that serial bottleneck [1].
(b) Cache hits serve needed data/instructions closer/faster than main-memory accesses, reducing stalls [1]; architecture/work per cycle, memory bottlenecks or instruction counts can differ, so cycles per second alone do not settle total time [1]. 'Cache is faster' without a role earns no point.
(c) HDMI because it carries digital video plus audio, unlike VGA's analogue video-only path [1].
(d) Request checked at the instruction boundary after current execute, if enabled [1]; save return PC/required state and transfer to appropriate ISR to service/acknowledge [1]; restore state and resume at saved return location [1]. Interrupt arrival may occur earlier than checking. Do not accept restarting the whole programme as normal handling.

## 3 [8]
(a) Mnemonics are human-readable representations of processor instructions translated/encoded into machine code by an assembler [1]. Do not accept that CPU normally executes the English mnemonic directly.
(b) n is address 4 [1]; pass 1 associates n with its counted address and pass 2 resolves/encodes the earlier symbolic operands [1]; final M[4]=13 [1]. Accept a labelled table showing this reasoning.
(c) Immediate 30 [1]; direct 80 [1]; indirect 6 [1]; indexed 21 [1]. The corresponding effective indexed address is 33, not the loaded value.

## 4 [6]
(a) After CMP: ACC=65 and equality=true [1]; JPN does not branch [1]; output B [1].
(b) JPN branches to other and outputs B for input B [1]; JMP bypasses other: OUT so the A route does not output a second character [1]. Note both inputs produce B here but follow different paths.
(c) Displacement +1, because 6+1=7 [1]. Current-PC alternatives do not satisfy the stated incremented-PC convention.

## 5 [8]
(a) Logical-right 01001011 [1]; arithmetic-right 11001011 [1]; cyclic-left 00101111 [1]. Require eight-bit results; allow grouped binary digits.
(b) 10010111=-105 [1]; doubling gives -210, outside -128..127, so the bit result 00101110 is overflow rather than the intended signed product [1].
(c) AND 00000100 gives 00000100 (test nonzero) [1]; OR 00000010 gives 10010110 and preserves unrelated bits [1]; XOR toggles, so another request can turn an already-on bit off rather than force it on [1]. This imaginary byte is not a real safety interface.

## Diagnostic actions after marking
Wrong address/content: re-run envelope memory trace, then a new LDI example. Wrong branch: add flag and next-PC columns. Wrong signed shift: write signed range and discarded/sign bits. Wrong mask: label positions 7..0 and test a set-bit value greater than one. Good code with weak explanation: require a paper trace without running it. No official questions, solutions or marking prose were used.
