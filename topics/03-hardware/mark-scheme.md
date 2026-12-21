# Topic 3 — Teacher marking guidance

Original guidance for assessment.md, not an official Cambridge mark scheme. Total 40. Award each listed point once. Accept technically equivalent wording and correct equivalent circuits/expressions. Do not require these exact sentences. Do not double-penalise an early wiring error in a later consistent trace: award method points as specified, but the final-output accuracy point requires the required function. Keep question-level scores for reteaching; no official grade boundaries are claimed.

## Q1 [8]
(a) 1: volatile RAM for changing working readings, with the loss-on-power-off point. 1: non-volatile ROM-family memory for startup instructions retained without power; accept suitable flash/EEPROM with this explanation. A pair of unexplained names is insufficient for both marks.
(b) 1: SRAM maintains a stable circuit state while powered without periodic refresh. 1: DRAM stores charge that leaks and needs refreshing. 1: DRAM's greater density/lower cost per bit justifies large main memory, accepting the speed/refresh trade-off. Do not credit “SRAM is permanent”.
(c) 1 each: PROM programmed once; EPROM erased by UV then reprogrammed; EEPROM erased/reprogrammed electrically. Accept more detail, but the distinguishing mechanism is needed.

## Q2 [8]
(a) 1: controller rasterises digital page and a photosensitive drum is charged (both elements for the point). 1: laser selectively alters the drum charge pattern, attracting toner to form the image. 1: electrostatic transfer places toner on paper. 1: heated pressure rollers fuse toner permanently. Accept different legitimate charge polarities. Cleaning/reset is valid extra explanation but not a substitute for fusing.
(b) 1: digital model is sliced into layers/toolpaths. 1: a heated nozzle deposits softened filament along each path and successive bonded/cooled layers build the model with height changes. Do not require this mechanism for all other 3D-printer technologies; the question explicitly specifies fused filament.
(c) 1: microphone diaphragm responds to pressure variations and a transducer produces a varying electrical signal (accept a correct named mechanism). 1: electrical drive in speaker coil interacts with magnetic field, moving cone/diaphragm to create pressure waves. ADC/DAC details are valid additions but do not replace physical conversion.

## Q3 [6]
(a) 1: flash retains data electronically with no moving heads/platters, making it suitable for shocks compared with a magnetic disk. 1: finite write/erase endurance, cost per capacity, or another valid flash-specific limitation. “Cannot ever fail” contradicts the recommendation and is not credited.
(b) 1: laser illumination and detector identify reflected-light changes from the disc track for interpretation as data. 1: writer uses laser energy to change a suitable recording layer; accept dye changes or phase-change examples when correctly qualified. Do not credit rewriting an ordinary pressed disc by any reader.
(c) 1: named resistive screen uses pressure to contact conducting layers, or named capacitive screen detects capacitance/electric-field change from touch. A coordinate lookup alone describes software, not sensing.
(d) 1: tracking estimates changing head pose so rendered viewpoints/displayed stereo images can update consistently with movement. “It looks realistic” alone is insufficient.

## Q4 [6]
(a) 1: pressure sensor. 1: infrared/PIR sensor for the changing-IR movement case. Do not credit sound/temperature as substitutes for the stated measured quantities.
(b) 1: temperature sensing supplies measured values (ADC if sensor output is analogue) for processor comparison with target/threshold. 1: processor commands fan via appropriate interface/driver, affecting cabinet temperature. 1: new measured temperature feeds back into repeated decisions; the original display only reports conditions. Award feedback point only for the linked return path, not merely “it repeats”.
(c) 1: 3 units remain: accept 2 of the incoming 4 -> 6, then consume 3. Reject 2. No credit for 5, which reverses the stated within-tick order.

## Q5 [8]
(a) 1: H OR U is inclusive. 1: result AND NOT D, grouped to apply disable to both cases. Full expression X=(H OR U) AND NOT D; accept equivalent notation with clear scope.
(b) 1: correctly labelled H,U feed OR and D feeds NOT using recognisable standard symbols. 1: those outputs feed a two-input AND giving labelled X, with unambiguous connections. Accept a correct equivalent standard-gate circuit. Boxes bearing only operation names earn no symbol point.
(c) 1: all eight input rows systematically present. 1: P and Q intermediate columns correct throughout (allow one slip for this point only if the remaining seven pairs are correct). 1: consistent AND evaluation of the student's P/Q columns throughout. 1: final X column fully correct for the required function.

| H | U | D | P | Q | X |
|---|---|---|---|---|---|
|0|0|0|0|1|0|
|0|0|1|0|0|0|
|0|1|0|1|1|1|
|0|1|1|1|0|0|
|1|0|0|1|1|1|
|1|0|1|1|0|0|
|1|1|0|1|1|1|
|1|1|1|1|0|0|

## Q6 [4]
(a) 1 for term NOT A AND B representing 01; 1 for term A AND NOT B representing 10 and OR joining the two terms. Y=(NOT A AND B) OR (A AND NOT B). A lone XOR expression does not demonstrate the requested NOT/AND/OR derivation, though it identifies the function correctly.
(b) 1: two correctly connected inverters, two two-input AND gates and an OR, with labelled input/output, or a correct equivalent NOT/AND/OR standard-symbol construction. Accept fan-out of input wires; mark actual junctions clearly.
(c) 1: row 11; required Y=0 while A OR B=1. Both outputs and the distinguishing row are needed.

## Feedback codes
M: volatility/refresh; O: missing operation stage; S: physical storage mechanism; F: no feedback return path; B: buffer order; G: gate meaning/symbol; T: omitted truth rows; E: expression scope. Reattempt a parallel teacher-created example after feedback rather than memorising this answer. [Instructor guide](instructor.md).
