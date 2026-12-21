# Before class — 25 minutes

Original preparation for §18.1. No AI account or installation required. Read [student notes](reading.md) §§1–2,5–6; leave algorithms for class. Bring paper and a pencil. Confidence ratings are diagnostic, not grades.

1. (5 min) Draw a map of four invented rooms and five weighted corridors. Label what vertices, edges and weights mean; add an isolated room. Explain what information your model omits.
2. (5 min) Classify: predicting a numeric electricity bill from past labelled records; grouping unlabelled sounds; learning a game's actions from rewards. State what training information each has.
3. (5 min) With inputs 2 and 1, weights .5 and −1, bias .25, find the weighted sum and output of a threshold at zero. Show each term.
4. (5 min) Explain why a program can plan a route intelligently without learning. Give one question about neural networks that you want answered.
5. (5 min) Retrieval: What is a path? What is a test case? Why keep examples not used in training? Rate confidence 0–2 for each.

## Feedback (open after attempting)
1. Several drawings work. A crossing is not a vertex unless labelled; only listed corridors are edges. The isolated room has no route from the others. Real restrictions/time variation are omitted unless modelled. 2. Supervised regression: numeric targets; unsupervised: no target labels; reinforcement: actions and reward feedback. 3. 2×.5+1×(−1)+.25=.25, so output 1. 4. Graph search follows a cost model and a specified search procedure; learning is not necessary. 5. A connected vertex sequence; a specified input with expected outcome; independent evaluation of generalisation. Teacher uses doubts to adjust lesson 1, not to infer student ability from confidence.
