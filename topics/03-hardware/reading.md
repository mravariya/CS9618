# Topic 3 — Student reading

Original independent teaching text. Cambridge 9618 (2027–2029), sections 3.1–3.2; Paper 1. Read the matching lesson before class; attempt every Think question before opening teacher answers. Examples are models, not equipment operating instructions.

## 1. A weather-station design brief

A remote greenhouse records conditions and opens vents. Identify the input, processing, output and storage before choosing products. A device can perform more than one role: a touchscreen both accepts a touch and displays feedback.

**Worked example.** Temperature → sensor → processor → vent motor; readings → log file.

**Think:** Why is a log file not an actuator?

## 2. Primary memory and secondary storage

Primary memory holds instructions/data currently needed by the processor; secondary storage retains programs and records for later use. RAM is working memory, not a synonym for all storage. Removable flash is useful for transferring field logs but can be lost.

**Worked example.** On startup, a stored program is loaded from flash storage into RAM; working readings change in RAM.

**Think:** Why retain both RAM and secondary storage?

## 3. Embedded does not mean disconnected

An embedded system performs a dedicated function inside a larger product. A washing-machine controller responds to sensors and drives pumps; it may have network connectivity without becoming a general-purpose desktop. Specialised hardware can reduce size, energy use and unit cost.

**Worked example.** A failed door sensor can prevent a wash cycle. Firmware faults may require specialist repair; limited memory restricts new features.

**Think:** Give a benefit and drawback for a battery-powered controller.

## 4. RAM, ROM and firmware

RAM normally permits frequent reads and writes and is volatile. ROM-family non-volatile memory retains startup/firmware instructions without power. Modern firmware can use electrically rewritable ROM-family storage: read-only is not a claim that every ROM variant is permanently immutable.

**Worked example.** A controller loses its unsaved RAM readings when power fails but retains its startup firmware.

**Think:** Where should calibration settings survive a power loss?

## 5. SRAM and DRAM

SRAM holds each bit in a stable electronic circuit while powered; it does not need periodic refresh. DRAM represents a bit using stored charge that leaks and must be refreshed. SRAM is generally faster, less dense and more expensive per bit; DRAM is denser and cheaper per bit. Both are volatile.

**Worked example.** Choose SRAM for a small fast cache, DRAM for large main memory. This is a cost/capacity/latency trade-off, not a universal rule that SRAM is better.

**Think:** Does “static” mean non-volatile?

## 6. PROM, EPROM and EEPROM

PROM is programmed once after manufacture. EPROM can be erased using ultraviolet light, normally erasing the chip before reprogramming. EEPROM is erased and rewritten electrically; it supports in-system updates and smaller erase units than typical flash. Rewriting is not unlimited.

**Worked example.** A device needing occasional in-circuit calibration changes favours EEPROM over a one-time PROM. Flash is an electrically erasable non-volatile technology usually erased in blocks.

**Think:** Why is EPROM awkward for frequent field changes?

## 7. Laser printing: form an image

A controller rasterises the page into dots. A photosensitive drum receives a uniform electrical charge; a laser selectively changes the charge pattern. Toner is attracted to the appropriate charged regions to form the image. Charge polarity differs between designs, so explain attraction without memorising a universal sign.

**Worked example.** Digital page → raster dots → charged drum → laser-written pattern → toner image.

**Think:** Why does the laser not burn letters into the paper?

## 8. Laser printing: transfer and fix

The toner image transfers from the drum to paper using electrostatic attraction. Heated pressure rollers fuse toner to the paper. Remaining toner is cleaned away and the drum is reset for reuse. A paper jam before fusing can leave loose toner.

**Worked example.** Toner on drum → transfer to paper → heat and pressure fuse → drum cleaning/reset.

**Think:** Distinguish transfer from fusing.

## 9. 3D printing: from slices to layers

In a fused-filament example, software slices a digital model into layers and generates movement instructions. A heated nozzle deposits softened material along each layer path; the material cools and bonds. The head or bed changes height and repeats. Other 3D printing technologies need not melt filament.

**Worked example.** Model → slicing → toolpath → deposit layer → change height → repeat; supports may be removed afterwards.

**Think:** Why can layer height change print quality and time?

## 10. Microphone: sound into data

Sound-pressure variations move a diaphragm. In a dynamic microphone, relative motion between a coil and magnetic field induces a changing voltage. The analogue signal may be amplified, sampled and quantised by an ADC for digital processing. Different microphone designs use different transduction mechanisms.

**Worked example.** Air pressure → diaphragm/coil motion → varying voltage → ADC → numerical samples.

**Think:** Is a microphone itself necessarily a digital input?

## 11. Speaker: data into sound

