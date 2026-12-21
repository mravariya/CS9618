# Five Python modelling labs and challenges

§18.1 supports Paper 3 theory. These original optional Python 3.10+ tasks consolidate reasoning; Cambridge does not require graph setup/access/search algorithms here. Standard library only, no network, packages, accounts, personal data or downloaded datasets. Use tiny invented values. [Starter](starter.py) · [Teacher reference](solutions.py) · [Tests](test_solutions.py).

Copy starter.py into a separate working folder as solutions.py and copy test_solutions.py there. Run python -m unittest -v. Do not overwrite the repository reference. Implement progressively; unfinished functions initially raise NotImplementedError. Retain a prediction/run/explanation log. Success means explaining the numeric result and its limitations, not simply a green test run. The 28 tests check selected cases, not mathematical correctness for every floating-point magnitude.

## Lab 1 — Frontier priorities (20 minutes; tests 1–7)
Input is a supplied list of (label,g,h) triples, not a graph. Return (label,priority) pairs sorted by g+h for A* or g for Dijkstra. Break ties alphabetically. Accept empty lists; reject duplicate/empty/non-string labels, negative or non-finite costs and booleans. Do not mutate the input. Predict [('A',7),('B',9)] for [('B',5,4),('A',2,5)]. Then set all h to zero and compare both modes. Challenge: supply two frontier nodes where greedy h-order disagrees with f-order. Explain why this utility neither finds a path nor validates that a heuristic is consistent. Complete the graph trace in reading.md by hand; never treat sorted rows as the entire algorithm.

## Lab 2 — Weighted unit (20 minutes; tests 8–11,28)
Return (z,activation), z=sum(x*w)+bias and activation=1 if z>=0 else 0. Inputs/weights must be equal nonempty finite real sequences, booleans excluded. For [2,1], [0.5,-1], bias .25 expect (.25,1). For [1],[0],0 expect (0,1): the boundary is inclusive. Challenge: vary only the bias to switch the output; explain what changed geometrically. Limitation: this threshold unit is not an entire neural network and is not differentiable at its threshold; Lab 4 therefore uses a linear unit instead.

## Lab 3 — Regression and loss (25 minutes; tests 12–18,28)
Implement linear_predictions(xs,m,c), allowing an empty xs list. Implement mean_squared_error(actual,predicted), requiring equal nonempty lists. All numbers must be finite, non-boolean real values. For xs=[1,2,3], m=2,c=1 expect [3,5,7] and zero MSE against [3,5,7]. For m=1,c=1 expect MSE 14/3. Challenge: create residuals with opposite signs that cancel in their sum but not their MSE. Discuss why an attendance prediction of -8 would be operationally invalid even if a formula returns it. No claim of fitting is made by merely generating predictions.

## Lab 4 — Error and one update (25 minutes; tests 19–22,28)
Implement gradient_step(x,target,weight,bias,rate). Use prediction=weight*x+bias, error=prediction-target, loss=error²/2, dw=error*x, db=error. Return (weight-rate*dw,bias-rate*db,OLD loss), computing both updates from old parameters. Require a positive finite rate. Example (2,5,1,0,.1) returns (1.6,.3,4.5). Challenge: use rate=1 on the same example, compare new loss to 4.5, and explain overshooting. This illustrates local gradient attribution; explain how a hidden layer would need backward dependencies. Do not claim to have implemented multilayer backpropagation.

## Lab 5 — Delayed rewards (20 minutes; tests 23–28)
For rewards r0,r1,... return r0+gamma*r1+gamma²*r2+..., with gamma in [0,1]. Empty episodes return 0. Reject non-finite or boolean values. Compute iteratively from the end to avoid recursion depth issues. [2,0,8], gamma=.5 gives 4; gamma=0 gives 2; gamma=1 gives 10. Challenge: policy P produces [4,0,0], Q produces [0,0,9]. Compare them at gamma=.5 and 1 (P wins at .5, Q at 1). Explain exploration/exploitation and propose a reward-hacking risk in a cleaning robot. The utility scores fixed episodes; it does not learn a policy or simulate an agent.

## Evidence sheet / teacher checkpoints
For each lab record normal, boundary and invalid cases; predicted and observed output; one limitation; one theory paragraph. Trace errors back to the earliest incorrect intermediate value. For rate=1 in Lab 4, w=7,b=3, prediction=17, new half-squared loss=72. Explain why a larger update is not automatically better. Numeric overflow for extreme finite magnitudes is outside this tiny-data model contract; use classroom-scale inputs. Teacher answers and tests are public, not secure assessment material.
