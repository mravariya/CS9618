# Teacher marking guidance — Topic 18 / 40

Original indicative guidance, NOT Cambridge marking material. Credit equivalent correct reasoning; do not award the same point twice. Apply follow-through to later calculations using a clearly recorded earlier arithmetic error unless it removes the assessed reasoning. Unsupported labels earn no explanation marks. Record content misconceptions separately from arithmetic slips. Suggested local diagnostic bands: 32–40 secure,24–31 developing,below24 reteach selected objectives; these are not Cambridge grades.

## Q1 [14]
(a) One each: vertex represents a location/state; edge a permitted corridor/transition; weight travel minutes/cost; a one-way doorway permits travel in only one direction. [4]
(b) One per correctly developed stage (distances and predecessor changes, not merely order): S makes A=2/S,B=5/S; A makes B=3/A,C=6/A; B makes C=4/B,G=10/B; C makes G=7/C; select G and stop, with order S,A,B,C,G consistent throughout. Initial S=0,others infinity assumed or shown. Accept a complete equivalent table with unchanged settled distances displayed. [5]
(c) S–A–B–C–G [1]; cost 7 with summation [1]; X remains infinity/unreachable [1]. Settled order alone is insufficient unless explicitly used as the connected reconstructed path.
(d) G first discovered at cost10 via B [1]; later C improves it to7, so discovery is not finalisation [1]. A generic 'not shortest' without the example earns at most1.

## Q2 [6]
(a) g=known cost from start [1]; h=estimated remaining cost [1]; f=g+h and smallest f chosen [1]. Do not accept h as an exact cost or greedy h-only selection.
(b) B:g3,f7 and C:g6,f9 [1 both]; B selected [1].
(c) f=g, so Dijkstra's cost-order rule under the same tie/settling conventions [1].

## Q3 [8]
(a) First supervised because labelled input/target examples [1 category,1 justification]; numerical regression output [1]; second unsupervised grouping because no targets supplied [1, both idea and reason].
(b) Action: choose irrigation amount/timing [1]; reward: reflects water saving AND plant health [1]; exploration tests uncertain actions rather than always choosing the current best [1]; risk: insufficient watering, measurement gaming or delayed plant damage could earn misleading reward, with a scenario link [1]. Do not credit a claim that reward alone guarantees safety.

## Q4 [8]
(a) Inputs receive features [1]; hidden layers transform representations [1]; output produces predictions [1]; multiple hidden layers plus learning hierarchical/complex visual features as the reason [1]. Merely saying 'more accurate' is insufficient for final mark.
(b) z=2×.5−1+.25=.25 [1]; output1 [1].
(c) Backpropagation computes loss gradients/error influence backwards through layers [1]; optimiser then changes weights/biases using those gradients and a rate [1]. Do not require calculus notation; 'reverse the input' is incorrect.

## Q5 [4]
(a) Residuals1,2,3 [1]; MSE=(1²+2²+3²)/3=14/3 [1]. No penalty for a correct exact fraction. A reversed residual sign loses only the residual mark if squared error is correct.
(b) Zero training loss may reflect memorisation/overfitting and not generalisation [1]; evaluate representative held-out data not used to fit/tune the final model, ideally with leakage/subgroup checks [1]. Generic 'test more' without independent-data meaning is insufficient.

## Feedback actions
Q1–2 weak: rebuild trace with cost/predecessor cards and challenge early stopping. Q3 weak: identify feedback type before choosing a method. Q4 weak: colour-code forward/loss/backward/update stages. Q5 weak: compare training and held-out errors. Invite learners to correct one explanation and solve a parallel numeric example without seeing this guide. Public solutions cannot secure an unseen assessment.
