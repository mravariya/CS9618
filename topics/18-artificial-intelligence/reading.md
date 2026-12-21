# Topic 18 — Artificial intelligence: student reading

Independent original teaching notes for Cambridge 9618 (2027–2029 version 3), §18.1, printed p.36. Paper 3 is Advanced Theory. These Python models support understanding, not an extra requirement to program graph algorithms. See [resources](resources.md) for official scope and external study.

## 1. A model is not the world
Artificial intelligence concerns systems carrying out tasks such as selecting a route, recognising patterns and making decisions. A fixed rule system can be AI without learning. Machine learning fits a model from experience/data rather than requiring a programmer to specify every decision. Neither label implies consciousness, truth or fairness. First identify the task, available information, desired output and the cost of an error. A route planner can use graph search without learning; a learned travel-time predictor could supply its edge weights. These are different roles.

## 2. Graphs represent states and possible moves
A vertex (node) represents an entity or state. An edge represents a relationship or allowed transition. A directed edge permits travel in its arrow's direction only; an undirected edge permits both directions. A weight gives a cost such as minutes, not necessarily physical distance. A path is a sequence of connected vertices; its cost is the sum of its edge weights. A cycle returns to a vertex. A disconnected vertex may have no path from the start. Do not infer an edge because two lines cross in a drawing.

Our original undirected example has vertices S,A,B,C,G and an isolated X. Edges are S–A:2, S–B:5, A–B:1, A–C:4, B–C:1, B–G:7, C–G:3. No other edges exist. The expensive direct-looking S–B–G path costs 12. S–A–B–C–G costs 7. A graph suppresses detail: queue time at a junction, vehicle restrictions and changing conditions need additional modelling. Search finds an optimum in the model, not a guarantee about reality.

## 3. Dijkstra: cheapest known distance first
Use non-negative edge costs. Maintain a tentative distance g and predecessor for every vertex. Set the start to zero, others to infinity; no predecessors initially. Repeatedly choose an unsettled vertex with smallest tentative g; settle it, then inspect each unsettled neighbour. If current g + edge cost is less than the neighbour's distance, replace its distance and predecessor. Distances are best known so far until settled. Stop for a single goal when that goal is selected/settled, not when first discovered. If all remaining distances are infinite, the remaining vertices are unreachable. For equal priorities in these notes, choose the alphabetically earlier label; equal-cost alternatives do not replace a predecessor. Other stated, consistent tie rules can yield different valid traces.

| Step: settled | A | B | C | G | Changes (distance, predecessor) |
|---|---:|---:|---:|---:|---|
| Start | ∞ | ∞ | ∞ | ∞ | S=0 |
| S | 2 | 5 | ∞ | ∞ | A=(2,S); B=(5,S) |
| A | 2 | 3 | 6 | ∞ | B=(3,A); C=(6,A) |
| B | 2 | 3 | 4 | 10 | C=(4,B); G=(10,B) |
| C | 2 | 3 | 4 | 7 | G=(7,C) |
| G | 2 | 3 | 4 | 7 | stop; X remains ∞ |

Reconstruct backwards G←C←B←A←S, then reverse it. Check 2+1+1+3=7. Merely listing settled vertices is not in general a path. Negative edges violate the settling justification: a later route could undercut an already settled distance. Do not use Dijkstra for such input.

## 4. A*: combine known and estimated cost
A* orders its frontier by f(n)=g(n)+h(n). g is the actual cost of the best route found from the start; h is an estimate of remaining cost to the goal. Greedy best-first search uses h alone, not f. Choose the lowest f, break ties alphabetically, update improved g/predecessors and f. Use h(G)=0. For this example use h(S)=6,h(A)=5,h(B)=4,h(C)=3,h(G)=0. Each estimate is no larger than the true remaining minimum; in addition these estimates are consistent: h(u)≤w(u,v)+h(v) for every permitted edge. With non-negative weights, this consistency permits a closed/settled-vertex implementation without reopening; a merely admissible but inconsistent heuristic may require reopening. Learners need clear traces, not graph-search code.

| Expanded | Frontier after expansion (vertex:g,h,f) |
|---|---|
| S | A:2,5,7; B:5,4,9 |
| A | B:3,4,7; C:6,3,9 |
| B | C:4,3,7; G:10,0,10 |
| C | G:7,0,7 |
| G | goal selected; route cost 7 |

A heuristic is not a weight to add once per edge. Recompute g+h at each frontier vertex. An overestimate can cause a cheaper goal route to be overlooked. With h=0 everywhere, priorities reduce to Dijkstra's. Good estimates may reduce exploration, but this small graph expands the same five connected vertices with either method. No claim that A* always expands fewer vertices is justified. A dead end may look close; unreachable goals still need handling.

## 5. Learning categories and reasons to use them
In supervised learning, training examples pair features (inputs) with known targets. A classification target is a category such as faulty/not faulty; a regression target is a numerical quantity such as power demand. Labels are needed during training, not supplied as the answer to the prediction being requested at deployment. Supervised methods suit tasks where representative labelled examples exist and a relationship can generalise. Producing trustworthy labels can be costly.

