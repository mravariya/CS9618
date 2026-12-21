# Topic 3 — Instructor manual

**Six 60-minute lessons · 36 offline slides · Cambridge 9618, 2027–2029 v3, sections 3.1–3.2 · Paper 1**

Independent original teaching material. Do not treat classroom questions as official Cambridge items or copy official past-paper wording into this pack. Keep assessment answers and reference Python solutions separate from student handouts. Paper 3 is Advanced Theory; Paper 4 is Practical. Python here models theory, not the format of a Paper 1 answer.

## Before teaching
Download the repository ZIP through GitHub Code -> Download ZIP, extract the entire folder, then open index.html locally and choose Topic 3. Opening GitHub's HTML preview shows source, not a running slideshow. Keep the folder structure for the Launcher link. All slide assets are inline; no CDN, fonts, video or Internet needed. Previous/Next and arrow keys navigate; answer summaries open individually; Teacher notes toggles pedagogy notes. Print view is available from the browser; handwritten diagrams can replace screen-based work. All slides remain readable if JavaScript is unavailable.

Materials: paper gate cards, labelled device-process cards, optional Python 3.10+, an offline copy of the pack. No printer disassembly, heated nozzle, mains switching, laser exposure or real heating control is required. Examples are descriptive models, not operating/safety instructions. Students may use paper traces instead of running code when access is limited. Explain every model assumption before debugging code.

## Lesson sequence and timings
| Lesson / slides | 60-minute plan | Teaching decisions and evidence |
|---|---|---|
| L1 / 1–6 | 0–5 diagnose pre-class diagram; 5–15 annotate greenhouse roles; 15–25 embedded benefits/drawbacks; 25–35 RAM/ROM persistence scenarios; 35–45 SRAM/DRAM mechanism and trade-off; 45–55 PROM/EPROM/EEPROM choice; 55–60 quiz 1–4 and exit sentence. | Model one causal comparison aloud, then remove labels and ask every learner to explain. Exit: choose EEPROM for calibration and justify it. Revisit volatility before moving on if “static=permanent” persists. |
| L2 / 7–12 | 0–5 retrieve memory; 5–17 arrange/annotate laser-printer stages; 17–25 compare layer-based printing; 25–35 reverse audio-conversion chains; 35–55 Lab A buffer predictions then implementation; 55–60 quiz 5–8. | Use a projected process chain then hide it. Require each learner to explain transfer versus fusing. Lab A receives before consuming; compare a deliberately reversed trace. If coding takes longer, finish after class, but preserve the individual prediction now. |
| L3 / 13–18 | 0–5 retrieval; 5–18 physical storage mechanism comparison; 18–28 optical reader/writer; 28–40 resistive/capacitive touch and Lab B boundary cases; 40–50 VR input/render/output chain; 50–55 justify a field-storage choice; 55–60 quiz 9–12. | Lab B's coordinate hit-test is software, not capacitance simulation. Demand one mechanism and one drawback in the storage choice. Give a paper alternative with marked edges. |
| L4 / 19–24 | 0–5 contrast monitoring/control; 5–15 choose temperature/pressure/IR/sound sensors; 15–25 ADC, drivers and actuators; 25–35 trace feedback; 35–50 Lab C thermostat and thresholds; 50–55 fault/safe-response discussion; 55–60 quiz 13–14 plus sound-sensor exit case. | Name the controlled quantity before deciding whether a buzzer is control. Hysteresis is a teaching extension: retain state inside the band. Reject invalid readings rather than silently guessing. A feedback loop does not guarantee safety. |
| L5 / 25–30 | 0–5 binary-input retrieval; 5–15 draw six symbols; 15–25 predict complete gate tables; 25–35 contrast OR/XOR and output bubbles; 35–50 Lab D/circuit role-play with intermediate wires; 50–55 complete three-input table; 55–60 quiz 15–18. | Do not accept named rectangles as the only symbol practice. Ask for a counterexample to OR=XOR. Use 2^n row counting and binary row order; diagnose each wrong intermediate column before final output. |
| L6 / 31–36 | 0–5 retrieve symbols; 5–15 statement -> definitions/expression; 15–25 expression -> circuit -> table; 25–40 table -> expression -> circuit using Lab E; 40–50 compare all rows and critique models; 50–55 quiz 19–20; 55–60 assessment readiness and recap. | Cascade two-input gates for terms with three literals. Use a row with output 1 to form a conjunction, then OR terms. No need to introduce Topic 15 algebra minimisation. Give the separate 60-minute assessment in the following session, not inside these 60 minutes. |

Recommended additional assessment session: 0–3 instructions, 3–55 independent assessment, 55–60 checking/submission. Mark afterwards and use a subsequent feedback lesson for corrections. The summative duration is additional to the six instructional hours. Allocate 15–20 minutes post-class per lesson and extra coding time where needed.

