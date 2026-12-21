# Topic 15 — Hardware and Virtual Machines

Original independent reading for Cambridge 9618, 2027–2029 version 3, sections 15.1 then 15.2. Paper 3 is Advanced Theory; Paper 4 is the programming Practical. Read alongside [slides](slides.html), then attempt [post-class](post-class.md) before checking answers. Symbols: + is OR; adjacency or · is AND; ¬ is NOT; XOR differs from OR when both inputs are 1. Arithmetic additions are explicitly labelled.

## 15.1 — Instruction sets and processor organisation

### 1. RISC and CISC: distinguish an interface from an implementation
An instruction set is the set of operations and encodings visible to machine-code programs. RISC designs emphasise relatively simple instructions, regular instruction formats, a relatively small range of addressing modes, and extensive use of registers. A typical load/store arrangement moves operands from memory to registers, computes with registers, and writes results back. CISC designs offer a richer collection of instructions and addressing modes. A single instruction may combine work that would require several simpler instructions; decoding variable or complex formats can require more work internally.

These are useful tendencies, not definitions of every modern product. A CISC implementation can translate instructions into simpler internal operations and pipeline them. A RISC implementation need not complete every instruction in one clock cycle. Never infer that one style is automatically faster, cooler, cheaper or smaller without a specified design and workload.

Consider updating a memory total. In a simplified load/store machine, load the old total into a register, add a register operand, and store the result. A different instruction set might express a memory update more compactly. The short encoding does not show how many internal steps occur. Execution time depends jointly on how many instructions execute, the average cycles needed per instruction, and the clock period, as well as memory effects. Do not compare only source-code line count or instruction count.

### 2. Why registers and regularity help pipelining
Registers give fast local storage for operands and intermediate results. Keeping an accumulator in a register across a loop can avoid repeated transfers of intermediate values to RAM. General-purpose registers hold program data; pipeline registers instead separate stages and hold stage results/control information. They solve different problems even though both store bits.

A pipeline overlaps stages of different instructions. Our ideal three-stage model is fetch (F), decode (D), execute (E), each taking one equal-duration cycle. It assumes independent instructions, adequate resources, no branch changes and no stalls:

| Instruction | Cycle 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| I1 | F | D | E | – | – | – |
| I2 | – | F | D | E | – | – |
| I3 | – | – | F | D | E | – |
| I4 | – | – | – | F | D | E |

Four instructions take six cycles rather than twelve serial stage-cycles. Speed-up is 12/6 = 2. Each instruction still traverses three stages: its latency has not become one stage. Steady-state throughput can reach one completion per cycle. For n positive instructions and k equal-duration stages, ideal cycles = n + k − 1; our empty-work contract returns zero. The fill/drain cost matters especially for short sequences.

Regular instruction boundaries and simpler decoding make stage organisation easier. They do not eliminate hazards. A data hazard arises when an instruction needs a result that is not yet ready; forwarding or a stall may be needed. A structural hazard occurs when stages compete for a resource. A control hazard arises when a branch changes which instruction should be processed next. Discarding an incorrect path must prevent its effects from becoming part of the program's architectural state. Real memory delays and unequal stages mean the simple formula is not a performance prediction.

### 3. Interrupt handling and architectural state
An interrupt request is not the same event as interrupt acceptance. When accepted, control transfers to a handler, with enough state preserved to resume correctly. The return location and relevant status information must be saved; registers that the handler might overwrite must also be preserved under the architecture and software conventions. The handler identifies and services the event, restores context and performs the appropriate return. Saving only the program counter is not generally enough.

A traditional teaching comparison is that a CISC processor may have to wait for a long complex instruction to reach a safe boundary, whereas short simple RISC operations may offer more frequent boundaries. However, exact interrupt latency depends on masking, instruction implementation, outstanding memory work and the processor's pipeline. Both RISC and CISC designs can provide precise interrupts. Unfinished and younger pipeline work must be accounted for consistently: completing some work and discarding other work must leave a valid restart state, not a half-updated program.

Context-save mechanisms also differ by implementation. Some RISC processors use banked registers to reduce entry/exit saving; software may save other registers. Some CISC designs provide substantial hardware/microcoded entry work. A larger register set helps computation but can increase saving if many registers are live. Therefore “RISC always handles interrupts faster” and “CISC cannot pipeline” are invalid absolute conclusions. In an answer, state a typical design difference, explain its mechanism, then qualify an architecture-dependent claim.

### 4. Flynn's four classes
Count instruction streams and data streams at the specified level, not processors, program files or brands.

| Class | Instruction streams | Data streams | Useful model/example |
|---|---|---|---|
| SISD | Single | Single | One sequential worker processes one data stream |
| SIMD | Single | Multiple | One control operation adjusts many independent pixel values in lanes |
| MISD | Multiple | Single | Conceptual diverse algorithms applied to one sensor stream; uncommon in practice |
| MIMD | Multiple | Multiple | Independently controlled workers update separate regions of a model |

