# 2026-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Information Security  
**(CS3002)**  

Date: September 21, 2026  
Course Instructor(s)  
Dr. Muhammad Amin, Ms. Sanaa Jeehan  

Sessional-I Exam  
Total Time (Hrs): 1  
Total Marks: 30  
Total Questions: 2  


Do not write below this line.  

Attempt all the questions.  

**CLO 1 To acquire an understanding of network security and its changing character.**  

**Q2:**  
[10 Marks]  
a) An attacker has obtained approximately 85% of the bits of a 128-bit AES key, while the remaining key bits are unknown. Discuss whether this partial knowledge allows the attacker to recover a corresponding portion of the plaintext. Support your reasoning by explaining how the AES key expansion propagates the original key into the round keys and how these round keys are used during AES encryption. [5]  

b) Assume an extended Caesar cipher that uses an input alphabet of 36 characters: the 26 lowercase English letters, followed by the 10 digits (0 to 9). The general Caesar cipher takes a plaintext letter $p$ and a key $k$ as input and produces a ciphertext letter $C$ as output. Give the decryption equation for this extended cipher. Declare and define each variable you use. [5]  

c) What is Blum Blum Shub? [bonus]  

**CLO 1 To acquire an understanding of network security and its changing character.**  

**Q2.** Consider the following 16-bit plaintext and 16-bit key for S-AES:  
[20 Marks]  
16-bit Plaintext, P: 1101 0111 0010 1000  
16-bit Key, K: 0100 1010 1111 0100  

a) Perform Key Expansion to generate the round keys.  
b) Encrypt the plaintext using S-AES. Show the steps for:  

- AddRoundKey  
- SubNibble  
- ShiftRows  
- MixColumns  
c) Give the final ciphertext. Show complete calculations for each step for full marks. Use the following S-AES S-box for substitution:  

Fall 2026  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

| nibble | S-box(nibble) | nibble | S-box(nibble) |
|--------|---------------|--------|---------------|
| 0000   | 1001          | 1000   | 0110          |
| 0001   | 0100          | 1001   | 0010          |
| 0010   | 1010          | 1010   | 0000          |
| 0011   | 1011          | 1011   | 0011          |
| 0100   | 1101          | 1100   | 1100          |
| 0101   | 0001          | 1101   | 1110          |
| 0110   | 1000          | 1110   | 1111          |
| 0111   | 0101          | 1111   | 0111          |

Use the standard S-AES MixColumns matrix:  
[[1 4]  
 [4 1]]  

RCON1: 10000000  
RCON2: 00110000  
modulo irreducible polynomial:  
m(x) = x⁴ + x + 1  

Fall 2026  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

4. A company uses a cryptographic hash function that generates a 64-bit message digest. Before signing a document, the company computes its hash and digitally signs the resulting digest. An attacker prepares two documents:  
- Document A: An authorization to transfer Rs.10,000.  
- Document B: An authorization to transfer Rs.1,000,000.  
The attacker wants the company to sign Document A but later present Document B with the same digital signature.  

a. A security analyst claims that because the hash function is collision-resistant, two different documents cannot produce the same hash. Evaluate this claim mathematically.  

b. Assuming the hash function behaves like an ideal 64-bit hash function, estimate the number of hash computations required to find a collision using a birthday attack. Explain why the effort is significantly less than $2^{64}$.  

c. Suppose the attacker successfully constructs two documents with identical hash values. Explain how the attacker could exploit this situation to obtain a valid digital signature on Document B without the company’s private key.  

d. Would increasing the hash output from 64 bits to 256 bits eliminate the mathematical possibility of collisions? Justify your answer.  

[Time: 8 Mins, Marks: 2 + 3 + 3 + 2]  

Fall 2026  
Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Information Security  
**(CS3002)**  

**Date:** October 30th, 2026  
**Course Instructor(s):** Dr. Muhammad Amin, Ms. Sanaa Jeehan  

## Sessional-II Exam  
**Total Time (Hrs):** 1  
**Total Marks:** 45  
**Total Questions:** 4  

---


---

*Do not write below this line.*  
**Attempt all the questions.**

---

## CLO 1: To acquire an understanding of network security and its changing character.

### 1. A student proposes RSA parameters: $p = 13$, $q = 19$, $e = 12$.  
a. Determine the public and private keys generated using these parameters. Show all necessary mathematical calculations.  

b. Evaluate the suitability of the proposed parameters. If any modification is necessary, justify it mathematically and determine the resulting key pair.  
[Time: 12 Mins, Marks: 5 + 5]

---

### 2. Alice and Bob agree on $p = 23$ and $g = 5$. Alice selects private key $a = 6$; Bob selects $b = 7$. Eve intercepts their communication and selects $e_1 = 3$ and $e_2 = 4$. Eve sends $g^{e_1} \mod p$ to Bob pretending it came from Alice, and $g^{e_2} \mod p$ to Alice pretending it came from Bob.  
a. Calculate Alice’s and Bob’s original public keys.  

b. Calculate the legitimate shared secret without Eve.  

c. Calculate the two shared secrets established in the presence of Eve.  

d. Explain why the attack succeeds even though Eve does not know Alice’s or Bob’s private keys.  
[Time: 15 Mins, Marks: 4 + 3 + 4 + 4]

---

### 3. Alice generates two DSA signatures for different messages but mistakenly reuses the same nonce $k$. The signatures are $(r, s_1)$ and $(r, s_2)$, and message hashes are $h_1$ and $h_2$. DSA signing uses $s = k^{-1}(h + xr) \mod q$.  
a. Explain why $r$ is identical in both signatures.  

b. Derive an expression for recovering nonce $k$ using the two signatures.  

c. Explain how knowledge of $k$ can expose Alice’s private key.  
[Time: 8 Mins, Marks: 2 + 4 + 4]

---

## CLO 2: To understand how network security is conceptualized and carried out.

---

Fall 2026  
Department of Computer Science