Digital samples pass through a DAC when an analogue drive signal is needed, then an amplifier drives a coil. The coil magnetic field interacts with a permanent magnet, moving the attached cone. Cone motion creates pressure variations in air. Frequency affects pitch; amplitude affects loudness.

**Worked example.** Samples → DAC → amplifier → coil/cone motion → pressure waves.

**Think:** Why is a speaker an actuator as well as output?

## 12. Buffers absorb temporary mismatch

A buffer is temporary holding space between processes/devices with different rates or timing. In a printer, the computer can send a burst while the slower mechanism consumes data. A finite buffer eventually fills if input continuously exceeds output; buffering does not increase the printer engine speed.

**Worked example.** Capacity 6, occupancy 2; receive 5 then consume 3: accept 4, reject 1, finish at 3. Order matters: this model receives before consuming.

**Think:** Can a larger buffer fix a permanently overloaded device?

## 13. Magnetic hard disk

Platters rotate while an actuator positions read/write heads over tracks. A write head changes magnetic patterns; a read head detects changes representing stored data. Addressing selects the location; seek and rotational delay affect access time. Heads normally fly above the surface, not scratch it.

**Worked example.** Request → position head → wait for sector → read/write → transfer via controller.

**Think:** Why can scattered accesses cost more time than sequential ones?

## 14. Solid-state flash storage

Flash retains charge in cells without power. A controller addresses cells electrically, so there are no moving read heads or rotating platters. Writes and erases have finite endurance; erase blocks and wear levelling matter. This explains shock resistance and low mechanical latency, not indestructibility.

**Worked example.** A dropped field logger favours flash over a rotating disk, but backups still protect against loss or failure.

**Think:** Does flash keep data by refreshing DRAM capacitors?

## 15. Optical reading and writing

A laser illuminates a rotating disc and a detector senses reflected-light changes along its track. Electronics interpret the signal as data. Recordable media use laser-induced changes in a recording layer; rewritable media can reverse suitable material states. Do not claim all writable discs use exactly the same chemistry.

**Worked example.** Disc rotation + focused laser → reflectivity signal → decoded bits. Writing requires suitable writable media and drive.

**Think:** Why cannot any optical reader rewrite a pressed disc?

## 16. Touchscreen operation

A resistive screen detects contact when pressure brings conductive layers together; voltages locate the touch. A capacitive screen detects changes in an electric field/capacitance caused by a conductive finger. The controller reports coordinates, and software maps these to interface actions.

**Worked example.** Touch at (120,80) → controller coordinates → button hit-test → display update.

**Think:** Why might a capacitive screen ignore an ordinary insulating glove?

## 17. Virtual reality: two linked paths

A VR headset presents separate views to the eyes to support depth perception. Motion sensors such as accelerometers/gyroscopes, often combined with tracking cameras, estimate head pose. Software updates the rendered view in response. Audio and controllers can strengthen immersion; delay can break the experience.

**Worked example.** Head rotates → tracking data → pose estimate → new stereo images → displays; repeat with low latency.

**Think:** Why must tracking and display be explained together?

## 18. Choose storage from constraints

Choose by persistence, capacity, access time, durability, portability and cost. A choice earns credit when its mechanism explains suitability. Optical media may support distribution/archive uses; HDDs offer economical bulk storage; flash supports portable shock-resistant devices. None guarantees a backup strategy.

**Worked example.** A mobile logger: flash retains records without power and has no moving heads; note write endurance and loss risk.

**Think:** Would “SSD is better” be a sufficient comparison?

## 19. Monitoring versus control

Monitoring measures and reports conditions, perhaps raising an alert. Control uses measured conditions to choose actions that alter the process. An alert alone does not make a system automatically control the environment: identify what is actuated and what it changes.

**Worked example.** A temperature logger displays 32°C: monitoring. A controller switches on cooling at 32°C: control.

**Think:** Is a warning buzzer controlling the room temperature?

## 20. Sensors supply evidence

Temperature sensors respond to thermal conditions; pressure sensors respond to force per area; infrared sensors respond to infrared radiation; sound sensors respond to acoustic pressure. A PIR motion sensor detects changes in received infrared, not a photograph or the identity of a person.

**Worked example.** Greenhouse: temperature for overheating; irrigation pressure for pipe faults; PIR for movement; sound for unusual noise.

**Think:** Why is sensor selection part of problem analysis?

## 21. Analogue inputs and actuators

Many sensors produce analogue voltages; ADC conversion provides numbers for processing. Some sensors provide digital outputs directly. A processor output may drive a relay, motor, valve or heater through suitable interface electronics; it does not necessarily power a motor directly.

**Worked example.** Temperature voltage → ADC → compare with target → driver → fan motor.

**Think:** Why might both an ADC and a driver be needed?

## 22. Feedback closes the loop

