# Topic 18 — Six-lesson instructor manual

Independent planning for Cambridge 9618 2027–2029 version 3, §18.1, printed p.36. These six 60-minute lessons are suggestions, not Cambridge's scheme of work. Paper 3 is Advanced Theory. Python is an optional conceptual model, not a graph-programming assessment requirement. Official scope: [syllabus](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf). [Assessment alignment](../../curriculum/assessment.md).

## Outcomes and prior knowledge
Learners should model states/relationships as graphs; trace Dijkstra and A* with costs/predecessors; distinguish learning categories, architectures and suitable tasks; explain neural units, layered representations, forward/loss/backward/update stages; reason about regression, data and evaluation. Retrieve variables, lists, simple arithmetic and graph/path terminology first. Do not require calculus or a library-based network implementation. Calculators are not used in the theory practice; choose manageable numbers. Provide printed trace tables for students who find copying from the screen difficult.

## Lesson 1 — Graphs and Dijkstra (slides 1–8)
0–5: pre-class retrieval; collect one anonymous uncertainty. 5–12: distinguish AI from learning; model a museum as states/edges/costs. 12–20: show slide 4's edge diagram; pairs explain direction, weight and isolated X. 20–30: teacher models initialisation, tentative versus settled values and predecessors. 30–43: paired trace: driver updates table, navigator challenges each relaxation. Use S–A2,S–B5,A–B1,A–C4,B–C1,B–G7,C–G3. 43–52: reconstruct from G backwards; ask why discovering G at 10 cannot end the search. 52–57: quiz 1–7. 57–60: exit: one difference between selected order and path. Homework: reading §§1–3.

Observe: a learner who gives the correct route but no intermediate states has not yet shown a reliable trace. Scaffold by preprinting vertex columns and blank predecessor cells; stretch by adding a genuinely directed edge and asking which routes vanish. Do not introduce negative-edge traces as valid Dijkstra examples.

## Lesson 2 — Informed search (slides 9–14)
0–6: reconstruct yesterday's route without notes. 6–14: separate g,h,f on colour-coded cards; colour is redundant with labels. 14–24: teacher traces A* using h(S)=6,A5,B4,C3,G0; state alphabetical ties and retain predecessors on equal cost. 24–37: students complete frontier states, then compare them with Dijkstra's. 37–44: explain admissibility, consistency and stopping when the goal is selected. Keep reopening an extension caveat, not a code demand. 44–54: optional Lab1, sorting supplied frontier rows only; otherwise paper priority cards. 54–60: quiz8–12 and exit: why A* is not greedy h-only. Homework: trace the changed C–G edge in post-class task1.

Both algorithms expand S,A,B,C,G in our graph. Do not manufacture an efficiency advantage. Different legitimate tie conventions can change a trace; award consistent alternatives when the question does not stipulate a tie rule. Distinguish a final distance from an estimate.

## Lesson 3 — Learning categories and reward (slides 15–20)
0–6: sort examples by feedback available, not by application name. 6–16: supervised labels, classification versus regression. 16–25: unsupervised grouping; no target label does not mean no data. 25–37: reinforcement agent/state/action/reward/next-state cycle and delayed reward. 37–48: Lab5 return calculations, or paper P/Q sequences. 48–55: teams critique a robot rewarded for every object moved; revise reward and safety constraints without claiming a guarantee. 55–60: quiz13–15 and transfer exit. Homework: reading §5 and scenario table.

Support: give three columns headed target examples, unlabelled observations, interaction/rewards. Stretch: explain how the same neural architecture can be used with different learning feedback. Avoid assuming that any automated system is a learning system.

## Lesson 4 — Neural representations (slides 21–26)
0–5: recall category versus architecture. 5–15: labelled input/hidden/output sketch; demonstrate weighted sum and bias. 15–25: learners compute z=.25 for our original two-input unit; compare a negative result and the zero boundary. 25–38: Lab2 with paired prediction/run/explanation records. 38–48: discuss hidden layers, nonlinear activations and hierarchical features; contrast a small baseline with a deep image model. 48–55: critique 'deep means conscious' and 'more layers always improve'. 55–60: quiz16–17 and exit explanation. Homework: reading §6.

The threshold unit is intentionally not differentiated in the next lesson. Use the explicitly linear unit in Lab4; this prevents an incorrect claim that a step threshold has the same useful gradient everywhere as a linear unit. Feature hierarchy is illustrative, not a guarantee every unit has a neat human-readable concept.

