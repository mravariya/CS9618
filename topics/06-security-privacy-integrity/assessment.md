# Topic 6 original summative practice — 40 marks

Cambridge 9618-style independent practice, not an official paper or grade predictor. Sections 6.1 then 6.2, Paper 1 focus. Suggested time: 50 minutes. Answer every question; show calculation working. No calculator needed. All scenarios and wording are original. Teacher marking guidance is a separate public file and must not be bundled in a closed student handout.

## 6.1 Data Security — 16 marks
### 1. A community clinic (6 marks)
The clinic stores accurate appointment records. An unauthorised person views them. Later, an authorised clerk enters an incorrect appointment date. The clinic also learns that a workstation is no longer receiving software updates.
a. Explain the distinction between security, privacy and integrity using this scenario. [3]
b. Explain why protecting the stored file is not sufficient protection for the whole system. Include a suitable system control and a data-level control, explaining each purpose. [3]

### 2. Staff access (6 marks)
a. Distinguish authentication from authorisation for a receptionist who may view appointments but not change clinical notes. [2]
b. Explain one advantage of individual user accounts and one limitation/tradeoff of biometric authentication. [2]
c. Explain what a verified digital signature can support, and why it does not make an unencrypted appointment message confidential. [2]

### 3. A suspicious reminder (4 marks)
An employee receives an urgent message asking them to visit a supplied link and enter their credentials.
a. Explain why this is a phishing risk, and distinguish it from pharming. [2]
b. Recommend two complementary defensive measures for the clinic and explain how each reduces an applicable risk. Choose from safe staff procedures, firewall, anti-virus or anti-spyware measures; identify the mechanism rather than only naming a product. [2]

## 6.2 Data Integrity — 24 marks
### 4. Importing bookings (6 marks)
An import uses codes consisting of two uppercase ASCII letters followed by three ASCII digits. The quantity must be an integer from 1 to 25 inclusive. A branch ID must occur in the current branch table. All fields are required.
a. Name and apply a format check to code Ab042. [1]
b. State the result of a range check for quantities 1, 25 and 26. [1]
c. Distinguish presence from existence using the branch ID. [2]
d. Explain why a five-character length check is insufficient to validate code format, and why an upper-limit check alone is insufficient to validate quantity. [2]

### 5. Check digit (4 marks)
A local teaching identifier has a four-digit payload with weights 1,3,1,3 from left to right. Its final check digit makes the weighted total plus that digit divisible by 10.
a. Calculate the check digit for payload 2401, showing working. [3]
b. State why a correct check digit does not establish that the identifier was issued. [1]

### 6. Entry verification (4 marks)
a. Describe a visual check against a paper source and double entry for an appointment code. [2]
b. Explain why copying the first entry into the second box is unsuitable double entry, and why even genuinely independent matching entries cannot guarantee a correct source. [2]

### 7. Transfer checks (6 marks)
a. Append an even-parity bit on the right of data 11001010 and explain the choice. [2]
b. An even-parity block has failing data row 2 and column 3. Under a single-bit-error assumption, state the location indicated and one reason not to make an unconditional correction on arbitrary damaged data. [2]
c. A receiver gets byte values [200,60,10] with a supplied sum-modulo-256 checksum 15. Calculate the checksum and state an appropriate response. [2]

### 8. Synthesis (4 marks)
A clinic manager claims: “If we encrypt each transfer and all validation checks pass, every appointment must be correct and safely managed.” Explain two distinct limitations of that claim and recommend a relevant additional safeguard for each. [4]

End of student paper. Main paper total: 16 + 24 = 40.