In closed-loop control, a sensor measures the effect of the actuator on the controlled process. The controller compares new measurements with the target and adjusts again. An open-loop timer runs a heater for a preset period without checking the resulting temperature.

**Worked example.** Target → comparison → heater → room → sensor → comparison again. A failed sensor can cause an unsafe decision.

**Think:** Why is repeated measurement not enough without a link to action?

## 23. A thermostat with a dead band

Our model turns heating on at or below 18°C and off at or above 22°C. Between these thresholds it keeps the previous state. This hysteresis avoids rapid switching near one threshold; it is an extension that makes feedback behaviour visible, not a required universal thermostat design.

**Worked example.** Readings 17,20,23,20 → heater states 1,1,0,0, starting off.

**Think:** At 20°C, can the output be determined without history?

## 24. Control failure and safe reasoning

A sensor may be disconnected, stuck or miscalibrated; an actuator may jam. Feedback improves adjustment but cannot guarantee safety. Validate plausible ranges, detect missing readings and specify a safe response appropriate to the process. Our toy model rejects missing/invalid numbers rather than pretending to be safety-certified.

**Worked example.** A heater remaining on while readings never rise could indicate sensor or heater trouble; an independent cut-out is a separate safeguard.

**Think:** Why not replace missing data with a plausible temperature silently?

## 25. Logic conventions and NOT

A Boolean input takes 0 or 1. NOT reverses its single input: NOT 0 = 1 and NOT 1 = 0. A small circle on a gate output denotes inversion. Draw named inputs, gate bodies, connection wires and a named output, not unexplained intersecting lines.

**Worked example.** NOT A: A=0 → X=1; A=1 → X=0. See the symbol sheet below for the six standard shapes.

**Think:** Does a NOT gate need two inputs?

## 26. AND and OR

AND outputs 1 only when both inputs are 1. OR is inclusive: it outputs 1 when at least one input is 1, including both. For rows AB=00,01,10,11, AND gives 0,0,0,1 and OR gives 0,1,1,1.

**Worked example.** Vent = Hot AND Enabled; Indicator = Hot OR Humid.

**Think:** If both OR inputs are 1, is the output 0?

## 27. NAND and NOR

NAND is NOT applied to the AND result. NOR is NOT applied to the OR result. The output bubble changes every output bit, not each input independently. For AB=00,01,10,11, NAND gives 1,1,1,0 and NOR gives 1,0,0,0.

**Worked example.** NAND(1,1)=NOT(1)=0. NOR(0,1)=NOT(1)=0.

**Think:** Is NAND(A,B) the same as AND(NOT A,B)?

## 28. XOR: exactly one

For two inputs, XOR outputs 1 when the inputs differ. Its symbol resembles OR with an extra curved line at the input side. For AB=00,01,10,11 it gives 0,1,1,0. “Either” in everyday language is ambiguous, so check whether both should activate the output.

**Worked example.** A warning for mismatched switches uses A XOR B. Both equal → no mismatch.

**Think:** Which input row distinguishes OR from XOR?

## 29. Trace a circuit with intermediates

Name internal wires to avoid jumping directly to the final output. For X=(A OR B) AND NOT C, set P=A OR B and Q=NOT C, then X=P AND Q. Brackets specify grouping; a circuit is a dependency graph.

**Worked example.** A=0,B=1,C=1: P=1,Q=0,X=0. For C=0 with the same A,B, X=1.

**Think:** Why retain P and Q columns in the table?

## 30. A complete three-input truth table

Three binary inputs require 2³=8 rows. Enumerate systematically from 000 to 111 and compute intermediate columns. Do not omit combinations because a real-world case seems unlikely unless the specification explicitly excludes them.

**Worked example.** ABC: 000 001 010 011 100 101 110 111
X=(A OR B) AND NOT C: 0 0 1 0 1 0 1 0

**Think:** How many rows for four binary inputs?

## 31. From a problem to an expression

A store alarm sounds if the door is open and the system is armed, unless maintenance mode is enabled. Define D=open, A=armed, M=maintenance, X=sound. “Unless M” means require NOT M in this defined case.

**Worked example.** P=D AND A; Q=NOT M; X=P AND Q. This uses two two-input AND gates and one NOT.

**Think:** What should happen at D=1,A=1,M=1?

## 32. From expression to circuit

Construct first-stage gates for bracketed parts and then combine their outputs. For X=(A OR B) AND NOT C, wire A,B into OR giving P; wire C into NOT giving Q; wire P,Q into AND giving X. An explicit junction dot means connected wires.

**Worked example.** A ─┐
   OR ─P─┐
B ─┘     AND ─X
C ─ NOT─Q┘

**Think:** Why not connect C straight to AND?

## 33. From table to expression