Running the same program text on independently controlled workers is not automatically SIMD. Conversely, a processor with one main instruction stream can contain vector/SIMD instructions. Mixed systems are possible; classify the arrangement described, and explain assumptions where the boundary is ambiguous. SIMD is effective for uniform operations across many elements; divergence or insufficient independent data can leave capacity unused. MIMD permits independent task progress but needs coordination where tasks communicate.

Massively parallel systems contain very large numbers of processing elements cooperating on partitioned work. They need communication/interconnection and coordination as well as computation. Distributed local memory is common, but no single memory arrangement defines all massively parallel machines. A grid simulation can allocate regions to workers: each updates local cells, exchanges boundary values and waits where the next step depends on neighbours. Scaling is limited by serial portions, communication, synchronisation, unequal work and contention. Adding workers cannot eliminate a sequential dependency.

The lab partitions numbers round-robin: [3,7,2,8] with two workers gives [3,2] and [7,8], partial sums 5 and 15, total 20. A contiguous partition [3,7] and [2,8] gives 10 and 10: also total 20. Correctness requires coverage without duplication and a valid combining operation. The reference runs these sums serially; it does not measure parallel execution or prove a speed-up.

### 5. Virtual machines: interface, roles and limits
A system VM supplies a virtual hardware interface to a guest operating system. The hypervisor, also called a virtual machine monitor, manages access to the host's physical CPU, RAM, devices and storage. Several guests can share a host and can run different operating systems where the platform supports them. Virtual CPU allocations do not manufacture new physical cores.

~~~text
Guest OS A and apps        Guest OS B and apps
virtual CPU/RAM/devices    virtual CPU/RAM/devices
              hypervisor
          physical host resources
~~~

VMs are useful for trying an OS change without replacing the main installation, preserving an environment for legacy software, making reproducible test systems, and consolidating lightly used servers. Isolation reduces accidental interference, and snapshots can help revert an experiment. Isolation is not an absolute security boundary; a snapshot on a failed host is not an independent backup. Consolidation also concentrates the consequences of a host failure.

Costs include management effort, storage use, scheduling overhead and competition for memory, processing time and device access. A guest may not reproduce exact hardware timing or support a special peripheral. A real-time or device-compatibility experiment may need physical equipment. A recommendation should connect the use case to these mechanisms rather than merely listing “cheap, safe, fast”.

A process/language VM is a different usage: it presents an execution environment for a program, for example intermediate instructions, rather than necessarily booting a guest OS. Virtual memory is another distinct concept and is not a synonym for a virtual machine.

Our capacity lab reserves host RAM first, admits guests sequentially if each positive request fits, and continues after rejection. With host 16384 MiB and reserve 4096 MiB, three requests of 4096 MiB fit exactly; a fourth does not. This strict no-overcommit model omits CPU, storage, devices, actual hypervisor overhead variation and memory overcommit. It is reasoning practice, not deployment advice; do not install VMs on school computers for this task.

## 15.2 — Logic, state and equivalent designs

### 6. Combinational circuits and adders
For n binary inputs enumerate 2^n input combinations. Intermediate columns help locate mistakes: for Y=A(B+C), calculate B+C before AND with A. Multi-input AND outputs 1 only if every input is 1; multi-input OR outputs 1 if at least one is 1.

A half adder has two inputs A and B, sum A XOR B, and carry AB. Draw two input wires branching to an XOR gate for sum and an AND gate for carry. Its four rows are:

| A | B | Sum | Carry |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

A full adder also has carry-in C. First compute P=A XOR B and carry1=AB with one half adder. Feed P and C to a second half adder, giving sum=P XOR C and carry2=PC. OR the carries: carry-out=AB+PC. Do not directly join output wires. Carry-out is also AB+AC+BC, the majority function. The arithmetic check is 2×carry-out+sum=A+B+C, where this final addition is ordinary arithmetic.

| A | B | C | P | Sum | Carry-out |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 0 | 1 | 1 | 0 |
| 0 | 1 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 | 1 | 1 |

### 7. SR storage: a circuit with feedback
An adder is combinational. A storage element is sequential: current state matters. For an active-high NOR SR latch, draw two NOR gates and cross-couple their outputs. The upper gate has inputs R and Qbar, output Q; the lower has inputs S and Q, output Qbar. These equations fix the wiring unambiguously:

~~~text
Q    = NOT (R OR Qbar)
Qbar = NOT (S OR Q)
~~~

A pulse on S sets Q=1, a pulse on R resets Q=0, and S=R=0 holds the previous valid state. When S=R=1 both NOR outputs become 0. The complementary-output assumption fails; releasing both together has an indeterminate final result. Do not call this a safe toggle command. The lab rejects active 11 rather than pretending to predict analogue behaviour.

| S | R | Q now | Q next (valid settled model) |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 0 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 or 1 | Forbidden normal input pair |

A gated SR element holds while disabled and responds while enabled. An edge-triggered flip-flop instead samples at a clock transition. Textbooks sometimes use “flip-flop” for several storage arrangements: always state polarity, gating and clock assumptions. Active-low NAND SR controls have different input meanings; do not reuse the active-high table unchanged.

