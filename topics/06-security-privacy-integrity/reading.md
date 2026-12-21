# Topic 6 student reading

Original independent notes for Cambridge 9618 (2027–2029, version 3), sections 6.1 then 6.2. Main paper: Paper 1. Paper 3 is Advanced Theory; Paper 4 is the programming Practical. Follow the [official syllabus](https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf) for authoritative scope; this is not an endorsed textbook.

## 6.1 Data Security

### Three questions, not three interchangeable words
**Security** asks whether data and systems are protected from unauthorised use, damage and disruption. **Privacy** asks whether personal information is collected, used and shared appropriately. **Integrity** asks whether data remains accurate, complete and consistent with its intended meaning. A locked database can still contain a mistyped birth date. A company may securely store information it should never have collected. A perfectly accurate register can still be disclosed to someone without permission. Name the affected property and explain the consequence rather than labelling every incident simply unsafe.

A clinic uses computers for appointments. Protecting the appointment file alone is insufficient: if a workstation is compromised, a signed-in operator's permitted actions may be misused. Conversely, a well-maintained workstation cannot prevent an authorised employee from exporting too much information unless data permissions and procedures also exist. Security therefore needs both system-level and data-level controls, supported by physical measures such as locked rooms, screen locks and secure disposal. Availability matters: a protected file is not useful during an outage unless a tested recovery route exists.

### Identity, authority and evidence
An individual user account separates one person's activity from another's. Authentication checks a claimed identity; authorisation decides which actions that identity may perform. An attendance clerk may read a pupil's name but not edit medical notes. Use least privilege: grant only the rights needed for the role, review them when roles change, and remove obsolete accounts. Shared administrator accounts make accountability harder. A log can support investigation, but only if it is protected and reviewed.

A password is something known. Use long, unique credentials, a password manager where appropriate, and additional independent factors. A fingerprint is a biometric: a measurement of a physical characteristic compared with an enrolled template. Biometric systems can falsely accept or reject people; enrolment, accessibility, privacy and a secure fallback must be planned. A fingerprint is not an easily replaceable secret. No classroom activity here collects biometric data or real credentials.

A digital signature is generated using a signer's private signing key and checked using the corresponding public key. Successful verification supports origin and integrity, provided the key really belongs to the claimed signer and remains controlled by that signer. It does not hide the message and it does not make a false statement true. A scanned handwritten signature is merely an image, not this cryptographic process. This topic requires purposes and safe use, not building or analysing attacks on cryptography.

### Layer controls, explain their limits
A firewall applies traffic rules at a host or network boundary. It can restrict unwanted connections, but cannot by itself tell whether every permitted message is honest. Anti-virus tools detect or block known and suspicious malicious software; updates and careful installation matter, but detection is not a guarantee. Anti-spyware targets covert collection of information; products may combine both roles. Apply trusted software updates, avoid unnecessary privileged execution and use trusted installation sources. On a stand-alone PC, account separation, locking, updates, endpoint protection, protected storage and backups still matter; isolation does not remove risks from removable media or physical access. Networks add remote routes and more identities/devices to manage.

Encryption changes readable data into ciphertext using an algorithm and key. With properly managed keys and established implementations it protects confidentiality during storage or transfer. Decryption recovers the plaintext with the appropriate key. Encryption alone does not establish that an input was accurate, authorise every reader, or guarantee availability. Keep recovery keys protected and available to the authorised recovery process; losing the only key can make a legitimate backup unusable. Do not invent a cipher for a real application. Digital signatures and encryption serve different purposes even when both use cryptographic keys.

### Recognise threats without performing them
A virus is malicious code that attaches to a host file/program and spreads when infected hosts are used. Spyware covertly observes or collects information, potentially including sensitive entries. Unauthorised intruders may exploit poorly protected accounts or unpatched systems. These are threats, not recommended classroom experiments.

Phishing uses deceptive communication to induce a person to disclose information or perform an unsafe action. Pharming redirects a person towards a false destination, for example through compromised name-resolution settings, even when the person intended to visit the genuine service. Neither spelling nor visual polish proves authenticity. Do not follow a suspicious link to investigate it. Use an independently known official route, contact the organisation through a known channel, and report the message under local policy. Trusted updates, protection of network settings and attention to browser warnings help reduce redirection risks. A padlock means a protected connection to the displayed destination, not proof the organisation is honest.

Worked response: a staff member receives an urgent account-reset message. A firewall alone is not a sufficient response because the message may arrive over an allowed service. Staff training plus independent checking reduces deception risk; stronger authentication reduces the consequences of a stolen password; restricted access rights reduce the data exposed by one account. Each layer has a different job. Never promise complete prevention.

## 6.2 Data Integrity

### Validation is a rule; verification is a comparison
Validation checks whether an input meets specified rules before acceptance. Verification checks whether a copy matches its source or another independently entered copy. Neither guarantees the real-world source is correct. If a form says a person's age is 41 but the person is actually 42, two careful entries of 41 match and a 0–120 range accepts 41. The data is still inaccurate.

