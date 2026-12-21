# Topic 4 — instructor manual

Independent 9618 teaching sequence, 2027–2029 version 3, sections 4.1–4.3. Six suggested 60-minute lessons; extend Lab 3 over homework rather than rushing. Paper 1 assesses this topic as theory; Paper 3 is Advanced Theory and Paper 4 Practical. All tasks and explanations are original, not Cambridge material. Read reading.md and the explicit interpreter limits before teaching. Students need binary/hexadecimal and two's-complement knowledge from Topic 1 and gates from Topic 3.

## Pedagogy and progression
Use predict → represent → trace → explain → test. Start with physical role cards for registers; a pupil carrying an address must not carry the data word too. Move to register-transfer notation, then symbolic programme traces, then fixed-width bit operations. Require written reasoning before Python: a correct model output can conceal a wrong mental model. Give a large-print register bank/tracing grid and text equivalents for the diagram; allow pairs to alternate controller/tracer roles. Keep number widths and address conventions visible. Do not require video access: reading and all core slides work offline. Give additional time for diagrams rather than reducing conceptual demand.

## Lesson 1 — 4.1 data paths and the F-E cycle
0–7: diagnostic from pre-class.md; distinguish address/value. 7–18: slides 1–6; model IAS and stored instructions with numbered envelopes. 18–32: slides 7–8; teach PC=40/LDD 90 trace and write signals. 32–45: paired fetch/STO role-play and Lab 1 initial code. 45–55: independent transfer sequence for STO 91, starting ACC=23. 55–60: exit ticket: why CIR and MDR must differ during the data read. Expected: CIR retains LDD 90 while MDR changes to 23. Misconception: PC is current instruction or MDR is always data; counter with a branch and an instruction fetch.

## Lesson 2 — 4.1 interruptions, performance and ports
0–6: retrieve four transfers without notes. 6–20: slides 9–10, timer/I/O interrupt role-play at instruction boundary; save/restore PC and state. 20–35: slides 11–12, compare a serial workload with many independent tasks; demand one mechanism and one limitation for cores/clock/cache/bus/type. 35–45: slides 13–14, choose USB/HDMI/VGA for stated signals and explain an unsuitable option. 45–55: Lab 1 extension plus written interrupt timeline. 55–60: exit: request arrives halfway through execute—when does the model check it? After completion at its instruction boundary, not 'half an instruction later by default'. Do not imply that every interrupt is an error or that clock speed alone ranks machines.

## Lesson 3 — 4.2 assembly and addressing
0–6: match instruction/address/value cards. 6–18: slides 15–17, annotate opcode, operand and labels; work two-pass forward-reference example. 18–35: slides 18–20; fill five-mode comparison from reading.md, then change IX to check transfer. 35–50: Lab 2 coding and invalid-address tests; support group uses a memory strip, extension group adds signed relative displacements. 50–57: distinguish an assembler from an interpreter and explain why undefined symbols fail. 57–60: exit: total is defined at address 4 containing 11—what does LDD total load? 11. Avoid calling a symbolic label an immediate constant.

## Lesson 4 — 4.2 trace programmes and instruction groups
0–7: retrieve pass 1 vs pass 2. 7–20: slides 21–24, data movement/arithmetic/compare/branch, with JPN explicitly not equal. 20–32: slides 25–26, ASCII I/O and loop trace; compare false/true branches. 32–52: Lab 3 staged implementation; begin with manually predicted trace. 52–57: peer-review undefined labels, input exhaustion and step limits. 57–60: exit: CMP changes what and preserves what? Equality changes; ACC is retained. Assign full assembler/interpreter extension as homework, not a prerequisite for explaining a programme. MOV IX copies ACC to IX, not vice versa. END's OS meaning differs from Python interpreter stop.

