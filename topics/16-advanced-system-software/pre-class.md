# Topic 16 — Before class

Allow 25–30 minutes. No installation beyond the extracted repository and a browser is needed for this preparation. Read student reading sections 1–6 and 21–23, but attempt these prompts first. Keep an initial answer and a revised answer in different colours. Do not use personal files or change OS settings.

## Retrieval and prediction
1. Name two resources an OS allocates and describe one conflict for each.
2. A user selects Open for a file. Name two low-level details the user need not supply. Does this imply every file can be opened?
3. Explain how two processes can use one stored program but have different states. Classify a process waiting for keyboard input as ready, running or blocked.
4. A running process requests a slow device operation. Predict which process state follows, and what event allows a return to the ready queue.
5. For a 64-byte page, split logical address 150 into page number and offset. Predict whether the offset changes during translation.
6. Trace the stack for 9 4 - 2 *. Show bottom to top left to right.
7. Tokenise sum := value + 15 in the toy language. Does a sequence of individually valid tokens necessarily form a valid expression?
8. Read the name grammar on slide 29. Decide whether A, B01, 1B and A_0 are admitted. Bring one near-miss of your own.

## Feedback — consult after attempting
1. Examples: processor time between ready processes; frames between address spaces; storage/device queues between I/O requests. State a conflict, not just a list of hardware.
2. Sector/block locations and device-controller commands are hidden behind services/drivers. Permissions, missing paths or device errors can still prevent success.
3. Each execution has its own context/data. Waiting for input is blocked, not ready; a ready process only lacks CPU allocation.
4. Running → blocked on the request; completion event/interrupt leads to ready. Dispatch later leads to running.
5. Page 2, offset 22 because 150=2×64+22; translation changes page/frame selection, not the offset.
6. [9], [9,4], [5], [5,2], [10]. At subtraction pop right=4 then left=9.
7. sum, :=, value, +, 15. No: 7 + * 2 has recognisable lexemes but invalid expression structure.
8. A and B01 admitted; 1B has an invalid first character and A_0 has a symbol outside the alphabet.

## Readiness check
If Q3–4 are uncertain, revisit the state diagram before scheduling. If Q5 is uncertain, practise quotient/remainder at the first and last byte of a page. If Q6 is uncertain, use a physical stack of cards before coding. Send no private data anywhere; discuss conceptual questions in class. Bring your revised answers and one question about a model assumption.
