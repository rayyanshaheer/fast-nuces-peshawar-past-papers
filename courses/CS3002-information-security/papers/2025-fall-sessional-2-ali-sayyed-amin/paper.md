# 2025-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Information Security  
**(CS3002)**  

Date: November 6th, 2025  
Course Instructor(s)  
Dr. Ali Sayyed, Dr. M Amin  

**Sessional-II Exam**  
Total Time (Hrs): 1  
Total Marks: 40  
Total Questions: 3  


Do not write below this line.  

Attempt all the questions.  

---

## CLO 2 Discuss legal, ethical, and professional issues in information security  

**Q1:** You (A) and another user (B) have agreed to use the public values $q = 11$ and $a = 2$. You just received a message from B containing his public value, $Y_b = 9$. You choose a private value $X_a = 8$.  

(a) What public value will you send to B? Show calculations.  

(b) What secret will you share with B? Show calculations.  

(c) Show the steps a user takes to determine B’s private value  

---

## CLO 2 Discuss legal, ethical, and professional issues in information security  

**Q2:** Consider the key distribution protocol illustrated in Figure 3.  


![Key distribution protocol diagram with labeled steps (1) to (5), Initiator A, Responder B, Key Distribution Center (KDC), and four black boxes labeled (a), (b), (c), (d) in the message flows](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Initiator A] -->| (1) ID_A || ID_B || N_1 | KDC[Key Distribution Center (KDC)]
    KDC -->| (2) E_{K_{A}}[ID_A || ID_B || N_1] || E_{K_{B}}[K_s || ID_A] | A
    A -->| (3) E_{K_{B}}[K_s || ID_A] | B[Responder B]
    B -->| (4) E_{K_s}[N_2] | A
    A -->| (5) E_{K_s}[N_2 - 1] | B

    subgraph Key distribution steps
        A -->| (1) | KDC
        KDC -->| (2) | A
        A -->| (3) | B
    end

    subgraph Authentication steps
        B -->| (4) | A
        A -->| (5) | B
    end

    style KDC fill:#f9f,stroke:#333,stroke-width:2px
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#f9f,stroke:#333,stroke-width:2px
```

- Black boxes (a), (b), (c), (d) are visually present in the diagram as placeholders for encrypted message components; (a) and (b) are within message (2), (c) is within message (3), and (d) is within message (5).
- The diagram illustrates a 5-step key distribution and authentication protocol using a Key Distribution Center (KDC), with messages encrypted using session keys or long-term keys.
- Message (2) is split into two encrypted parts: (a) encrypted with K_A, and (b) encrypted with K_B.

</details>
  

There are four missing values (black boxes labelled (a), (b), (c) and (d)) in the figure. What are the missing values?  

---

Fall 2025  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

(e) What are the keys known by KDC before the protocol starts?  
(f) What are the keys known by B after the protocol finishes?  
Assume there are 200 users in a network using the key distribution protocol of Figure 3.  

(g) Define the role of Nonce (N) in the above scheme. What can it deter and what can it guarantee?  

CLO 1 Apply various security and risk management tools for achieving information security and privacy  

Q3. How does Linear Congruential Generator (LCG) work? Give an example where it fails.  
[10 Marks]
