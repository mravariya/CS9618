# Topic 3 — After-class consolidation

Allow 15–20 minutes after each lesson. First attempt without notes, then correct in another colour. Each response must contain a cause, an example or a labelled trace rather than only a term. Teacher answers below.

## Tasks
1. A portable controller must boot after power loss, keep frequently changing readings while operating, and retain occasionally changed calibration. Choose memory for each. Compare SRAM and DRAM for a large main-memory requirement, including cost/density and refresh.
2. Write the complete laser-printing sequence from digital page to fixed toner. Explain the energy-conversion directions for a microphone and speaker. Trace arrivals [3,3,0] in a capacity-4, service-1 buffer (receive first).
3. Recommend storage for a dropped-in-the-field logger and a large low-cost local archive, explaining mechanisms and drawbacks. Distinguish resistive/capacitive detection. Trace VR head movement to updated image.
4. Design temperature control for a cabinet: name input, any required conversion, comparison, actuator and feedback path. For low=18, high=22, initially off, trace [20,18,21,22,20]. What would a monitoring-only version do differently?
5. Without copying, draw all six standard symbols and construct their complete tables. Construct an expression and truth table from this netlist: P=NAND(A,B); X=NOR(P,C). Show intermediate P. Explain a row that disproves X=(A OR B).
6. A two-switch fault indicator must light exactly when the switches disagree. Write its table, derive an expression using NOT/AND/OR from the 1-rows, draw a circuit, and verify all four rows. Now derive a circuit from a table with output 1 only at ABC=101.

## Answers and feedback
1. Startup firmware in suitable non-volatile ROM-family storage; volatile RAM for working readings; EEPROM for occasional in-circuit calibration changes. SRAM needs no refresh while powered and is generally faster but costlier and less dense per bit; DRAM charge leaks and needs refresh but suits large main memory economically. Both lose data without power. Do not award “ROM stores all permanent files” as a complete device-specific justification.
2. Rasterise -> charge photosensitive drum -> laser changes charge pattern -> toner attracted -> transfer to paper -> heat/pressure fuse -> clean/reset drum. Sound pressure becomes an electrical signal in a microphone; electrical drive moves a speaker cone to make pressure waves. Buffer: [(3,0,2),(2,1,3),(0,0,2)]. A buffer stores temporarily; it does not speed up the mechanical engine.
3. Flash has no moving heads/platters and retains data without power; write endurance and device loss/failure still matter. HDD provides economical bulk capacity but mechanical seek/rotation delay and shock risk. Resistive uses contacting layers under pressure; capacitive senses capacitance changes. VR: sensors/cameras -> head-pose estimate -> render stereo viewpoints -> displays, repeated at low latency. Neither storage choice replaces independent backups.
4. Temperature sensor -> ADC if analogue -> processor compares with target -> driver -> heater/fan -> cabinet temperature -> sensor. State sequence [0,1,1,0,0]. Inside the band, preserve history. Monitoring records/displays/alerts but does not automatically regulate cabinet temperature. A buzzer alone is not temperature control.
5. Gate tables and symbols are on slides 25–28. X=NOT((NOT(A AND B)) OR C). For ABC=000,001,010,011,100,101,110,111: P=1,1,1,1,1,1,0,0; X=0,0,0,0,0,0,1,0. At 010, X=0 but A OR B=1. Check scope of NOT and output bubbles. Accept any logically equivalent expression with the same table.
6. AB=00,01,10,11 -> X=0,1,1,0. X=(NOT A AND B) OR (A AND NOT B). Inverters feed two AND gates, then OR joins terms. XOR is an alternative single two-input gate; the expanded construction demonstrates table-to-expression synthesis. For 101 only: (A AND NOT B) AND C; cascade two two-input AND gates. Check all eight rows, not only the desired 1-row.

## Reteach decision
If any physical mechanism is replaced by “it processes data”, redraw its conversion chain. If the correct gate name has an incorrect table, complete every row with intermediate outputs. If a lab passes but a written answer is weak, require a paper explanation before the assessment. [Quiz](quiz.md) · [Original assessment](assessment.md).