Select each row whose output is 1. For each such row, AND the inputs, negating an input when its row value is 0. OR those row terms. For a table with output 1 only at AB=01 and 10, this gives (NOT A AND B) OR (A AND NOT B).

**Worked example.** At 01 the first term is 1; at 10 the second is 1; at 00 and 11 both terms are 0. This matches XOR.

**Think:** Why negate A in the term representing row 01?

## 34. From table to circuit, and back

Use NOT gates for required inverted inputs, AND gates to build each selected row term, and OR gates to join terms. Where a term has three literals, cascade two two-input AND gates. Then trace every input combination to verify the constructed circuit.

**Worked example.** Only 101 should output 1: P=A AND NOT B; X=P AND C. Its truth table has a single 1.

**Think:** Does a three-literal term require a three-input AND gate?

## 35. Equivalence needs every row

Two differently arranged circuits are equivalent only if they agree on all combinations of the defined inputs. A single mismatch disproves equivalence. Sampling one successful row is not proof. Exhaustive enumeration is practical for these small circuits.

**Worked example.** XOR versus OR agrees on 00,01,10 but fails at 11; this one row is a counterexample.

**Think:** Can identical output counts prove equivalence?

## 36. Explain, derive, test, evaluate

A strong theory answer links mechanism to consequence, names signals and units, and makes assumptions explicit. Python models support reasoning but do not replace standard gate drawings or written causal explanations. Topic 3 is Paper 1 theory; Paper 3 is Advanced Theory and Paper 4 is Practical.

**Worked example.** Hardware: labelled operation chain. Logic: input definitions → expression/netlist → full truth table → verification.

**Think:** What evidence would show readiness for assessment?

## Retrieval answers

1. It stores evidence; it does not produce a physical action.
2. Fast working access and persistent, usually larger-capacity storage serve different needs.
3. Low power extends battery life; restricted resources or difficult repair can limit the product.
4. Suitable non-volatile writable storage, such as EEPROM; not ordinary volatile RAM alone.
5. No. Static describes retention without refresh while powered, not survival without power.
6. It needs UV erasure and suitable equipment, commonly removal from the circuit; EEPROM can be updated electrically.
7. It changes the drum charge pattern; toner and fusing later produce the permanent marks.
8. Transfer moves toner to paper; fusing bonds it permanently using heat and pressure.
9. Smaller layers can improve vertical detail but require more layers and longer production.
10. No. The physical signal may be analogue; conversion produces samples for the computer.
11. It converts electrical drive into physical movement and sound.
12. No. It delays overflow; sustained average production above consumption still exhausts finite capacity.
13. They may require additional seeks and waits for sectors to rotate beneath the head.
14. No. Flash is non-volatile charge storage; DRAM needs power and refresh.
15. A reader lacks the required writing capability and a pressed disc is not a rewritable recording medium.
16. The glove may prevent the capacitance change expected by the controller; suitable conductive gloves can work.
17. Sensing movement is input; changing the view is output and makes the virtual scene respond consistently.
18. No. State the workload, a relevant property and why it meets a constraint; include a limitation.
19. No. It reports a condition; without temperature-changing action it does not regulate the room.
20. The measured physical quantity must relate to the condition being detected; otherwise decisions lack appropriate evidence.
21. The ADC converts a measured analogue signal; the driver supplies appropriate power/current for the actuator.
22. Feedback must inform the next control decision, not simply add records to a log.
23. Not in this model: 20°C lies inside the dead band, so previous state is retained.
24. That hides a fault and can cause an inappropriate action; explicit fault handling is needed.
25. No. In this topic it has one; the other five named gates use two.
26. No. Inclusive OR outputs 1; exactly-one behaviour belongs to XOR.
27. No. At A=0,B=0 NAND gives 1 while the second expression gives 0.
28. A=1,B=1: OR is 1 and XOR is 0.
29. They expose where an incorrect result originates and match the two first-stage gates.
30. 16. Every extra independent input doubles the combinations.
31. X=0, because maintenance suppresses the alarm in this specification.
32. The required input is NOT C; bypassing the inverter changes the function.
33. A=0 must make that literal true for the row; NOT A is 1 when A is 0.
34. No. Two two-input AND gates implement it here.
35. No. The 1s may occur on different rows; compare outputs for each same input tuple.
36. Independent operation explanations, justified memory choices, a feedback trace and correct conversions among all four logic representations.

## Representation conventions

Use the standard symbols on slide 25 (not just named rectangles in final drawings). AND may be written with a dot, OR with a plus, and NOT with a bar over the affected expression. In these notes words and brackets make the scope explicit. XOR is not ordinary inclusive OR. Label all circuit inputs and output and mark wire junctions clearly. All multi-input operations here are built from two-input gates.

[Official syllabus, sections 3.1–3.2](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) · [Optional resources](resources.md). No official questions are reproduced.
