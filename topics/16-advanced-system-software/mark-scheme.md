# Topic 16 — Original marking guidance (40 marks)

Teacher guidance for the original [assessment](assessment.md), not a Cambridge mark scheme. Award each listed point once; accept technically equivalent wording/workings. Do not require stock phrases. A bare policy/resource/stage name is insufficient where an explanation is requested. Use consistent follow-through for arithmetic slips where later method is correct, without awarding the same fact twice. No invented grade boundaries. Public answers cannot be kept secret through the slide controls.

## Q1 — 8 marks
(a) 1 each for two explained mechanisms, e.g. running ready CPU work while another process waits for I/O; buffering/queuing printer requests to coordinate access/different speeds; allocating memory so eligible work can proceed. Maximum2. Two versions of the same mechanism earn one. Do not credit “make the hardware faster” alone.
(b) 1 for a named-file operation being translated via OS services/drivers into low-level block/controller operations without the user specifying those details; 1 for an explained remaining failure such as permission denied, absent file or device error. Maximum2.
(c) Running→blocked on unavailable input1; blocked→ready on completion1. A direct blocked→running claim loses the completion point in this three-state model.
(d) 1 for kernel interrupt handling regaining control and choosing eligible ready work/update of scheduling structures; 1 for saving/restoring process context such as PC/registers/status so the old process can resume at the correct point. Both scheduling and preserved state required for2; a generic “handle interrupt” is insufficient.

## Q2 — 8 marks
(a) FCFS: D0–4 [1], E4–5 [1], F5–7 [1]. Non-pre-emption must be respected. Maximum3.
(b) SRT: D0–1 then E1–2 [1 for correct pre-emption and completion of E]; F2–4 [1]; D4–7 [1]. Maximum3. At time2 F needs2 and D needs3, so F is selected.
(c) E waits3 under FCFS and0 under SRT [1 for both]; 1 for a linked limitation, e.g. accurate remaining-burst estimates may not be available, long jobs can starve under continuing short arrivals, or pre-emption overhead/fairness needs can change the preferred policy. No credit for merely “SRT is faster”. Maximum2.

## Q3 — 10 marks
(a) page3 from 1667 div512 [1]; offset131 from remainder [1]; physical2691 =5×512+131 [1]. Maximum3. Correct final address without working can earn the final point, not inferred method points.
(b) Invalid: offsets are0–299, and offset must be less than length [1]. “At the end” without a bounds rule is insufficient.
(c) Paging fixed-size pages/frames versus variable-size logical segments [1 for comparison]; internal unused final-page space versus potential external holes between contiguous variable-size segments [1]. Maximum2. Do not credit “paging never wastes memory”.
(d) FIFO evicts1 [1], LRU evicts2 [1]. After the hit on1 FIFO age is unchanged while LRU recency changes. Explanation is useful diagnostic evidence but not a separate extra mark. Maximum2.
(e) Insufficient frames for active working sets leads to repeated eviction/reloading and storage transfers dominating useful work [1]; extra concurrent processes can increase frame pressure/faulting and reduce completed work rather than solve it [1]. Maximum2. High CPU utilisation alone is not proof of thrashing.

## Q4 — 6 marks
(a) @ fails lexical recognition of the stated toy alphabet/token rules [1]; 7 + * 2 fails syntax/grammar despite individually valid tokens [1]. Maximum2.
(b) 1 for code generation selecting illustrative target operations for multiplication/store, e.g. PUSH4; PUSH5; MUL; STORE x; 1 for permitted constant folding to20 (or equivalent valid optimisation) with observable behaviour preserved under the language rules. Maximum2. Target notation may vary; do not require a real instruction set. Merely deleting input or changing arithmetic meaning is not valid optimisation.
(c) 1 for analysing/carrying out source operations without first saving a separate translated whole-program executable; 1 for a qualified benefit/cost, e.g. rapid execution feedback during development or repeated interpretation overhead versus reusing a compiled target. Maximum2. Do not require or endorse a universal literal one-line-at-a-time implementation; internal parse structures/bytecode may exist.

## Q5 — 4 marks
(a) Complete derivation [1], e.g. <name>⇒<name><tail>⇒<name><tail><tail>⇒<letter><tail><tail>⇒A<tail><tail>⇒A0<tail>⇒A01. Reject0A because the initial symbol must derive from <letter>, hence A/B [1]. Alternative valid production order accepted. Maximum2.
(b) Diagram/precise route: ENTRY→mandatory LETTER(A/B)→junction→EXIT with junction→TAIL(A/B/0/1)→junction for zero or more repeats [1]; no direct entry bypass because it would admit empty input, which the BNF cannot derive [1]. Maximum2. A loop returning before the mandatory letter is not equivalent. Mark routes, not artistic quality.

## Q6 — 4 marks
(a) Stacks [18], [18,7], [18,7,4] [1 for correct pushes]; after subtraction [18,3] with right4/left7 [1]; after division [6] with right3/left18 [1]. Maximum3. A correct numeric answer alone earns at most the final point; workings requested.
(b) Binary + requires two operands but only5 is available: stack underflow, so reject [1]. Do not accept zero-filling or an unexplained partial result.

## Feedback and reteaching
- Q1: use state/event cards and separate abstraction from unrestricted permission.
- Q2: require a ready-queue snapshot at every arrival; re-teach remaining versus original burst. Follow with SJF/RR formative tasks because the summative sample does not cover every scheduler.
- Q3: mark offsets before multiplying, and list resident order after hits before choosing victims.
- Q4: use token/parse/target cards; require behaviour-preservation language for optimisation.
- Q5: follow every arrow and replace one non-terminal per derivation step; reject by a rule, not a guess.
- Q6: colour right/left operands separately, then check exactly one final result.

Record each learner's misconception, set a fresh example and reassess that component. Assessment performance is not a Cambridge grade prediction. Use [official past-paper listings](https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-computer-science-9618/past-papers/) for authorised additional practice; no official question or marking text is reproduced here.