Unsupervised learning seeks structure without supplied target labels: grouping similar sensor readings, for example. A cluster number is not an externally verified diagnosis. Scale, distance measures and chosen number of clusters influence the result. A human may subsequently interpret groups; the original training task remains unlabelled.

Reinforcement learning uses an agent interacting with an environment. It observes a state, chooses an action, receives a reward and a next state, and learns a policy aimed at good cumulative return. Immediate reward and long-term return differ. Exploration tries uncertain actions; exploitation uses current knowledge. A warehouse simulator can let an agent experiment without risking people, but a policy that exploits simulator loopholes may fail in reality. Reward is not a correct answer label for every state. Poor rewards can encourage the wrong behaviour, and experiments can be costly or unsafe. A supervised classifier, unsupervised clusterer and reinforcement agent can all use neural networks; category and architecture are different axes.

## 6. Artificial neural networks
A network connects computational units through weighted links. Input units receive feature values; hidden layers transform representations; an output layer produces predictions. For one unit z=Σ(wᵢxᵢ)+b; an activation function maps z to an output. With x=(2,1), w=(0.5,−1), b=0.25, z=0.25; a threshold at z≥0 produces 1. Bias shifts the boundary. Negative weights can reduce activation. Artificial units are simplified mathematical devices, not biological brains.

Multiple layers can learn useful features from data, reducing the need to handcraft every rule for complex images or sounds. Nonlinear activations matter: simply chaining linear transformations does not create a general nonlinear model. Deep learning uses neural networks with multiple hidden layers; 'deep' is about layered representation, not a promise of understanding or accuracy. Deeper models often need substantial data, compute and careful tuning; a small interpretable model may be preferable for a small tabular dataset. Data quality and task fit matter more than a fashionable label.

## 7. Training, backpropagation and evaluation
A forward pass computes predictions from current weights. A loss measures mismatch with the training targets. Backpropagation propagates information about the loss backwards through the network, using local derivatives to compute how each weight and bias contributes to that loss. An optimiser such as gradient descent then updates parameters, commonly parameter := parameter − learning_rate × gradient. Backpropagation computes gradients; it is not itself the choice of optimiser. Layers pass error-related information backwards; raw original inputs are not simply reversed through the network.

An epoch is one pass over the training examples; a batch is a group used for an update. Repeated passes can reduce training loss, but too high a learning rate can overshoot. Too low a rate can be slow. A training run may get stuck or generalise poorly; zero training error is not a proof of success. Reserve validation data for design/tuning and untouched test data for a final evaluation; do not train on the test outcomes. Near-duplicate records across splits cause leakage. Small or unrepresentative data can produce misleading scores. Compare errors across relevant groups as well as overall performance. Human oversight, consent and privacy remain necessary.

## 8. Regression: predict quantities and measure residuals
In simple linear regression ŷ=mx+c, x is an input, m the slope and c the intercept. A residual here is y−ŷ. Squaring removes its sign and penalises large discrepancies. Mean squared error (MSE) is the sum of squared residuals divided by the number of examples. At x=1,2,3 and y=3,5,7, the line ŷ=2x+1 has zero residuals. The line ŷ=x+1 predicts 2,3,4; residuals 1,2,3 give MSE=(1+4+9)/3=14/3. In an exam leave an exact fraction; calculators are not permitted.

A fitting method chooses parameters that reduce loss. For a single linear unit with loss L=(ŷ−y)²/2, ŷ=wx+b, the gradients are (ŷ−y)x and (ŷ−y). At x=2,y=5,w=1,b=0: ŷ=2,error=−3,dw=−6,db=−3. One update at rate 0.1 yields w=1.6,b=0.3 and new prediction 3.5, closer to 5. This is a transparent one-unit gradient model supporting backpropagation; it is not a deep-network trainer or required calculus. Backpropagation extends the dependency calculation to earlier layers.

Regression need not be linear; polynomial regression can fit curved relations, but an overly flexible curve may fit noise. Logistic regression is conventionally used for classification despite its name; do not equate every method containing 'regression' with continuous-output prediction. Correlation does not establish causation. Predictions far beyond the training range (extrapolation) are less justified; a perfect fit to three samples cannot establish a universal physical law.

## 9. Decision practice
A library wants tomorrow's attendance: a supervised regression model is plausible with historical counts and relevant features. Grouping unfamiliar reading patterns without labels is unsupervised. Finding the least-cost route between branches is graph search. Learning a shelving robot's action policy from delayed rewards is reinforcement learning, preferably simulated first. Explain why the evidence/data structure supports the choice, then name a limitation and a check. Avoid unsupported claims that AI replaces all human judgement.

## Check your understanding
1. Why does discovering G at cost 10 not end our search? 2. Why is f not a route length? 3. Is a neural network necessarily supervised? 4. What is the difference between loss evaluation, gradient calculation and a parameter update? 5. What extra evidence is needed before deploying the library model?

Answers: 1. A better frontier path can still improve it; stop when G is selected under the stated conditions. 2. It contains an estimate of future cost. 3. No: architecture and learning category differ. 4. They measure mismatch, attribute sensitivity and change parameters respectively. 5. Representative held-out errors, leakage checks, subgroup analysis, operational constraints and appropriate oversight.
