# 2026-dr-muhammad-amin-ms-sanaa-jeehan

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Information Security  
**(CS3002)**  

**Sessional-II Exam**  
Total Time (Hrs): 1  
Total Marks: 45  
Total Questions: 4  

Date: October 30th, 2026  
Course Instructor(s)  
Dr. Muhammad Amin, Ms. Sanaa Jeehan  

---


Do not write below this line.  
Attempt all the questions.  

---

## CLO 1: To acquire an understanding of network security and its changing character.

### 1. A student proposes RSA parameters: $p = 13$, $q = 19$, $e = 12$.  
a. Determine the public and private keys generated using these parameters. Show all necessary mathematical calculations.  

b. Evaluate the suitability of the proposed parameters. If any modification is necessary, justify it mathematically and determine the resulting key pair.  
[Time: 12 Mins, Marks: 5 + 5]

### 2. Alice and Bob agree on $p = 23$ and $g = 5$. Alice selects private key $a = 6$; Bob selects $b = 7$. Eve intercepts their communication and selects $e_1 = 3$ and $e_2 = 4$. Eve sends $g^{e_1} \bmod p$ to Bob pretending it came from Alice, and $g^{e_2} \bmod p$ to Alice pretending it came from Bob.  
a. Calculate Alice’s and Bob’s original public keys.  

b. Calculate the legitimate shared secret without Eve.  

c. Calculate the two shared secrets established in the presence of Eve.  

d. Explain why the attack succeeds even though Eve does not know Alice’s or Bob’s private keys.  
[Time: 15 Mins, Marks: 4 + 3 + 4 + 4]

### 3. Alice generates two DSA signatures for different messages but mistakenly reuses the same nonce $k$. The signatures are $(r, s_1)$ and $(r, s_2)$, and message hashes are $h_1$ and $h_2$. DSA signing uses $s = k^{-1}(h + xr) \bmod q$.  
a. Explain why $r$ is identical in both signatures.  

b. Derive an expression for recovering nonce $k$ using the two signatures.  

c. Explain how knowledge of $k$ can expose Alice’s private key.  
[Time: 8 Mins, Marks: 2 + 4 + 4]

---

## CLO 2: To understand how network security is conceptualized and carried out.

Fall 2026  
Department of Computer Science
