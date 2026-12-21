# Topic 19 — six-lesson instructor manual
Original local planning, not an official Cambridge scheme of work or mandated hours. Six 60-minute lessons plus independent lab work and a separate 50-minute assessment. Rechecked official 2027–2029 version 3 printed p.37 on 21 December 2026: §19.1 before §19.2. Prerequisites: Topics 9–12 and Topic 13 records/pointers; retrieve briefly, do not rebuild complete topics. Paper 3 is Advanced Theory; Paper 4 programming Practical. No graph-structure code or binary-tree deletion required here.

## Preparation and teaching approach
Download/extract the repository ZIP; open ../../index.html then Topic 19. GitHub previews HTML source. Try selector/buttons/keyboard and a reveal. Print trace sheets/readings if devices are unavailable. Teacher notes, tests and answers are public, so hide them during independent work as a teaching practice, not security. Use private question variants for secure assessment. Read pre-class predictions to select a brief intervention. Throughout use worked example -> faded trace -> independent implementation -> changed-input explanation. Freeze each pointer convention on the board; use text labels as well as colour.

## Lesson 1 — Search contracts and bounds (slides 1–7)
0–5 retrieval pre-class 1–2; 5–15 model first-match linear search, including missing/empty; 15–28 think-aloud absent binary target 20 with low/high/mid columns, predicting the discarded half; 28–40 paired Lab 1 implementation with inclusive bounds; 40–50 compare probe growth for n=7,15,31 and account for sorting/access costs; 50–57 mini-whiteboards quiz 1–4; 57–60 exit explain a non-progressing bound update. Pedagogy: require a row for the FINAL EMPTY interval, not merely the returned sentinel. Misconceptions: binary needs unique data (false), low=mid always progresses, logarithmic probes imply logarithmic time on every representation. Support: sorted cards and labelled bound boxes. Stretch: articulate the invariant that any possible match remains in the interval. Assign Lab 1 assertions and a changed-data trace.

## Lesson 2 — Sort variants and counting models (slides 8–12)
0–5 retrieve absent search; 5–17 bubble cards 9,3,7,1, marking fixed suffix; 17–28 insertion with separate key card and gap; 28–43 implement/instrument Lab 2 without built-in sort; 43–52 compare sorted/reverse/nearly-sorted evidence and copied versus in-place space; 52–57 quiz 5–9; 57–60 exit explain stability using equal-key tags. Pedagogy: distinguish a comparison from a swap/shift before collecting counts. Misconceptions: every bubble variant has the same best case, insertion sorts the whole suffix at once, copied storage can be silently omitted. Strict > preserves equal-key order. Support: supply pass rows, not a completed algorithm. Stretch: explain why a tiny timing sample cannot establish Big O. Assign counts and copy-preservation tests.

## Lesson 3 — Stack/queue invariants (slides 13–16)
0–6 ADT contract versus layout; 6–18 stack push/pop with next-free top and full/empty checks; 18–33 circular queue with three desk slots, front/count cards and wraparound; 33–48 implement Lab 3, especially capacity 1 and None payload; 48–56 quiz 10–11 and predict enqueue after removals; 56–60 exit compare physical and logical order. Misconceptions: top always refers to an occupied item, front==rear alone distinguishes empty/full, None always means vacancy. Support: pointer convention stays visible. Stretch: equivalent linked head/tail queue, including removal of last node. Require checks BEFORE mutation. Assign error-state assertions.

## Lesson 4 — Linked lists, free chains and dictionaries (slides 17–22)
0–5 retrieve pointer versus payload; 5–20 draw live/free chains in separately labelled colours; 20–32 insert 9,2,7 then delete 2 and recycle; 32–47 paired Lab 4 find/delete with explicit previous/current; 47–54 PairMap update versus duplicate key, lookup costs; 54–58 quiz 12–14; 58–60 exit explain head deletion. Misconceptions: scanning physical array order, indexing the -1 sentinel as a real slot, overwriting a successor before saving it, discarding rather than recycling capacity. Support: one before-state table, one field changed per trace step. Stretch: argue that disjoint live/free chains cover every slot. The 60-minute Lab 4 may span this lesson, Lesson 5 and independent time; do not rush three ADT implementations into one short activity.

