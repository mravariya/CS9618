# Topic 6 post-class consolidation

Student work, 35–45 minutes, plus unfinished lab coding as needed. All scenarios and questions are original. Use only fictional records. Do not investigate suspicious sites or collect real account details.

## Retrieval without notes (10 minutes)
A. Explain security, privacy and integrity using three different failures in a community sports club.
B. Distinguish account authentication from permission to change a record. Explain one biometric tradeoff.
C. Give one appropriate purpose each for a firewall, anti-spyware, encryption and a digital signature. Include a limitation for each.
D. Contrast phishing with pharming and give a safe response that does not involve opening the suspect link.

## Apply (15 minutes)
E. A branch code must be two uppercase ASCII letters followed by three ASCII digits. Quantity must be an integer 1–25 inclusive, branch ID must exist in {'N','S'}, and code must not be blank. For ('Ab042',26,'E'), list failed rules. What additional check would compare the entry with a paper source?
F. Under the four-digit weights 1,3,1,3 rule, calculate the check digit for 2401 and show working. State why passing does not establish that the code was issued.
G. Append an even-parity bit on the right of 11001010. For the block ['10111','01000','11000','00011'], give failing rows and columns using one-based human numbering. State the assumption needed to identify a single noise-bit location.
H. A receiver gets bytes [200,60,10] and a supplied sum-modulo-256 checksum of 14. Show the comparison and explain the next step. What if the supplied value were 15?

## Transfer and reflection (10–20 minutes)
I. Propose four complementary controls for a clinic's networked appointments system. Link each control to a distinct purpose and give one residual risk. Cover both the system and its data.
J. Choose two lab functions. Record a normal, boundary and invalid test with expected/actual results. Explain a class of behaviour your examples do not prove. Keep starter and reference solutions separate.

## Feedback — release after attempts
A. Example: an intruder damages the club PC (system security); unauthorised sharing of members' contact details (privacy); a wrong fee is recorded (integrity). Accept other correctly explained distinctions.
B. Identity check versus permitted actions. A biometric offers convenient comparison with an enrolled template but may falsely reject/accept and needs privacy protection/fallback.
C. Firewall: traffic rules, not truth checking of all allowed content. Anti-spyware: detects covert information collection, not perfect detection. Encryption: confidentiality with sound key management, not correct input. Signature: origin/integrity tied to a trusted signing key, not secrecy or truth.
D. Deceptive communication versus redirection towards a false destination; independently navigate through a known official route, confirm with a known contact and report under policy.
E. Format, range, existence fail. Presence and length pass. Verification by visual source comparison or genuinely independent double entry checks copying.
F. 2+12+0+3=17, so digit 3; complete code 24013. Issuance needs an authoritative reference list, not a calculation.
G. Four ones, append 0 -> 110010100. Failing row 2 and column 3. A single-bit-error assumption is needed; do not silently correct arbitrary damage.
H. Sum 270; remainder 14; comparison matches, so continue normal processing/further checks, without claiming authenticity. With supplied 15, reject/flag and request retransmission under protocol.
I. Example: updated endpoint protection, restricted individual accounts, encryption with managed keys, tested protected backups. Link each to its mechanism; staff deception, insider misuse, source error and outages may remain. Other defensible layered combinations accepted.
J. Use specified interfaces in practicals.md and the reference suite. Good reflection distinguishes examples from exhaustive proof; do not simply say “all tests passed so secure”.
