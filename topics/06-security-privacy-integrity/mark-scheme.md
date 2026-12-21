# Topic 6 teacher marking guidance — 40 marks

Original guidance for assessment.md only, not Cambridge's mark scheme. Credit equivalent correct explanations in context. Award each independent point once. Named controls without their required mechanism earn no explanation credit. No negative marking. When a question asks for two, assess the first two distinct answers; do not reward a long contradictory list. Public teacher file: distribute separately from student assessment.

## 6.1 (16)
**1a [3]** One each: security protects data/system from unauthorised activity or damage (unauthorised viewing is a security breach); privacy concerns appropriate use/disclosure of personal records (viewing outside the permitted audience); integrity concerns accuracy/completeness/consistency (incorrect date). Allow overlap in consequences but require the distinction, not three synonyms.
**1b [3]** One for compromised/unmaintained workstation being able to misuse a session or disrupt access despite file protection; one for a suitable system control with purpose (e.g. trusted updates address known software faults, endpoint protection detects malware); one for a data-level control with purpose (e.g. role access rights restrict who can edit records, encryption protects readability of stolen stored data). Do not count the same control twice without different relevant mechanisms.

**2a [2]** One: authentication checks claimed receptionist identity; one: authorisation controls permitted operations, allowing appointment viewing but denying clinical-note changes.
**2b [2]** One: individual accounts allow role-specific rights or attribution, explained; one: a biometric limitation such as false rejection blocking a legitimate user, false acceptance admitting another, sensitive template handling, accessibility, or difficulty of replacement, explained. Not “biometrics are always accurate”.
**2c [2]** One: successful verification supports origin and unaltered signed content given a trusted public key/control of private key; one: a signature does not hide the plaintext, so confidentiality needs an appropriate encryption mechanism. Do not require cryptographic implementation details.

**3a [2]** One: deceptive urgent communication induces credential entry/action (phishing); one: pharming redirects an intended genuine visit towards a false destination rather than relying only on a deceptive message.
**3b [2]** One each for two distinct measure-plus-mechanism statements: independently navigate/contact a known official channel rather than use the message link; training/reporting reduces deceptive-action risk; firewall restricts unwanted network connections; updated anti-virus detects/blocks malicious code; anti-spyware detects covert collection. An honest limitation strengthens reasoning but is not an extra mark. Do not credit a claim that any one tool stops everything.

## 6.2 (24)
**4a [1]** Format check rejects Ab042 because its second letter is lowercase rather than uppercase.
**4b [1]** Both 1 and 25 accepted; 26 rejected (all required).
**4c [2]** Presence checks a branch ID has been supplied (one); existence checks it occurs in the current authoritative branch table (one). “Not empty” alone is not existence.
**4d [2]** One: five characters could have wrong types/order, e.g. ABCDE; one: upper bound alone allows values below 1, so add lower-bound/type checks for stated quantity rule. Accept equivalent precise explanation.

**5a [3]** Weighted products 2,12,0,3 (one); sum 17 (one); digit 3 makes 20, so complete code 24013 (one). Award final-digit credit after an arithmetic slip if the student's clearly stated weighted total is consistently brought to a multiple of 10 by a digit 0–9; maximum 2 in that case. A correct unsupported digit earns only the final point.
**5b [1]** The calculation checks internal consistency, not membership in an issued-code reference list.

**6a [2]** One: compare entered fields deliberately with the source and investigate/correct discrepancies; one: independently enter twice and compare, resolving differences against the source.
**6b [2]** One: copying duplicates any first-entry error and is not independent; one: source itself or the same interpretation can be wrong even when independent copies match.

**7a [2]** Four ones (one), parity 0 / complete 110010100 (one) so total remains even. Credit correctly identified data bits with clear parity position.
**7b [2]** Row 2 column 3 intersection (one); one: multiple errors can make localisation unreliable/ambiguous, or the inference relies on exactly one error. “Always fix that bit” is not sufficient.
**7c [2]** Sum 270, remainder 14 (one); mismatch with 15 means flag/reject/request retransmission under the protocol, not silent use (one). For correct policy after a visible arithmetic slip, allow the response point only if the student's own comparison shows mismatch.

**8 [4]** Two distinct limitation-plus-safeguard pairs, two marks each: one for explained limitation, one for relevant safeguard. Examples: plausible false input can pass validation -> visual verification against a reliable source/appropriate source correction; encryption does not decide legitimate roles -> least-privilege rights and review; authorised endpoint compromise can expose decrypted data -> maintained endpoint protection/updates; encryption does not ensure availability/key recovery -> tested protected backups and key recovery; appropriate collection/use not guaranteed -> minimisation and access governance. Do not double-count two versions of “data can still be wrong”. No marks for attacking or weakening cryptographic protections.

## Feedback after marking
Totals: Q1 6 + Q2 6 + Q3 4 + Q4 6 + Q5 4 + Q6 4 + Q7 6 + Q8 4 = 40. Record a section subtotal (16/24), not an invented Cambridge grade boundary. Have students rewrite one explanation as control → mechanism → benefit → limitation. Revisit distinction errors before repeating arithmetic. These public practice questions are not secure high-stakes assessment material.
