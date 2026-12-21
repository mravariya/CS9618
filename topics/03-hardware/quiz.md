# Topic 3 — Twenty formative checks

Original low-stakes questions. Use Q1–4 after L1; Q5–8 after L2; Q9–12 after L3; Q13–14 after L4; Q15–18 after L5; Q19–20 after L6. Add the post-class task for full sensor/touchscreen coverage. Record the reasoning behind corrections.

## Student questions

1. Name the separate roles of a temperature sensor and vent motor.

2. Why can a connected dishwasher still be embedded?

3. Why choose DRAM rather than SRAM for a large main memory?

4. Match PROM, EPROM and EEPROM to their update mechanisms.

5. What does the laser do in a laser printer?

6. What fixes toner to paper?

7. Describe one complete layer cycle for fused-filament printing.

8. A buffer of capacity 4 is empty, receives 5 and then consumes 1. Report accepted, rejected, remaining.

9. Why does an HDD have mechanical access delay that flash does not?

10. What does an optical reader detect?

11. Contrast a microphone with a speaker.

12. Identify input and output paths in VR.

13. Explain the difference between monitoring and temperature control.

14. What makes a loop feedback rather than just timed operation?

15. Give NOT, NAND and NOR outputs for A=0 (NOT), A=0,B=0 (others).

16. Which row distinguishes OR from XOR, and what are its outputs?

17. How many rows for three independent binary inputs and why?

18. For P=A OR B, Q=NOT C, X=P AND Q, trace ABC=101.

19. From a table where only AB=01 produces 1, derive an expression and circuit.

20. A lamp is on if either switch, but not both, is on. Give an expression, table and counterexample to inclusive OR.

## Teacher answers and diagnosis

1. Sensor provides temperature input; motor is an actuator/output that moves the vent.

2. Its controller serves a dedicated appliance function; network access does not make it general-purpose.

3. Greater density/lower cost per bit, accepting refresh and generally higher latency; both are volatile.

4. One-time programming; UV erasure/reprogramming; electrical erasure/reprogramming respectively.

5. Selectively changes charge on the photosensitive drum to define the toner image; does not burn the paper.

6. Heat and pressure at fusing rollers after transfer.

7. Move nozzle/bed along a sliced toolpath, deposit softened material, let it bond/cool, change layer height and repeat.

8. 4,1,3 under this receive-first model.

9. A head must seek and a sector must rotate into position; flash addresses cells electronically with no moving head/platter.

10. Reflected-light changes from a laser illuminating the track, interpreted electronically as data.

11. Microphone converts sound pressure to an electrical signal; speaker converts electrical drive to cone motion and sound pressure.

12. Tracking sensors/cameras provide pose input; updated stereo views (and audio) provide output.

13. Monitoring records/reports measured temperature; control uses it to command an actuator that changes temperature.

14. New measurements of the affected process inform subsequent control decisions.

15. NOT=1, NAND=1, NOR=1. NAND/NOR invert the respective complete gate result.

16. 11: OR=1, XOR=0.

17. 8, from 2×2×2 possible combinations.

18. P=1,Q=0,X=0.

19. X=NOT A AND B; inverter on A feeding one input of a two-input AND, B feeding the other.

20. X=A XOR B; 00,01,10,11 -> 0,1,1,0. At 11 inclusive OR wrongly gives 1.

Suggested response: an error on Q1–4 needs a role/memory comparison; Q5–12 needs an annotated operation chain; Q13–14 needs the full feedback loop; Q15–20 needs every row and named intermediate wires. Do not infer examination grades from this short quiz.