## Component evidence map
Numbers refer to reading sections and identically numbered slides. This map describes this pack, not copied syllabus objectives.
| Section/component | Teaching and worked evidence | Independent evidence / feedback |
|---|---|---|
| 3.1 input/output, primary/secondary/removable storage | 1–2,18; greenhouse and startup journey | Pre 1; post 1/3; quiz 1; assessment 1a/3a |
| 3.1 embedded purpose, benefits and drawbacks | 3; connected appliance, battery/repair trade-offs | Pre 1; quiz 2; oral exit justification |
| 3.1 RAM/ROM use | 4; firmware, working readings and calibration | Post 1; assessment 1a |
| 3.1 SRAM/DRAM mechanisms and uses | 5; cache versus large main memory | Quiz 3; post 1; assessment 1b |
| 3.1 PROM/EPROM/EEPROM | 6; erase/update decision | Quiz 4; assessment 1c |
| 3.1 laser printer | 7–8; charged drum through fusing/reset | Pre 2; post 2; quiz 5–6; assessment 2a |
| 3.1 3D printer | 9; fused-filament layer cycle | Quiz 7; assessment 2b; qualify other technologies |
| 3.1 microphone and speakers | 10–11; physical and ADC/DAC chains | Pre 2; quiz 11; post 2; assessment 2c |
| 3.1 buffers | 12; receive-first finite buffer | Lab A + tests 1–5; quiz 8; assessment 4c |
| 3.1 magnetic disk and flash | 13–14,18; seek/rotation versus charge-cell addressing | Post 3; quiz 9; assessment 3a |
| 3.1 optical reader/writer | 15; reflected signal and recording-layer change | Post 3; quiz 10; assessment 3b |
| 3.1 touchscreen | 16; resistive/capacitive physical detection | Lab B + tests 6–10 (software boundary model only); post 3; assessment 3c |
| 3.1 VR headset | 17; motion-to-render-to-display chain | Quiz 12; post 3; assessment 3d |
| 3.1 monitoring/control distinction | 19; temperature display versus actuation | Pre 4; quiz 13; post 4; assessment 4b |
| 3.1 sensors: temperature, pressure, infrared, sound | 20–21; greenhouse, pipe, movement and noise | L4 selection task and sound exit; assessment 4a/b; explain microphone as sound sensor |
| 3.1 actuators and feedback | 21–24; driver, heater, repeated measurements, faults | Lab C + tests 11–15; quiz 14; post 4; assessment 4b |
| 3.2 standard symbols, functions, gate tables | 25–28; inline symbol diagram, complete two-input table; NOT two-row table | Lab D + tests 16–20; post 5; quiz 15–16 |
| 3.2 circuit -> table/expression | 29–30; P/Q intermediate netlist and full table | Post 5; Lab D; assessment 5c traces drawn circuit |
| 3.2 statement -> expression/circuit/table | 31–32; armed door with maintenance suppression | Pre 6; quiz 20; assessment 5a–c |
| 3.2 expression -> circuit/table | 29–32; bracketed OR plus inverted input | Lab D/E; assessment 5; tests 21–24 |
| 3.2 table -> expression/circuit | 33–34; row terms, XOR and single 101 row | Lab E + tests 25–27; quiz 19; post 6; assessment 6a/b |
| 3.2 equivalence and verification | 35–36; exhaustive rows and counterexample | Post 5/6; quiz 20; assessment 6c |

## Misconceptions: identify, probe, repair
- **“Embedded means offline/no operating system.”** Ask what the controller is for. Connectivity/software architecture does not remove its dedicated role.
- **“Static RAM keeps data without electricity.”** Contrast refresh with volatility; both SRAM/DRAM need power.
- **“ROM is every permanent file.”** Separate firmware storage from user secondary storage and distinguish electrically rewritable ROM-family memory.
- **“A printer laser burns the paper.”** Point to drum charge, toner transfer and fusing as different stages.
- **“All 3D printers melt filament.”** The pack's worked device is fused filament; do not generalise its mechanism to resin/powder designs.
- **“A microphone stores sound; a speaker samples it.”** Reverse the pressure/electrical chains and place ADC/DAC on the correct path.
- **“Flash is DRAM without refresh.”** Explain persistence and erase/write behaviour rather than collapsing distinct cell technologies.
- **“A bigger buffer makes the device faster.”** Trace sustained overload and finite capacity. State within-tick order.
- **“Touch hit-testing explains the sensor.”** Separate physical detection, coordinate conversion and application button selection.
- **“VR is only two screens.”** Require the tracking-to-render update loop and low-latency reason.
- **“Any output makes temperature control.”** A warning reports; a temperature-changing actuator plus measured feedback regulates.
- **“OR means exactly one.”** Use row 11 to distinguish OR/XOR.
- **“NAND inverts an input.”** Trace the AND output before the output bubble; choose a counterexample.
- **“One matching truth row proves equivalence.”** Require all combinations; a single differing row disproves it.
- **“Three literals require a three-input gate.”** Cascade two two-input gates and label the intermediate signal.

## Differentiation and assessment
Support: supply a partially labelled physical chain, preprinted binary input rows, or a complete one-gate example. Remove scaffolds for the final independent attempt. Stretch: challenge the within-tick queue ordering, noisy thermostat readings, all-zero/all-one logic functions, and redundant minterms without requiring advanced algebra. Pair students as predictor/explainer, then switch roles; collect individual exit responses so a fluent programmer cannot hide a partner's misconception.

Formative checks: 20 quiz questions with answer key; lab evidence rubric (20 points) and 27 reference test methods; pre/post answers. Summative: 40 original marks in assessment.md and point-based mark-scheme.md. No official grade thresholds. Mark physical mechanisms, causal explanations, symbol accuracy and complete row tracing separately. Assign one targeted correction per error category and have students explain it in words.

## Verification and limitations
Run the repository's read-only Validate classroom resources workflow after changes. It compiles Python, checks artefact/local-link/offline-slide gates and runs topic tests in separate processes. Tests are model regression evidence, not hardware certification or complete curricular review. Test navigation, answer reveals, notes and responsive layout on the committed slide source as well as checking syntax. External-resource listing checks do not prove playback/captions/region availability. See resources.md for inspection date and offline alternatives.

[Reading](reading.md) · [Pre-class](pre-class.md) · [Post-class](post-class.md) · [Practicals](practicals.md) · [Quiz](quiz.md) · [Assessment](assessment.md) · [Marking](mark-scheme.md) · [Resources](resources.md).
