# Topic 11 — Original summative assessment
40 marks • suggested50 minutes • AS Paper2 skills, sections11.1–11.3. Independent classroom assessment, not an official Cambridge paper. All questions are new. Answer in pseudocode unless a trace/explanation is requested. Use declarations and consistent indentation. Assume integer input unless otherwise stated. No network, code execution or public answer files during the assessment. String routine specifications are supplied below.

## Q1 — Translate a design [8]
a. A flowchart is described by labelled arrows: Start→INPUT Units→decision Units<0? Yes→OUTPUT "invalid"→Stop; No→Charge←Units*4→OUTPUT Charge→Stop. State outputs for Units=-2 and3. [2]
b. Write a complete pseudocode translation with a named constant for the rate and declared variables. Preserve both branches and operation order. [5]
c. Explain the difference between ← in your calculation and = in a condition. [1]

## Q2 — Expressions and supplied functions [5]
a. Evaluate 19 DIV 4 and19 MOD 4. [2]
b. Supplied MID(S,Start,Count) returns Count characters from string S starting at one-based Start. Give MID("kt62",2,2). [1]
c. Supplied Clamp(N,Low,High) returns Low if N<Low, High if N>High, or N otherwise. Find Clamp(14,2,9)*2 and explain which branch supplies the function result. [2]

## Q3 — Selection [7]
a. A parcel costs5 units for positive mass up to2kg,9 for mass above2 up to5kg, and14 above5kg. Write nested IF/ELSE pseudocode assigning Base. Weight is an already initialised positive REAL; Base is already declared INTEGER. [4]
b. Choice is an already initialised CHAR. Write CASE pseudocode producing "add" for 'A',"view" for 'V',"quit" for 'Q', and"invalid" otherwise. [3]

## Q4 — Repetition [8]
a. Total starts at0. Trace FOR I←1 TO4 with body Total←Total+I. Give final Total and number of body executions. [2]
b. Write pseudocode inputting non-negative integers until -1 and outputting their sum, excluding -1. Include declarations, initialisation, priming read and an advancing read. [4]
c. A user must enter an integer choice at least once; valid choices are2..6. Write a REPEAT input loop and explain why a post-condition loop fits. [2]

## Q5 — Routines and parameters [8]
~~~text
PROCEDURE RaiseCredit(BYREF Balance : INTEGER, BYVAL Extra : INTEGER)
    Balance ← Balance + Extra
    Extra ← 0
ENDPROCEDURE
~~~
a. Wallet=10 and Bonus=4. After CALL RaiseCredit(Wallet,Bonus), give both caller values and explain the different effects of the two parameter modes. [4]
b. Using that call, identify a formal parameter, an actual argument, and the routine header. [3]
c. State why a routine computing a charge needed in an arithmetic expression should be a function rather than a procedure. [1]

## Q6 — Composition and efficiency [4]
a. Write a function header and body for UnitCharge(Count:INTEGER) returning Count*6 as INTEGER. Count is non-negative. Show one assignment using its return value. [2]
b. A report separately traverses the same sentinel-terminated readings to calculate a sum and a count, then divides them. State one improvement reducing repeated work and one guard needed for an empty set of readings. [2]

Check:8+5+7+8+8+4=40. End of student paper. Teacher guidance is in a separate file and must not accompany closed copies.
