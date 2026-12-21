# Topic 11 — Before class (20 minutes)
Read the first half of [reading](reading.md), through supplied routines. Work on paper before opening code. Retrieve Topic 10's types and declaration ideas. No account or video is required.

## Student tasks
1. (3 min) Choose types for a visitor count, a measured mass and a two-letter code. Explain why the code is not numeric.
2. (5 min) Trace this flowchart described by labelled arrows: Start → INPUT N → N<0? Yes → OUTPUT "invalid" → Stop; No → R←4*N → OUTPUT R → Stop. Write the outputs for -2,0,3 and identify one branch that must not calculate R.
3. (4 min) Start X=5. Execute X←X+2 followed by X←X*3. Record both new values. Is X=5 a comparison or an assignment in pseudocode?
4. (4 min) Predict 13 DIV 5, 13 MOD 5 and 13/5. Explain why (Age>=12) AND (Age<=17) rejects Age=20.
5. (4 min) A supplied function DoublePlusOne(N) returns 2*N+1. Find DoublePlusOne(4), then use it in Cost←3*DoublePlusOne(4). Identify the argument and returned value.

Bring one uncertainty and a trace, not just final answers. Extension: draw conventional shapes for task 2, including labelled decision arrows.

## Teacher feedback — remove from student handout
1. INTEGER, REAL, STRING; arithmetic is inappropriate for a letter code and formatting may matter. 2. invalid,0,12; negative branch outputs invalid without evaluating R. 3. 7,21; = is comparison here, ← assigns. 4. 2,3,2.6; the upper bound is false at20, so the conjunction is false. 5. 9 then27; argument4, returned value9. If a learner reports27 as the function's own result, distinguish the call from the enclosing expression.

Use these as diagnostic evidence, not a graded entrance test. Group by misconception for the lesson-one modelling activity.
