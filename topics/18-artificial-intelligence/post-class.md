# After class — consolidate and transfer

Use after the six lessons. About 45 minutes; [reading](reading.md) is the reference. All tasks are original. Attempt before feedback.

## Independent tasks
1. (10 min) Use our graph but change C–G to 5. Trace Dijkstra with all tentative distances and predecessors; retain alphabetical ties. Reconstruct a least-cost route and explain when the goal becomes final.
2. (5 min) Reuse h=(6,5,4,3,0). Does changing C–G to 5 make any estimate an overestimate? Explain why a previously safe estimate need not be changed just because an edge cost increased.
3. (10 min) A shop has 30 labelled days of sales, wants daily numeric sales, and proposes a 20-hidden-layer network. Recommend a first modelling/evaluation approach and two cautions. A second team groups unlabelled basket descriptions. Contrast their learning category.
4. (10 min) For x=1,y=4,w=1,b=1, rate=.25, compute old prediction/loss and a single linear-unit update. Explain what backpropagation would add in a multilayer network.
5. (10 min) A robot earns one point for every object moved. Explain a likely reward loophole, propose a better reward/constraint, and distinguish exploration from exploitation. Write a 100-word reflection distinguishing a graph route, a prediction and a learned policy.

## Feedback and self-check
1. S gives A=2,B=5. A improves B=3,C=6. B improves C=4,G=10. C improves G=9. G is selected at 9: S–A–B–C–G, cost 2+1+1+5=9; X unreachable. Stopping when G first becomes 10 is premature. 2. No; increases cannot create a cheaper route in this non-negative graph. Consistency remains true for the enlarged edge, all other inequalities unchanged. 3. Supervised regression; start with an interpretable baseline and held-out evaluation. Thirty days may not represent seasons; deep models risk overfitting and unjustified complexity. Avoid duplicates/leakage and compare representative errors. Unlabelled grouping is unsupervised and clusters lack guaranteed commercial meaning. 4. Prediction=2,error=−2,loss=2,dw=−2,db=−2; w=1.5,b=1.5; new prediction=3. Backpropagation attributes loss sensitivity to earlier layers via dependencies; an optimiser uses gradients. 5. Moving the same object repeatedly can maximise the reward without completing work. Reward correct safe placement once per object and impose safety constraints; test in simulation. Exploration tests uncertain actions; exploitation follows the current preferred policy. Do not claim the reward design guarantees safety.

## Corrections and next steps
Use a different colour for corrected intermediate values; identify whether the issue was concept, arithmetic, trace convention or justification. Repeat one analogous example without notes. If graph traces fail, revisit slides 4–14 before Topic 19. If learning categories fail, create a table of available feedback and desired output, not a list of buzzwords. Stretch: compare two different consistent heuristics; do not implement graph search as a syllabus requirement.