## Lesson 5 — Training and regression (slides 27–32)
0–6: predict a linear unit's output. 6–16: sequence forward pass → loss → backward gradients → optimiser update. 16–25: teacher models x2,target5,w1,b0: prediction2,error−3,half-squared loss4.5. With rate.1 update w1.6,b.3 simultaneously. 25–39: Lab4; vary rate to1 and explain overshoot. 39–49: regression line and MSE, Lab3 or paper residual table; explicitly distinguish MSE from half-squared single-example loss. 49–56: quiz18–19; ask which numbers came from old parameters. 56–60: exit: what backpropagation contributes to earlier layers. Homework: reading §§7–8.

Derivatives in the worked one-unit example are supplied relationships, not an extra syllabus calculus requirement. Backpropagation computes gradients; gradient descent uses them. Learners should be able to explain both in words. Simultaneous parameter updates must not use an already updated weight to calculate the old error.

## Lesson 6 — Evidence, application and assessment (slides 33–36)
0–6: retrieval of two misconceptions. 6–15: representative data, train/validation/test roles, leakage and subgroup errors. 15–25: groups justify choices for library attendance, unlabelled patterns and simulated control. 25–30: establish that a perfect training score is not independent evidence. 30–50: a selected 16-mark subset of assessment questions, then peer feedback against a teacher-selected excerpt of guidance. 50–57: correct the earliest wrong trace/gradient step. 57–60: exit: one justified model choice and one limitation. Schedule the complete original 40-mark, 50-minute assessment separately, rather than pretending it fits in these final30 minutes. Post-class tasks consolidate transfer.

## Common misconceptions and responses
| Misconception | Evidence to elicit | Response |
|---|---|---|
| AI always learns | Ask whether Dijkstra changes parameters from examples | Separate fixed search procedure from learning |
| Crossing lines create a node | Ask for its label in the vertex set | Use explicit edge list; absence matters |
| First discovered means shortest | Ask for G after B versus after C | Contrast10 with7 |
| Selection order is always a path | Ask which edges connect the recorded predecessor chain | Reconstruct backwards, then reverse |
| h is known distance | Ask whether it can be an underestimate | Separate actual prefix from estimated suffix |
| A* always faster | Compare expansions on the shared graph | Same five selected vertices here |
| No labels means no data | Ask what is being grouped | Unlabelled examples still supply features |
| Reward is always the correct action | Ask about delayed plant damage | Actions/outcomes yield scalar feedback, possibly misleading |
| Deep means human-like understanding | Ask what depth counts | Multiple hidden layers, no consciousness claim |
| Backpropagation changes weights by itself | Order gradient calculation and update cards | Different roles, often taught together |
| Small training loss proves deployment success | Ask what independent data was used | Held-out and representative evaluation |
| Regression establishes cause | Ask what confounders were measured | Predictive association is not causal proof |

## Component evidence map
| §18.1 coverage | Slides | Reading | Practice / assessment |
|---|---|---|---|
| Graph purposes/structure | 3–5 | §§1–2 | Pre1; quiz1–3; Q1a |
| Dijkstra searches | 6–8 | §3 | Post1; quiz4–7; Q1b–d |
| A* searches and comparison | 9–14 | §4 | Lab1 (priority model only); quiz8–12; Q2 |
| Supervised/unsupervised machine learning | 15–17 | §5 | Pre2; quiz13–14; Q3a |
| Reinforcement learning/reasons | 18–20 | §5 | Lab5; post5; quiz15; Q3b |
| Neural networks/deep learning/reasons | 21–26 | §6 | Lab2; quiz16–17; Q4a–b |
| Backpropagation | 27–30 | §7 | Lab4; post4; quiz18; Q4c |
| Regression methods | 31–32 | §8 | Lab3; quiz19; Q5a |
| Data/evaluation/limitations | 33–36 | §§7–9 | Post3; quiz20; Q5b |

## Practical logistics and assessment ethics
Standard-library Python3.10+; no internet, real personal data, accounts or external packages needed. Students work from a copy of starter.py as solutions.py in a separate folder; keep the teacher reference safe from accidental overwrite. Run all28 reference tests using the unchanged repository validation. A green suite samples a contract, not proof of universal numerical robustness. Record normal/boundary/invalid examples and explain failures. All answers, notes, tests and reveal text are publicly visible: separate classroom handouts, but never describe this public repository as a secure assessment system. Curated videos have text alternatives; third-party playback/caption accuracy must be checked locally before teaching. Slide controls work offline; download/extract the repository ZIP and open index.html. GitHub previews HTML source rather than executing decks.
