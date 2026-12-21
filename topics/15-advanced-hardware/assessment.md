# Topic 15 — Original 40-mark assessment

Independent Cambridge-style practice, not an official Cambridge paper or copied past question. Section15.1 then15.2; Paper3 Advanced Theory. Suggested35–45 minutes; teacher sets access arrangements. Show working and draw labelled circuits. No internet, code or public answers during a closed attempt. Marks total40. All bits are0/1; Boolean + means OR, adjacency means AND, ¬ means NOT. Arithmetic is identified explicitly.

## Q1 — A sensor processor [9]
a. A processor repeatedly updates values in memory. Explain two typical differences between a RISC load/store design and a CISC design, linking each to instruction organisation or execution rather than claiming one is always faster. [4]
b. A simplified three-stage pipeline processes six independent instructions. Every stage takes one cycle, with no stalls or resource conflicts. State the number of cycles, show the reasoning, and distinguish completion throughput from the latency of one instruction. [3]
c. An interrupt handler changes the accumulator while the main program is part-way through a calculation. Explain why a return location alone is not enough for correct resumption. [2]

## Q2 — A school simulation service [9]
a. Classify each organisation and justify by the relevant streams: (i) one control instruction updates many pixel values; (ii) independent workers execute their own instruction sequences on separate regions of a model; (iii) several different instruction sequences examine one shared sensor stream in a conceptual organisation. [3]
b. The simulation is moved to thousands of processing elements. Explain two reasons why doubling their number may not halve the completion time. [2]
c. A school proposes a guest OS for reversible compatibility tests on a shared host. Explain the hypervisor's role, one scenario-linked benefit and one limitation. The strict RAM model has host12000 MiB, reserve3000 MiB, and ordered guest requests6000,4000,2500 MiB. State the admission decisions and final free memory. [4]

## Q3 — A one-bit arithmetic stage [6]
a. Give the sum and carry expressions for a half adder. [2]
b. Draw a full adder using two half-adder blocks and an OR gate, labelling inputs, intermediate outputs, sum and carry-out. [2]
c. For inputs A,B,Cin=1,0,1, give sum and carry-out and show an ordinary arithmetic check. [2]

## Q4 — Retaining a control bit [8]
a. Draw an active-high NOR SR latch with labelled S,R,Q,Qbar and correct cross-coupled feedback. [2]
b. Starting Q=0, apply active control pairs (S,R)=10,00,01. Give the state after each and explain why11 is not a normal safe command. [2]
c. Complete the JK next-state rule for all four JK combinations, expressed in terms of current Q. [2]
d. Starting Q=0, hold JK=11 through three active clock edges. Give the three successive states and explain what happens between edges in the ideal edge-triggered model. [2]

## Q5 — Equivalent logic [8]
a. Apply De Morgan's laws to rewrite ¬(A(B+C)) with complements on individual variables only. Show a transformation step. [2]
b. Simplify AB+A¬B+BC using named Boolean laws. [2]
c. A three-input function is1 at minterms1,3,4,5,6,7 and0 elsewhere, where minterm numbers are ABC in binary order. Draw a K-map with A rows and Gray-ordered BC columns, show valid groups covering all ones, derive the simplest expression and state one benefit of the map method. [4]

End. Teacher guidance is in a separate file; no official questions or mark schemes are reproduced. Link to [official Cambridge past-paper listings](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/) for legitimate additional practice.
