# 2016

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS-CS  
**Semester:** SPRING - 2016  
**Time Allowed:** 1:00 hour  
**Course:** Network Security  

**Examination:** Sessional - II  
**Total Marks:** 30  
**Weightage:** 15  
**Date:** 01-04-2016  
**Instructor:** M. Tchseen  

---

**NOTE:** Attempt all questions.

---

## Q1.

a. For RSA algorithm consider $ p = 23 $, $ q = 13 $ and $ M = 65 $. Calculate cipher text ($ C $) by encrypting through public key and generate plain text ($ M $) by deciphering through private key.  
(6)

b. Perform Mix-Column operation with the following data to calculate mentioned two items.

$$
\begin{bmatrix}
02 & 03 & 01 & 01 \\
01 & 02 & 03 & 01 \\
01 & 01 & 02 & 03 \\
03 & 01 & 01 & 02
\end{bmatrix}
\times
\begin{bmatrix}
\text{ae} \\
\text{e1} \\
\text{d6} \\
\text{b8}
\end{bmatrix}
=
\begin{bmatrix}
? \\
? \\
? \\
?
\end{bmatrix}
$$

(4)

---

## Q2. Do as directed.

a. Explain with the help of diagrams the main differences between Cipher Block Chaining and Cipher Feed Back modes.  
(5)

b. Comment which mode is better (CBC or CFB) under what circumstances.  
(2)

c. What is the main disadvantage of using the Electronic Code Book mode.  
(2)

d. Give one main disadvantage of using the public key cryptography for data confidentiality.  
(1)

---

## Q3.

a. Diffie Helman algorithm is vulnerable to man in the middle attack. What measures you will suggest to avoid this vulnerability. Justify your answer with the help of proper diagram.  
(6)

b. Considering the following system identify the security requirements that this system lacks.


![Diagram showing message M, hash H, key K, encryption/decryption blocks, and comparison step](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    M[M] --> H1((H))
    M --> H2((H))
    H1 --> H3((H))
    H2 --> H3
    H3 --> E[⊕]
    E --> H4((H))
    H4 --> D[⊕]
    H4 --> C[Compare]
    D --> C
    H4 --> K[K]
    K --> D
    K --> H3
```

- The diagram represents a cryptographic authentication or message integrity scheme.
- `M` is the message, `H` denotes hash functions, `⊕` represents XOR operations (or encryption/decryption with key `K`), and `Compare` checks for equality.
- The key `K` is used in both encryption (before transmission) and decryption (at the receiver) steps.
- The structure suggests a MAC (Message Authentication Code) or similar integrity check mechanism.

</details>


(4)
