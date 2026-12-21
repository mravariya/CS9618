# Twenty formative checks — §18.1

Original low-stakes checks. Use mini-whiteboards or paired explanations. Reveal answers only after every learner commits. Suggested 1 point each, diagnostic only; a correct word without its requested explanation needs follow-up.

1. In a hospital routing graph, what might a vertex and edge represent?
2. What does a directed edge change about a possible route?
3. Why is an isolated vertex not necessarily a data error?
4. In Dijkstra, what is the start distance and every other initial distance?
5. What information must change when a shorter route to a vertex is found?
6. A goal first gets distance 12. May the search immediately stop? Explain.
7. State the edge-cost restriction used by Dijkstra here.
8. Given g=6,h=3, find f. Is it a known complete route cost?
9. Nodes P:(g=2,h=8), Q:(g=5,h=1). Which does A* select? Which would greedy h select? Explain the priorities.
10. What does A* become with all h=0?
11. Define an admissible estimate without claiming it is exact.
12. Does A* always expand fewer nodes than Dijkstra? Use our graph as evidence.
13. Predicting numeric rainfall from labelled examples: category and output type?
14. Grouping unlabelled machine sounds: category and one limitation?
15. Distinguish a reward from a target label.
16. Calculate z for inputs (2,1), weights (.5,−1), bias .25; threshold at z≥0.
17. Why can a neural network have negative weights and a bias?
18. Distinguish backpropagation from a parameter update.
19. Actual values (3,5), predictions (2,7): residuals y−ŷ and MSE?
20. A deep model scores perfectly on training data. Name two checks before claiming successful deployment.

## Teacher feedback
1. Room/state and permitted corridor/transition, with meaning tied to the scenario. 2. Only travel in the arrow's direction is permitted. 3. It can model a genuinely unreachable room. 4. Zero and infinity. 5. Tentative g and predecessor; A* also recomputes f. 6. No: another frontier path may improve it; select/settle it under the stated algorithm conditions. 7. Non-negative weights. 8. 9; it includes an estimate. 9. Q: f(P)=10,f(Q)=6; greedy also Q because 1<8. To expose a disagreement change P to (2,3): A* P at 5, greedy still Q. 10. Dijkstra's priority rule. 11. Never greater than the true cheapest remaining cost. 12. No; our example expands S,A,B,C,G in both. 13. Supervised regression. 14. Unsupervised; clusters need interpretation and may depend on scaling. 15. A reward evaluates an action/outcome and may be delayed, rather than providing the correct target for every training input. 16. z=.25,output=1. 17. Inhibiting/reducing a contribution and shifting the activation boundary. 18. Computing gradients backwards versus changing weights/biases using gradients. 19. 1,−2; MSE=(1+4)/2=2.5. 20. Representative held-out testing/leakage checks, subgroup errors, robustness, human oversight; accept two justified checks.

## Response rules
Errors 4–12: repeat a trace with a new tie order and require recorded predecessors. Errors 13–15: sort scenarios by feedback available. Errors 16–19: separate forward output, loss, gradient and update on four cards. Item 20: ask what evidence would falsify the claim. Recheck the weakest category at the next lesson's starter.
