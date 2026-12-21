# Topic 3 — Before each lesson

Six independent 10–15 minute preparation tasks. Use reading.md sections below; Internet/video is optional, not required. Record an answer and confidence (low/medium/high). Teacher key follows; distribute without the key if desired. No official examination material is reproduced.

| Lesson | Read | Preparation and diagnostic question |
|---|---|---|
| 1 | Reading 1–6 | Sketch a greenhouse computer. Locate sensor, processor, working readings, persistent program and motor. Predict which information survives power loss. Explain whether an embedded controller can be networked. |
| 2 | Reading 7–12 | Arrange: fuse, rasterise, transfer, charge drum, apply toner, expose with laser. Draw sound-to-samples and samples-to-sound chains. Predict a capacity-4 buffer receiving 5 then consuming 1. |
| 3 | Reading 13–18 | Make three columns headed magnetic, flash, optical. Add one physical storage mechanism each. Explain why a touchscreen has two roles and why VR needs input as well as display output. |
| 4 | Reading 19–24 | Compare a thermometer display with a thermostat. Select sensors for pipe pressure and movement, identify a temperature-changing actuator, and complete a feedback loop. |
| 5 | Reading 25–30 | From memory attempt NOT and AND tables. Predict OR and XOR outputs for 11. For (A OR B) AND NOT C, calculate P, Q and X at 011. |
| 6 | Reading 31–36 | Define signals for an armed-door alarm with maintenance suppression. Write an expression, list how many rows its truth table needs, and sketch gates with labelled wires. |

## Teacher diagnostic key
1. Sensor supplies input; processor makes decisions; RAM holds working readings; ROM-family/flash stores program; motor opens vent. Ordinary RAM loses unsaved content, suitable non-volatile storage persists. Networking does not exclude an embedded purpose. If learners classify by size instead of purpose, use a connected washing machine counterexample.
2. Rasterise -> charge drum -> laser exposure -> toner -> transfer -> fusing (then clean/reset). Microphone: sound moves diaphragm and transducer creates varying voltage, ADC samples. Speaker: DAC/amplifier drive coil/cone to move air. Buffer accepts 4, rejects 1, consumes 1, leaves 3 under receive-first ordering.
3. Magnetic patterns on rotating platters; trapped charge in flash cells; laser/reflection changes on an optical recording surface. Touch is input and displayed feedback output. VR tracks pose to update stereo images; a display alone does not track the viewer.
4. Display reports; thermostat actuates heating/cooling based on readings. Pressure sensor; infrared/PIR motion sensor where appropriate. Heater/fan/valve can alter conditions. Feedback: environment -> sensor -> processor comparison -> actuator -> environment.
5. NOT outputs 1,0 for inputs 0,1. AND outputs 0,0,0,1 in binary row order. At 11 OR=1, XOR=0. At ABC=011, P=1,Q=0,X=0. An answer 1 often indicates missing NOT or incorrect AND.
6. D=open, A=armed, M=maintenance; X=(D AND A) AND NOT M. Eight rows; two two-input AND gates and one NOT. At 111 output 0. Accept equivalent circuits that match all rows.

Use evidence diagnostically, not as a homework-completion score. Revisit the relevant misconception at the start of the matching lesson. [Instructor plan](instructor.md).
