# Topic 6 practicals and challenges

Five safe Python 3.10+ labs, standard library only. Use a new local folder containing starter.py, solutions.py and test_solutions.py from this topic. Run commands from that folder. All data is invented; do not enter passwords, biometrics, personal records or real keys. There is no malware, scanning, phishing deployment, cipher construction or cryptanalysis. Permissions here are dictionary-based policy decisions, not operating-system enforcement. Check digits, parity and the checksum are for accidental-error teaching, never secure authentication.

## Setup and evidence
1. Run: python -m unittest -v test_solutions.py
2. Expect 28 reference test methods. Record the command, Python version, failures (if any) and output. The repository workflow runs these in a separate process from other topics.
3. Copy test_solutions.py to a separate working folder with starter.py; change its import from solutions to starter. The starter deliberately raises NotImplementedError. Do not change the reference tests in the repository just to obtain green results.
4. For each function, predict one normal, one boundary and one invalid outcome before coding. Save your own tests and a brief explanation of what passing tests cannot establish.

## Lab A — deny by default (6.1, 20 minutes)
Build may(role, action). reader may read; clerk may read/append; manager may read/append/correct. Unknown roles or actions return False. No role can delete. Table-trace all twelve combinations of the three roles and four named actions, then add an unknown role.

Expected examples: may('reader','read') is True; may('clerk','correct') is False; may('manager','delete') is False. Explain why calling this function is not a login. It has no identity check, protected storage or operating-system enforcement.

Challenge: propose a separate role-change review procedure. Write two tests for revoked rights using your own extension, without changing the specified reference interface. Do not modify your real computer's permissions.

## Lab B — validation pipeline and entry verification (6.2, 35 minutes)
Implement validate(code, quantity, branch, branches). Return a list of every failed check in this fixed order: presence, length, format, range, existence. Presence means code is a string with some non-whitespace content. Length means exactly five characters. Format means two uppercase ASCII letters followed by three ASCII digits. Quantity must be an actual int, not bool, and between 1 and 25 inclusive. Branch must be in the supplied set; callers supply hashable branch IDs. No coercion or silent trimming. More than one code check can fail at once.

With branches={'N'}, ('AB042',1,'N') gives []; ('AB42',26,'S') gives ['length','format','range','existence']. Implement within_limit(value,upper) for an integer upper-bound-only check; -1 passes when upper is 25 because there is no lower bound. Reject bools/non-integers. Explain why production quantities need more than that one limit.

Implement double_entry(first,second) as exact equality for the classroom strings. 'AB' and 'AB ' do not match. Compare two independently typed synthetic codes; a mismatch needs checking against the source, not guessing which entry is correct. Double entry is verification, not a replacement for validation.

Challenge: make a test record that passes all validation rules but differs from a synthetic source. Explain why business accuracy needs source checking. Do not attempt to access a real catalogue.

## Lab C — an original check-digit rule (6.2, 25 minutes)
check_digit(payload) accepts exactly four ASCII decimal digits; otherwise raise ValueError. Weights left to right: 1,3,1,3. Return the decimal digit that makes the weighted sum plus that digit divisible by ten. Preserve leading zeros. code_ok(code) returns False for malformed five-character codes or a nonmatching final digit, not an exception.

Trace: 3142 -> 3+3+4+6=16 -> 4 -> complete 31424. For 0000 the digit is 0, not 10. Test normal inputs, leading zeros, short strings, letters and non-ASCII digits. Explain why passing this rule is not evidence that the identifier exists in a real reference list. This exercise is not an identifier-security scheme.

## Lab D — even byte and block parity (6.2, 35 minutes)
add_even(bits) accepts a nonempty string of binary characters and appends the even-parity bit on the right. even_ok(frame) returns whether a nonempty binary string has an even total of ones. Invalid strings or nonstrings raise ValueError. Start with four data bits for tracing, then test eight data bits.

Implement block_frame(rows) for a nonempty rectangular list/tuple of nonempty binary strings: append each row's even-parity bit, then append the even column-parity row including a corner bit. Input ['1011','0110','1100'] must produce ['10111','01100','11000','00011']. Reject empty/ragged/invalid input with ValueError. Do not mutate the caller's rows.

parity_report(frame) returns two lists of zero-based indices: failing rows, failing columns. Check the parity row and column too. Require a rectangular framed list/tuple with at least two rows and two columns. For ['10111','01000','11000','00011'], report ([1],[2]). That is the location of a simulated single noise bit, not permission to assume every damaged message has only one error. Do not implement automatic correction or explore deliberate alteration.

Challenge: explain in words why a parity-bit error can cause a failed row/column even if the data bits were unchanged. Use the corner-noise reference test. State the single-error assumption before interpreting an intersection.

## Lab E — checksum receiver policy (6.2, 25 minutes)
checksum(data) materialises an iterable of actual integers 0..255, rejecting invalid elements with ValueError. Return sum(values) % 256; empty input has checksum zero. This is a locally specified model, not a real network protocol or cryptographic hash. [100,90,80] gives 14. [255,1] gives zero, illustrating wraparound, not an empty message.

Write a receiver wrapper outside solutions.py: compare an independently supplied expected checksum with the recomputed value. Output accept-for-further-checking on equality, retransmit on mismatch. For the same data, expected 14 accepts and expected 15 requests retransmission. Do not label a passing message authentic or certainly accurate.

Challenge: design an import checklist combining format, existence, range, source verification and permissions. Justify which rule each test checks. Do not use a simple checksum as a security control.

## Teacher review rubric (not the summative exam)
For each lab, award feedback on: correct interface and explicit assumptions; accurate normal/boundary/invalid tests; worked trace matching output; and an honest limitation. Reference implementations are in solutions.py, with 28 test methods. A green sample suite is evidence for those cases, not proof of correctness for every possible input.
