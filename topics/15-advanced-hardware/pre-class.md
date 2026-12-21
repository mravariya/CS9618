# Topic 15 — Pre-class preparation

Allow 25–35 minutes. Original tasks; no installation, VM changes or electrical work. Use [reading](reading.md) sections 1–5 before lesson 1, sections 6–10 before lesson 4. Optional free videos are in [resources](resources.md). Write predictions before opening the feedback below.

1. Recall two roles of CPU registers and distinguish a register from RAM.
2. An operation needs load, add and store in one design. Why cannot its three instructions alone prove it is slower than another design's single instruction?
3. Draw a three-stage F/D/E timeline for two independent instructions; count cycles and state the assumptions.
4. A handler changes a program's accumulator. What must be preserved for correct return, besides the return location?
5. Describe a workload where the same operation applies independently to many pixels. Count instruction/data streams.
6. Sketch two guest operating systems sharing one host. Label the hypervisor and list one constraint on sharing.
7. Compute binary 1+1 and 1+1+1, showing low bit and carry separately.
8. Complete the four rows of AND, OR and XOR; identify a row distinguishing OR from XOR.
9. If an SR element is told to hold, why is its next output not determined by the control inputs alone?
10. Explain why Gray order 00,01,11,10 is more useful than binary order for a K-map.

## Feedback — use after committing to answers
1. Registers hold operands/intermediate values or execution/control information; they are fast, limited CPU storage, not the whole main memory. General registers differ from pipeline stage registers.
2. Instruction duration, internal steps, clock and memory behaviour also matter. Neither source lines nor instruction count alone gives time.
3. I1 F,D,E; I2 starts one cycle later: total four equal cycles. Independent instructions, no stalls/resource conflicts/control changes.
4. Relevant flags/status and registers that may be changed, under the machine's conventions. Saving only PC is generally inadequate.
5. A SIMD-style arrangement: one shared operation stream and multiple pixel data elements. Independent control would change the classification.
6. Guest interfaces → hypervisor → physical CPU/RAM/devices. Shared resources can contend; virtual allocations are not new physical resources.
7. 1+1 gives carry1/sum0; 1+1+1 gives carry1/sum1.
8. AND 0,0,0,1; OR 0,1,1,1; XOR 0,1,1,0 in input order 00,01,10,11. Row11 distinguishes the latter two.
9. Hold retains current state; include Q now and Q next. State/polarity/clock assumptions must be explicit.
10. Adjacent coordinates differ in one bit, enabling elimination of changing literals in a group; both edges wrap.

Bring one uncertainty to the instructor. These answers are public, not secure assessment content.
