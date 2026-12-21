# Topic 3 — Original summative assessment

**40 marks · suggested 60 minutes · no calculator**
Cambridge 9618 sections 3.1–3.2, Paper 1-style classroom practice. This is original independent material, not a Cambridge paper or a grade prediction. Write answers on separate paper. Draw standard logic symbols, label signals and show every requested table row. No Internet, code execution or teacher answer files during the assessment.

## 1. Memory for a seed-bank controller [8]
(a) The controller needs working measurements during operation and startup instructions after loss of power. Name a suitable memory category for each, explaining the persistence distinction. [2]
(b) Compare SRAM with DRAM and justify using DRAM for a large main-memory allocation rather than SRAM. Include how bits are maintained while powered. [3]
(c) A designer considers PROM, EPROM and EEPROM. State the programming/erasure distinction for each. [3]

## 2. Producing physical output [8]
(a) Explain how a laser printer converts a digital page into a permanent toner image on paper. Include the drum, laser, toner transfer and fusing. [4]
(b) Explain how a fused-filament 3D printer produces a solid model from a digital design. [2]
(c) Contrast the physical conversions performed by a microphone and a speaker. [2]

## 3. A field-work equipment case [6]
(a) A recorder may suffer knocks while collecting data. Recommend flash rather than a magnetic hard disk using a physical mechanism, and state a genuine limitation of flash. [2]
(b) Explain how an optical drive reads stored information and how a compatible writable medium can be changed by a writer. [2]
(c) Explain how either a resistive or capacitive touchscreen detects a touch. Name which design is described. [1]
(d) Explain why a VR headset needs head-tracking input as well as display output. [1]

## 4. Cabinet supervision [6]
(a) Select a sensor for detecting pressure loss in an air pipe and a sensor for detecting changing infrared radiation caused by movement nearby. [2]
(b) A display shows cabinet temperature. Explain how adding a processor-controlled fan and feedback changes this from monitoring alone to temperature control. [3]
(c) A printer buffer has capacity 6 units and currently contains 4 units. In one tick it receives 4 units, rejecting any excess, and then consumes 3 units. State its final occupancy. [1]

## 5. Ventilation logic [8]
A vent opens if the cabinet is hot or humid (including both), but must stay closed when the disable switch is active. H=hot, U=humid, D=disabled; X=vent-open command. Each signal is 1 exactly when its named condition is true.
(a) Write a logic expression for X. [2]
(b) Draw its logic circuit using only the standard one-input NOT and two-input gate symbols. Label all inputs and the output. [2]
(c) Construct the complete truth table in binary H,U,D order from 000 to 111. Include a column P=H OR U, a column Q=NOT D and final X. [4]

## 6. An indicator from a truth table [4]
Two inputs A,B describe two switches. For AB=00,01,10,11 respectively, output Y is 0,1,1,0.
(a) Derive an expression using only NOT, AND and OR by considering the rows with output 1. [2]
(b) Draw a standard-symbol circuit for that expression. [1]
(c) State the row that disproves Y=A OR B and give both outputs for that row. [1]

Check: 8+8+6+6+8+4=40. Teacher guidance is held separately in mark-scheme.md; do not distribute it with the student paper.
