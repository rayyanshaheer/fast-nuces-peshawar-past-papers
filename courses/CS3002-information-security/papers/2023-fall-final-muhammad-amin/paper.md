# 2023-fall

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:**  
**Program:** BS (CS)  
**Semester:** Fall 2023  
**Time Allowed:** 3:00 hour  
**Course:** Information Security  
**Examination:** Final  
**Total Marks:** 50 Weightage: 50  
**Date:** December __, 2023  
**Instructor:** Muhammad Amin  

---

**NOTE:** Attempt all questions. All questions carry equal marks

---

**Q.1** Your colleague wants to use a secure one-way hash function h in order to store h(password) as password-verification information in a user database for which confidentiality might become compromised. For h, he suggests using an existing CBC-MAC routine based on AES with all bits of the initial vector and the 128-bit AES key set to zero. Is this construct a suitable one-way hash function for this application? Explain why. In this context tell What does it mean for a hash function to be collision-resistant, and to be preimage-resistant? [CLO1]

---

**Q.2** Suppose Alice wants her friends to encrypt email messages before sending them to her. Computers represent text as long numbers (01 for "A", 02 for "B" and so on), so an email message is just a very big number. The RSA Encryption Scheme is often used to encrypt and then decrypt electronic communications. Callie wants to send the message M = 13 to Alice. Using Alice’s public and private keys, calculate the ciphertext C, and the value for R when Alice recovers the message (RSA computations are required), where d = 7, e = 3, p = 11 and q = 3. [CLO4]

---

**Q.3** Kerberos involves three two-message exchanges, one between the client and the Key Distribution Center (KDC), one between the client and the Ticket Granting Service (TGS), and one between the client and the server (S) chosen by the client. In Kerberos v4, the initial communication between the client C and the KDC D goes like this:

1. C sends a ticket request containing C’s name and a TGS’s name T.  
2. The KDC checks that both C and T are known to the system.  
3. The KDC creates a ticket containing C’s and T’s names, C’s network address, the current time, the lifetime of the ticket, and a session key KCT. This ticket is encrypted with T’s secret key KDT known to both the key-distribution center D and the ticket-granting service T.  
4. The reply to C consists of the ticket just described, T’s name, the current time, the lifetime of the ticket, and the session key, all encrypted with C’s secret key KC. To keep messages that are intended for one purpose from being mistakenly used for another, the plaintext of the encrypted reply contains a constant string “krbtgt” identifying this as a ticket-granting ticket.  
5. The client decrypts the reply and saves the ticket for use.

a. Explain briefly, in general terms, the purpose of the each of the three exchanges (between the client and KDC, client and TGS, and client and S).  

b. Explain briefly, in general terms, the purpose of the each of the three exchanges (between the client and KDC, client and TGS, and client and S). [CLO3]

---

Paper Name: Information Security

<!-- page 2 -->

Q4. What is birthday paradox? Give an example and compare it in terms of MD5 and SHA-1. [CLO3]

Q5 a. As a “security analyst”, on a mission deep inside an enemy installation, you have gained brief temporary access to a secret chip, which contains a hardware implementation of the DES encryption algorithm, along with a single secret key. You connect the chip to your bullet-proof laptop and quickly manage to encrypt a few thousand 64-bit plaintext blocks of your choice, and record the resulting 64-bit ciphertext blocks. You are unable to directly read out the DES key K used in the chip to perform these encryptions and you will not be able to leave the site without knowing K. But you know that all S-boxes in the last DES round are supplied in this chip via a separate power-supply pin. When you create a short-circuit on that pin, the encryption progresses as normal, except that the output of all S-boxes in the last round changes to zero. Explain briefly the role of an S-box and the structure of a single round in DES particularly in the scenario discussed. [CLO2]

b. Generate S-DES keys (k1 and k2) using the following information:
Key = 1 0 1 0 0 0 0 1 0

P10 Permutation is: (k3, k5, k2, k7, k4, k10, k1, k9, k8, k6)

P8 permutation is: (k6, k3, k7, k4, k8, k5, k10, k9)  (CLO1)


![S-DES key generation diagram showing 10-bit key input, P10, LS1, P8, LS2, and outputs K1 and K2](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[10 bit key] -->|10| B[P10]
    B -->|5| C[LS1]
    B -->|5| D[LS1]
    C -->|5| E[P8]
    D -->|5| E
    E -->|8| F[K1]
    C -->|5| G[LS2]
    D -->|5| H[LS2]
    G -->|5| I[P8]
    H -->|5| I
    I -->|8| J[K2]
```

- The diagram represents the key generation process in S-DES (Simplified Data Encryption Standard).
- Input is a 10-bit key, processed through P10 permutation, then split into two 5-bit halves.
- Each half undergoes a left shift (LS1), then combined via P8 permutation to produce K1.
- The shifted halves undergo another left shift (LS2), then combined via P8 to produce K2.
- All connections are directed with bit-width labels (e.g., 5, 8, 10) indicating the number of bits transferred.

</details>


Paper Name: Information Security
