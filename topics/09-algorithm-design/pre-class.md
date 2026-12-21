# Topic9 pre-class preparation

25 minutes, paper and local reading only. Read9.1 and the opening of9.2 in [reading](reading.md). Use invented examples; no real orders/ages are needed. Make an independent attempt before teacher feedback below.

1. A request contains boxes, express choice, label colour and decorative message. For the stated pricing rule, retain or omit each with a reason. What changes if the task is label printing? (5 min)
2. Decompose 'produce a quote' into subproblems with named input/output hand-offs. Explain why this is different from selecting relevant features. (5 min)
3. Write an identifier table for Boxes,Express,Fee and a fixed3-credit charge. Say which values are input/calculated/constant. (5 min)
4. Explain what is missing from 'calculate a fair fee'. Replace it with definite steps for4 express boxes under the reading rule. (5 min)
5. Predict whether an invented club admits age11 with a guest pass under (Age>=12) AND (Member OR GuestPass). Record one notation/logic question and confidence. (5 min)

## Teacher feedback — after attempt
1. Keep boxes/express for price; omit decorative colour/message. Colour becomes relevant for printing. Abstraction depends on purpose, and must preserve facts affecting the required result.
2. Acquire/check request→calculate base/surcharge→display result. Modules need agreed contracts. Decomposition splits responsibilities; abstraction selects relevant detail.
3. Boxes INTEGER input0..20; Express BOOLEAN input; Fee INTEGER result; UnitCharge INTEGER constant literal3. A declaration is not an INPUT and a constant is not a variable changing per quote.
4. The fee rule/steps are unspecified. For valid4 express boxes: base4*3=12, nonempty express adds5, output17. State assumptions/range rather than claiming raw input validation.
5. FALSE, because the age requirement is not met even though the pass is true. Parentheses prevent a pass overriding age. Use the current official pseudocode guide for notation, not Python copied into a Paper2 answer.

Bring reasons, not a downloaded answer sheet. No installation is needed for the first modelling activities; Python can be demonstrated later.