## Lesson 5 — 4.3 six kinds/directions of shift
0–7: byte/signed-range retrieval. 7–25: slides 27–31; use removable bit cards for logical, arithmetic and cyclic shifts in both directions; record discarded/introduced bits. 25–45: Lab 4 and exhaustive rotate reversal; calculate one negative arithmetic-right case on paper before coding. 45–55: diagnose Python arbitrary precision and signed vs unsigned right shift. 55–60: exit: why arithmetic-left 10010110 loses the intended signed product despite a syntactically valid byte? -212 is not in -128..127. Reject 'left shift always doubles correctly'. Cyclic shifts rotate, not sign-extend.

## Lesson 6 — 4.3 masks, integration and assessment
0–6: retrieval with alternate input 10010111. 6–18: slides 32–34, test/set/clear/toggle and fictional device byte. 18–33: Lab 5 with all-other-bits preservation challenge. 33–43: slides 35–36 and selected quiz items; explain why masked-test result need not equal 1. 43–55: short original assessment sample with peer marking, then post-class reflection. 55–60: plan independent full 50-minute summative under teacher conditions. Public solutions are visible; use fresh equivalent numbers or supervised oral follow-up rather than claiming hidden answers.

## Component evidence map (all components required, not just file existence)
| Section/component | Teaching evidence | Independent/check evidence |
|---|---|---|
| 4.1 von Neumann/stored programme/IAS | Reading architecture; slides 2–3 | Quiz 1; assessment 1a |
| ALU/CU/clock; general/special registers, PC/MDR/MAR/ACC/IX/CIR/status | Reading register table; slides 4–6 | Lab 1; quiz 2–4; assessment 1b |
| Address/data/control buses | Data-path diagram and slides 7–8 | Fetch/STO written trace; assessment 1c |
| F-E cycle and register-transfer notation | PC40/LDD90 worked trace | Lab 1 plus assessment 1c |
| Processor type, cores, widths, clock/cache | Reading comparisons; slides 11–12 | Quiz 6–7; assessment 2a–b |
| USB, HDMI, VGA | Reading ports; slides 13–14 | Quiz 8; assessment 2c |
| Interrupt causes/applications, detection, ISR/save/restore | Reading interrupt timeline; slides 9–10 | Quiz 5; assessment 2d |
| 4.2 machine code/assembly, opcode/operand | Reading introduction; slides 15–16 | Quiz 9; assessment 3a |
| Two-pass process/application, forward reference | Reading total→4; slide 17 | Lab 3 symbols; quiz 10; assessment 3b |
| Immediate/direct/indirect/indexed/relative | Reading numerical comparison; slides 18–20 | Lab 2; quiz 11–12; assessment 3c |
| Movement, I/O, arithmetic, unconditional/conditional/compare | Reading vocabulary; slides 21–26 | Lab 3; quiz 13–15; assessment 4 |
| 4.3 logical/arithmetic/cyclic, left and right | Reading six-row table; slides 27–31 | Lab 4; quiz 16–17; assessment 5a–b |
| Bitwise AND/OR/XOR, logical-shift instructions | Reading operations; slides 31–33 | Lab 3 extension/5; quiz 18–19; assessment 5c |
| Device monitoring/control; test/set masks, preserving bits | Reading fictional byte; slide 34 | Lab 5; quiz 20; assessment 5c |

## Feedback and marking
Use quiz answers for retrieval, not marks alone. Code feedback should identify the invariant broken: address vs contents, next PC vs current PC, fixed width, sign preservation, or preservation of other bits. Let students repair a trace and justify the new result. For assessment award independent marking points only; do not award the same claim twice. Follow the original mark-scheme.md, allowing logically equivalent notation with an explicit model. Timing and mark allocations are local suggestions, not official Cambridge guidance.

## Preparation and validation
Read the official syllabus sections 4.1–4.3 and current update via resources.md. Download repository ZIP, extract, open ../../index.html and launch Topic 4; GitHub preview shows source. Run python3 -m unittest discover -s topics/04-processor-fundamentals -p 'test_*.py' -v from repository root and the read-only Validate classroom resources workflow. Work on a copy of starter.py. No network or third-party Python package is required. Tests check model invariants, not every teaching objective; inspect written explanations as well. External videos are optional and their playback/captions may vary. Do not redistribute official papers/mark schemes. Keep answer files out of student handouts; a public repo cannot make them confidential.
