# Topic 19 — original 40-mark assessment
50 minutes suggested, no calculator/internet/teacher answers. Independent classroom practice, not a Cambridge paper or grade predictor. Indices zero-based. Use clear pseudocode or Python when asked. Paper 3: theory/traces; Paper 4: programming Practical. Teachers may schedule a separate coding follow-up.

## 1 Search contracts [4]
An unsorted array holds 500 club member numbers. (a) Choose a search for ONE lookup without preprocessing and explain. [2] (b) Explain why the usual binary-search O(log n) analysis depends on both ordering and access. [2]

## 2 Bounds and implementation [6]
(a) Trace binary search for 16 in [2,6,10,14,18,22], showing inclusive low,high,mid,value per probe and final result. [3] (b) Write iterative binary search for ascending input, returning a matching index or -1. [3]

## 3 Sorting and complexity [6]
(a) Show the whole array after EACH outer insertion-sort pass on [7,2,5,1]. [3] (b) Give best/worst time of early-exit bubble sort and identify relevant input orders. [2] (c) Explain why copying input before sorting changes the complete extra-space cost compared with an in-place core. [1]

## 4 Stack and circular queue [6]
(a) Write bounded-array push/pop using top as NEXT FREE, including full/empty handling. [3] (b) A capacity-3 queue starts front=0,count=0. Enqueue A,B,C, dequeue once, enqueue D. Give removed value, final physical array, logical order,front,count and the enqueue-position formula. [3]

## 5 Linked list [6]
Four slots have values=[9,2,7,None],links=[-1,0,1,-1],head=2,free=3; null is -1. (a) Give the logical sequence and index path to find 9. [2] (b) Delete the first logical occurrence of 2, recycling its slot. Give updated links,head,free and explain bypass/recycling. [2] (c) Write head-insertion steps including the full check. [2]

## 6 Trees and representations [4]
(a) Insert 24,11,38,6,17,31 into an empty unique-key BST; draw it and give the search path to 31. [2] (b) Explain why increasing-order insertion may make search linear. [1] (c) Describe a dictionary implemented using another ADT and its lookup cost. [1]

## 7 Recursive calls and returns [4]
For f(n): if n==0 return 1; otherwise return n*f(n-1), on non-negative integers: (a) trace f(3), including base call and all returns; [2] (b) explain the runtime stack's role and one item of per-call state; [1] (c) compare its auxiliary space with an iterative accumulator. [1]

## 8 Choose and justify [4]
(a) A delivery map has one-way roads with different travel times. Identify suitable graph features and justify graph use rather than a flat list. [2] (b) Write an index-based recursive array sum with base/progress and no slicing; explain one benefit of recursion on tree problems and one limitation. [2]

Total 40. End. Teacher guidance is separate; public answers/tests are not secure assessment materials. All questions are original.