### 8. JK state and a clocked circuit model
For an ideal edge-triggered JK flip-flop, 00 holds, 01 resets, 10 sets and 11 toggles at the sampling edge. Between edges it holds. Its next-state expression at the edge is J¬Q+¬KQ. Derive rather than memorise: if Q=0, only J determines the next state; if Q=1, only ¬K does.

| J | K | Q now | Q next |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 0 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 0 |

One block-level implementation is a two-phase master–slave organisation. Use active-high gated SR latches; slave outputs are Q and Qbar. Form master set J·Qbar and master reset K·Q; enable the master while CLK=1. Feed the master Qm and Qmbar into slave S and R; enable the slave while CLK=0. Draw a NOT gate on the slave clock path. During the high phase the slave holds, keeping feedback stable; after the falling transition the slave takes the master state. This is a falling-edge model. The Python model abstracts an active edge and does not simulate either phase or delay; its event can represent a chosen positive edge.

~~~text
J AND Qbar ──► S [master SR, enable CLK] Qm ──► S [slave SR, enable NOT CLK] ──► Q
K AND Q    ──► R                       Qmbar ► R                         ──► Qbar
  ▲   ▲                                                                       │
  └───┴────────────── feedback from slave Qbar and Q, respectively ──────────────┘
~~~

A simple transparent feedback arrangement can repeatedly change when 11 is held and the clock remains active (race-around). Clock/edge organisation is essential; do not label a bare feedback sketch an edge-triggered implementation. Real circuits need timing constraints not covered by these ideal state tables. Each flip-flop stores one bit; a group can store a word, and configured transitions can form counters. Starting Q=0 with JK=11 on three active edges gives 1,0,1, not continuous switching between the edges.

### 9. Boolean algebra as a chain of equal functions
Useful identities include X+0=X, X·1=X, X+1=1, X·0=0, X+X=X, XX=X, X+¬X=1, X¬X=0 and ¬¬X=X. Use commutativity, associativity and distributivity where appropriate. Absorption gives X+XY=X. Every equality must hold for every input row.

Worked example: AB+A¬B+BC = A(B+¬B)+BC [factor A] = A·1+BC [complement] = A+BC [identity]. To draw the simplified circuit, AND B and C and feed the result and A into an OR. The original form contains more product terms, but fewer written terms alone is not a universal physical timing proof: gate fan-in, fan-out and wiring matter.

De Morgan's laws complement a whole operation: ¬(AB)=¬A+¬B and ¬(A+B)=¬A¬B. To transform ¬(A(B+C)), first obtain ¬A+¬(B+C), then ¬A+¬B¬C. The operation changes as well as each literal. A counterexample quickly rejects a wrong rule: for A=0,B=1, ¬(A+B)=0 but ¬A+¬B=1. Finite truth-table enumeration can establish equivalence for the listed Boolean inputs; it does not establish freedom from physical timing hazards.

### 10. Karnaugh maps: make adjacency visible
K-maps rearrange truth-table values so neighbouring cells differ in one variable. This exposes groups whose changing literals can be eliminated, reducing algebraic trial and making simplification easier to check. For a three-variable map, rows are A=0,1 and columns BC=00,01,11,10. Minterm labels still use ABC in binary order:

| A / BC | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 | m0 | m1 | m3 | m2 |
| 1 | m4 | m5 | m7 | m6 |

For sum-of-products, group all 1s into rectangular blocks of size 1,2,4,8 or another power of two. A group cannot include a 0. Edges wrap left/right and top/bottom; diagonals are not neighbours. Overlap is allowed. Use large useful groups, cover every 1 and remove redundant groups. Each term retains only variables that stay constant within its group. It is not enough to take the largest group and forget isolated 1s. Unless a task explicitly supplies don't-care values, do not invent them.

Example Y=1 at minterms 1,3,4,5,6,7:

| A / BC | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 | 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 | 1 |

Group m1,m3,m5,m7 to obtain C; group m4,m5,m7,m6 to obtain A. Their overlap is legitimate: Y=A+C. B varies inside both groups and disappears. A single OR gate implements the result. Verify against all eight original rows, including zeros m0 and m2.

A four-variable map uses Gray order on both row AB and column CD axes: 00,01,11,10. If only m0,m2,m8,m10 are 1, they occupy the four corners and make one wrapping four-cell group. A and C vary, B and D are always zero: result ¬B¬D. Draw NOT B and NOT D feeding an AND. Show the grouping explicitly, not just the simplified answer.

## Practice and evidence
Attempt the five [labs](practicals.md), [20 formative checks](quiz.md) and [original 40-mark assessment](assessment.md). Draw gates, label polarity, show working and explain limitations. Tests check selected program contracts and finite Boolean/state cases, not all written reasoning or physical behaviour. [Resources](resources.md) link primary readings/videos and official Cambridge material; no official questions or syllabus prose are reproduced.