## Lesson 5 — Trees, graphs and fair comparisons (slides 23–28)
0–5 retrieve dictionary contract; 5–18 insert tree keys 24,11,38,6,17,31, trace search 31/insert 29; 18–30 complete iterative BST insert/contains from Lab 4, discuss duplicate policy/node versus array layout; 30–40 compare increasing-order chain with balanced shape and O(h); 40–48 describe graph direction/weights and adjacency-list/matrix space, NO graph code; 48–56 compare workloads with time AND space; 56–60 quiz 15 and explain a misleading timing claim. Misconceptions: binary implies balanced, dictionary must hash, general graph must be a tree, Big O means seconds. Support: subtree inequalities on the drawing and verbal equivalents. Stretch: design dictionary entries in ordered-tree nodes. Assign graph justification and remaining Lab 4 tests.

## Lesson 6 — Recursion, activation records and unwinding (slides 29–36)
0–5 predict factorial(3); 5–20 one card/student per active frame, preserving parameter/return continuation, descend to base before unwinding; 20–32 index-based sum and recursive binary empty-interval base; 32–44 tree inorder and Lab 5 implementation; 44–52 compare time/stack with iteration, Python depth limits and slicing costs; 52–57 quiz 16–20; 57–60 exit choose recursion with a benefit AND limitation. Misconceptions: all calls share one local n, written base case alone guarantees termination, compiler computes data-dependent calls at compile time, tail recursion is automatically free in Python. Support: pending-expression/returned-value columns. Stretch: explicit-stack inorder, O(h) working space. Schedule the original 40-mark assessment separately, after post-class transfer, not squeezed into this lesson.

## Component evidence map
|Scope|Teaching|Student evidence|Assessment|
|---|---|---|---|
|19.1 linear/binary search, conditions, size|slides 2–7; reading search|Lab 1; pre 1–2; post 1|quiz 1–4; Q1–2|
|19.1 insertion/bubble, initial order/size|slides 8–12; worked passes|Lab 2; post 2|quiz 5–9; Q3|
|19.1 stack/queue insert/delete, representations|slides 13–16|Lab 3; pre 4; post 3|quiz 10–11; Q4|
|19.1 linked find/insert/delete/free reuse|slides 17–21|Lab 4; pre 5; post 4|quiz 12–13; Q5|
|19.1 dictionary, ADT from another ADT|slide 22; pair-list model|Lab 4; post 6|quiz 14; Q6c|
|19.1 binary-tree find/insert, layouts|slides 23–25|Lab 4; post 5|quiz 15; Q6a–b|
|19.1 graph features/use, no code|slide 26; graph text/diagram|Lab 4 written challenge; post 6|quiz 15; Q8a|
|19.1 time/space Big O comparisons|slides 7,12,25,27–28|all lab reflections|Q1b,Q3b–c,Q6b–c|
|19.2 essential features/code/traces/uses|slides 29–30,33–36|Lab 5; pre 6; post 7–8|quiz 16–17,19–20; Q7,Q8b|
|19.2 compiler/runtime stack, unwind|slides 31–32|activation-record trace|quiz 18; Q7b–c|

## Feedback and differentiation
Use the 20 checks across lessons, not only as a final quiz. Inspect two independent traces per learner and listen for invariant language. Adapt the next retrieval task from errors. Public tests contain 28 methods covering empty/singleton/missing/duplicates, sorted/reverse, capacity/wrap/full/empty/recycling and recursive bounds. They are samples, not exhaustive correctness/stability proof. Learners add tests and explain a changed input rather than chasing green ticks. Collect assessment attempts before teacher answers; accept consistent correct alternatives, not only reference formatting. No invented Cambridge grade boundaries.

## Access, safety and resources
All diagrams have text descriptions; allow tables/verbal structures instead of drawing. Long slides scroll and controls have keyboard/touch access; do not force a fixed aspect ratio. Optional free primary reading and two MIT video selections are in resources.md; playback/caption accuracy is not claimed. Reading and traces provide fully local alternatives. Use small invented data; no accounts, packages, personal data, graph code or network tasks. Avoid deep recursion/unbounded benchmarks and never alter Python's recursion limit. Official syllabus and past-paper listings are linked, not copied. README records exact validation evidence and limits.