| Validation check | Local rule | Example and limitation |
|---|---|---|
| Range | Between two endpoints, inclusive here | Appointment duration 10–90 minutes; 10 accepted, 9 rejected. An incorrect 30 still passes. |
| Limit | One boundary | Quantity no more than 25; does not alone reject negative values. Combine a lower bound when needed. |
| Length | Specified number of characters | Member code exactly 5 characters; ABCDE passes length but may fail format. |
| Format | Required structure/character classes | Two uppercase ASCII letters then three ASCII digits, such as AB042. This does not establish membership. |
| Presence | Required value supplied | Reject an empty or whitespace-only surname; it does not check spelling. |
| Existence | Value appears in an allowed reference set | Branch ID must exist in the current branch table; an existing but wrong branch may pass. |
| Check digit | An extra digit agrees with a specified calculation | Detect some transcription errors, not all errors and not authenticity. |

Specify boundaries and conventions. A length check is not automatically a numeric test. Existence means membership in an actual reference set, not merely non-empty input. A limit check can be upper or lower; our examples explicitly use an upper limit. User-facing rejection messages should explain the rule without disclosing sensitive reference data.

### A fully specified original check-digit example
This is a classroom decimal scheme, not a standard identifier. Payload: four ASCII digits. Weights from left to right: 1, 3, 1, 3. Multiply corresponding digits, sum them, then choose a final digit that makes the total a multiple of 10. For 3142, the sum is 3 + 3 + 4 + 6 = 16, so the check digit is 4. The complete code is 31424. On entry recompute from the first four digits and compare with the fifth. Reject wrong length and non-digits first. A matching digit does not prove the identifier was issued: an existence check addresses that separate question. This is an accidental-error check, not a security or cryptographic mechanism.

### Verification during entry
A visual check compares entered data against its source, ideally field by field with a deliberate sequence rather than a quick glance. Double entry compares two independently made entries and flags a mismatch for investigation against the source. Copying and pasting the first entry into the second destroys that independence. Matching entries can repeat the same misunderstanding or source error. Use synthetic records during practice and keep personal information out of screenshots.

### Verification during transfer: byte parity
The sender adds a parity bit to each data group. Under even parity, the total number of 1 bits including that bit is even; under odd parity it is odd. Our diagrams place the parity bit at the right and use four data bits for readability; the same reasoning applies to an eight-bit byte plus its parity bit.

For data 1011 there are three 1s, so an even-parity bit is 1: transmit 10111. A receiver finding an odd count reports an error; it cannot know which single bit was wrong from byte parity alone. A passing check is evidence of agreement with a rule, not proof of a faithful transfer. Explain this limitation for ordinary transmission noise, not as a security test.

### Block parity: trace rows and columns
Two-dimensional parity adds a parity bit to each data row and a parity row for the columns. Use even parity and include the corner bit so the bottom row also has even parity. Our original data block is:

    Data      row parity
    1 0 1 1 | 1
    0 1 1 0 | 0
    1 1 0 0 | 0
    --------+--
    0 0 0 1 | 1   column parity and corner

Check the sums: the third data column is 1,1,0, so its bottom bit is 0. If ordinary transmission noise changes the bit in data row 2, column 3, row 2 and column 3 fail. Under a stated single-bit-error assumption their intersection identifies the location; retransmission is often preferable to silently assuming a correction. Several errors can make localisation ambiguous. Block parity is not a cryptographic integrity or authentication service. No adversarial manipulation is part of this course activity.

### Checksums
A checksum summarises a group using a defined calculation. For our teaching example, add the byte values and take the remainder after division by 256. For [100, 90, 80], the sum is 270 and the checksum is 14. Send the data and checksum; the receiver recomputes and compares. A mismatch prompts a request to retransmit or other error-handling policy. Matching results do not guarantee that every byte is correct. Real protocols specify their own calculations; do not assume all checksums use ours. These simple checks address accidental corruption, not a malicious sender or unauthorised modification. Use established authenticated protocols for real security.

### Bring the distinctions together
For a stock import: validate item-code format, check its existence in the catalogue, validate quantity bounds, verify the operator's entry against the signed source, and check transfer errors using the protocol's mechanism. Permissions control who may import; encryption protects confidential transport; audit records and tested backups support accountability and recovery. An import can pass every syntactic check while containing a plausible but false quantity. Investigate sources and business processes as well as code.

## Retrieval and worked answers
1. Can encryption replace access rights? No. Encryption protects readability without a key; rights decide permitted actions, including after decryption.
2. Why can 31424 pass a check-digit calculation without being an issued code? Calculation tests internal consistency; only the authoritative reference list establishes issuance.
3. Is comparing two identical entries validation? It is verification by double entry; separate rules still validate each input.
4. What should follow a failed transfer checksum? Do not accept silently; flag/reject and request retransmission under the protocol.

Continue with [practicals](practicals.md) and the [formative quiz](quiz.md). Teacher answers and assessment marking guidance are separate: the whole public repository is not a secure examination distribution channel.
