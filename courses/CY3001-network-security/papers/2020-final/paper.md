# 2020-final

# National University  
of Computer & Emerging Sciences Peshawar Campus  

---

**Program:** BS(CS)  
**Semester:** Spring-2020  
**Time Allowed:** 03 hours  
**Course:** CS411 – Network Security  

**Examination:** Final  
**Total Marks:** 75  
**Weightage:** 55  
**Date:** 25/06/2020  
**Instructor Name:** Waqas Ali  

---

**NOTE:** Attempt all questions.

## Instructions
- Think about the question before answering.
- Your answer should be clear and to the point. If you are going to name an attack or a scheme be sure to state how it would be applied to the scenario mentioned in the question.

---

### 1. Consider the following ciphertext:  
`fnfruulaxbbcqnakrmpnfqwnwflxvncxrc`  

The ciphertext has been generated using the Caesar Cipher and the key is unknown. Perform Brute-force cryptanalysis on the ciphertext to retrieve the plaintext as well as the key. Show each step of the process.  
**(8)**

---

### 2. Consider the following figure:  

![Symmetric encryption scheme with Source A, Destination B, encryption (E) and decryption (D) blocks, key K, and message M. The diagram shows M → E → E(K,M) → D → M, with key K shared between E and D.](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[M] --> B(E)
    K1[K] --> B
    B --> C[E(K, M)]
    C --> D(D)
    K2[K] --> D
    D --> E[M]
```

- Source A contains the message M and encryption block E, which uses key K to produce ciphertext E(K, M).
- Destination B contains decryption block D, which uses the same key K to recover the original message M.
- The gray rectangle represents the transmitted ciphertext E(K, M) over the communication channel.

</details>
  

The scheme shown uses symmetric encryption to encrypt the message $M$ using a key $K$. Comment on how confidentiality and message authentication (if present) are achieved in the scheme given in Figure 1. What are the weaknesses in terms of confidentiality and message authentication (if present) in the scheme and how would you get rid of those weaknesses? (Note: If you are going to name an attack also mention how the attack would be carried out. Your answer should be clear.)  
**(7)**

---

### 3. Consider the following two schemes at the sender’s end in a two way communication:  
**(8 + 7 = 15)**

#### Scheme 1:  
$$
y = E(K_1, [M || H(K_2 || M)])
$$  
where $M$ is the message to be sent, $K_1$ is the key used in the symmetric encryption function $E$, $H$ is a hash function, $||$ is used for concatenation and $K_2$ is a secret key shared by the sender and receiver.

#### Scheme 2:  
$$
y = E_s(K, [M || E_2(PR_s, H(M))])
$$  
*(Note: The expression for Scheme 2 is partially cut off in the image. The visible portion is as above.)*

<!-- page 2 -->

---

**Scheme 2:**

$$  
y = E_1(K, [M || E_2(PR_B, H(M))])  
$$

where $K$ is the key used in the symmetric encryption function $E_1$, $PR_i$ is the sender’s private key, $H$ is a hash function, $M$ is the message and $||$ is used for concatenation.

a. Give a step by step process of what the receiver does after receiving $y$ (separately for scheme 1 and scheme 2).

b. State whether the security services: Confidentiality, non-repudiation and integrity are present in the two schemes given in this question. Also state how they are implemented in each of the schemes.

---

4. Consider the following set of exchanges (in order) among two parties A and B:  
(7 + 3 + 10 = 20)

| Exchange # | Sender | Receiver | Contents |
|------------|--------|----------|----------|
| 1          | A      | B        | $a^{x_A} \bmod q$ |
| 2          | B      | A        | $(a^{x_B} \bmod q) || E(K, E_{sign}(PR_B, a^{x_B} \bmod q || a^{x_A} \bmod q)))$ |
| 3          | A      | B        | $E(K, E_{sign}(PR_A, [a^{x_A} \bmod q || a^{x_B} \bmod q]))$ |

Assume that the sender and receiver have agreed on a $(a, q)$ for the Diffie-Hellman key exchange. Each user has his/her public, private key pair for digital signatures. Both parties have agreed on a block cipher $E$ for encryption using the key $K$. $E_{sign}$ denotes the digital signature operation for user A and B while $PR_A$ and $PR_B$ are private keys of user A and B respectively.

a. Describe (in detail) the actions of each party at the receipt of each exchange (message). Also state the beliefs of each party at that stage.

b. Are both parties successfully authenticated at the end of all 3 exchanges? If so, then state how? If not, then state why?

c. Is the scheme vulnerable to a Man-in-the-Middle Attack? If so, then describe how would an attacker Darth attack (mention each step with each exchange). If not, then state how this scheme manages to do so.

---

5. Alice and Bob decides to use a block cipher (say DES) for encryption. They need to select a mode of operation for their communication. Consider the following modes:  
(8)

**Cipher Block Chaining Mode:** Consider an $n$ block ciphertext $C_1, C_2, ..., C_n$ is generated from plaintext blocks $P_1, P_2, ..., P_n$ using,

$$
C_j = E(K, [C_{j-1} \oplus P_j])
$$

where $C_0 = IV$.


---

**Counter Mode:** Consider an $n$ block ciphertext $C_1, C_2, ..., C_n$ is generated from plaintext blocks $P_1, P_2, ..., P_n$ and a sequence of counters $T_1, T_2, ..., T_n$ using,

$$
C_j = P_j \oplus E(K, T_j)
$$

<!-- page 3 -->

blocks $P_1, P_2, \ldots, P_n$ using,

$$  
C_j = E(K, [C_{j-1} \oplus P_j])  
$$

where $C_0 = IV$.


---

**Counter Mode**: Consider an $n$ block ciphertext $C_1, C_2, \ldots, C_n$ generated from plaintext blocks $P_1, P_2, \ldots, P_n$ and a sequence of counters $T_1, T_2, \ldots, T_n$ using,

$$  
C_j = P_j \oplus E(K, T_j)  
$$

Consider a scenario where an adversary can intercept and change messages exchanged between the two parties. In some messages sent by Alice the last block contains a secret key which is randomly generated. State whether in each of the modes mentioned above how the adversary can change the last block of the message without Bob (the receiver) knowing that it was changed?

---

6. The straightforward use of public-key encryption does not provide authentication, it only provides confidentiality.

a. What does the above sentence mean? Show diagrammatically.  

b. In order to include authentication what does one have to do? Explain with the help of a diagram.

---

7. Consider the following figure:

[[FIGURE: 160,490,840,630 | Figure 2 showing Initiator A and Responder B with four labeled arrows: (1) $E(PU_B, [N_1 || ID_A])$, (2) $E(PU_A, [N_1 || N_2])$, (3) $E(PU_B, N_2)$, (4) $E(PU_A, E(PR_B, K_s))$]]

Figure 2

Show how the scheme for public-key distribution of secret keys shown in Figure 2 achieves both confidentiality and authentication. (Hint: You can use the equations in Figure 2 to aid your justification).

---

8. Consider a scenario where Bob receives a message. The message has Alice’s digital signature attached to it but Alice refuses that she sent the message. In order to avoid such kind of situation the third party instructs all the communicating parties to include timestamps with the messages exchanged for any future communication. The communicating parties are also to notify the third party if their key is stolen/compromised (also stating when it was stolen/compromised). What issues do you think will arise by the use of timestamps? Justify your answers by providing proper arguments.

---

The End
