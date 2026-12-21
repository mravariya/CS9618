# Topic 18 — Original 40-mark assessment

Independent Cambridge-style practice, NOT an official Cambridge paper or copied question. §18.1; Paper 3 Advanced Theory preparation. Suggested 50 minutes, no calculator. Show working and state assumptions. No graph-search code is required. All graphs, data and scenarios below are invented.

## Question 1 — Model and trace [14]
A museum robot uses an undirected weighted graph with vertices S,A,B,C,G and isolated X. Edges: S–A=2; S–B=5; A–B=1; A–C=4; B–C=1; B–G=7; C–G=3. No other edges exist. Costs are travel minutes.

(a) Explain what a vertex, an edge and a weight represent in this model, and why direction would matter for a one-way doorway. [4]
(b) Trace Dijkstra from S to G. Show the selected vertices in order, tentative costs and predecessor changes after each selection. Use alphabetical ties and retain an existing predecessor on equal-cost alternatives. [5]
(c) Reconstruct a least-cost route, calculate its cost and explain what distance remains recorded for X. [3]
(d) Explain why stopping when G is first discovered would be wrong in this example. [2]

## Question 2 — Informed search [6]
Use the same graph and h(S)=6,h(A)=5,h(B)=4,h(C)=3,h(G)=0.

(a) State the meaning of g,h,f and how A* selects its next vertex. [3]
(b) After expanding S and A, state g and f for frontier vertices B and C. Identify which is selected next. [2]
(c) Explain the priority rule when h is zero for every vertex. [1]

## Question 3 — Learning choices [8]
A farm has labelled daily weather/irrigation records and tomorrow's target is a numeric water requirement. A second project has unlabelled leaf images and wants groups of similar appearances. A third trains a simulated irrigation controller by rewarding reduced water use while keeping plants healthy.

(a) Choose and justify a learning category for the first two projects. State the output type for the first. [4]
(b) Identify the agent's action and reward in the third project, and explain exploration and one reward-design risk. [4]

## Question 4 — Neural networks and learning [8]
(a) Describe the roles of input, hidden and output layers. Explain what makes a network deep and give one reason to use it for complex images. [4]
(b) A unit has inputs (2,1), weights (.5,−1), bias .25. Calculate its weighted sum and threshold output where z≥0 gives 1. [2]
(c) Distinguish the role of backpropagation from the subsequent parameter update. [2]

## Question 5 — Regression and evidence [4]
A model predicts values (2,3,4) for actual targets (3,5,7).

(a) Calculate the residuals using actual−prediction and the mean squared error. Leave an exact fraction where appropriate. [2]
(b) Explain why zero training loss from a more complex replacement model would not alone justify deployment; propose one suitable evaluation check. [2]

End. Total 14+6+8+8+4=40. Teacher guidance is separate in mark-scheme.md and public in this repository; withhold it from a classroom handout, not as a security measure.
