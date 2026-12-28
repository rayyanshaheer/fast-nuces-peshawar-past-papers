# final

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** FALL – 2019  
**Time Allowed:** 3 hours  
**Course:** Introduction to Bioinformatics (CS 460)  
**Examination:** FINAL  
**Total Marks:** 100 Weightage: 60  
**Date:** 11th December, 2019  
**Instructor:** Dr. Hafeez ur Rehman  

---

**NOTE:** Attempt all questions and be precise in your answers.  
Don't write ANYTHING on the question paper except the information asked above.

---

## Question # 01:  
[Marks: 5+15]

**A.** What is central dogma of molecular biology? Also explain its processes by highlighting the roles of Polymerase, Ribosome, mRNA, rRNA, and tRNA.

**B.** Let us consider a perceptron that we want to train for the NOR function. Initialize the weights of the perceptron with values (0, 0, 0). You have to train the perceptron to learn the NOR function. Give values of all the weight updates (including the $\Delta W_i$'s) of the perceptron learning algorithm during training iterations, until the weight vector converges to the optimum values. Assume learning rate $\eta = 0.1$, and incremental weight updates.

---

## Question # 02:  
Suppose you want to model the behavior of the following Gene Regulatory Network using Boolean networks. Now, answer the following:  

[Marks: 5 x 4]

1. Identify and write Boolean functions.
2. Identify all possible biological constraints.
3. Write initial probe state (must be a valid state).
4. Write at least 3 states (depicting system progression) from initial probe by satisfying all constraints.
5. Write Attractor State of the system.


![Gene Regulatory Network diagram with nodes G1, G2, G3, miRNA₁, mRNA₂, mRNA₃ and directed edges](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    G1 --> miRNA1
    G2 --> mRNA2
    G3 --> mRNA3
    miRNA1 -- inhibition --> mRNA2
    mRNA2 --> G3
```

- Nodes: G1, G2, G3 (circles), miRNA1 (diamond), mRNA2, mRNA3 (rectangles)
- Directed edges: G1 → miRNA1, G2 → mRNA2, G3 → mRNA3, miRNA1 inhibits mRNA2 (barbed arrow), mRNA2 → G3
- Inhibition is represented by a barbed arrow from miRNA1 to mRNA2, indicating repression.

</details>


---

## Question # 03:  
[Marks: 5+10+10]

**A.** Write recurrence relations of the following DP algorithms:

I. Needleman-Wunsch global alignment algorithm.  
II. Smith-Waterman local alignment algorithm.

**B.** Consider the following two sequences X and Y:  
X = V Y T A P  
Y = T A P W S

---

Introduction to Bioinformatics (CS 460)

<!-- page 2 -->

and scoring function:  
match = +10; mismatch = -5; indel = -1  

1. Suppose you want to find the **worst** optimal alignment (i.e., an alignment that has the least score). In addition, indels at the start of the alignments are given **double penalty**. Modify the Needleman-Wunsch algorithm to find the worst optimal global alignment(s) of the above sequences.  

2. Use Ends Gap Free Alignment algorithm to find the **best** optimal alignment(s) of the above sequences.  

Note: For both parts above, I expect in your answers:  
i) Filled Matrices;  
ii) Traceback; and  
iii) Final alignment(s).  

---

**Question # 04**  

[Marks: 10 + 10]  

**A.** Let the relative mutability and effective frequencies (same as the compositional frequencies) of 5 amino acids (namely K, L, M, N, O) are given by the following table. Let constant $\lambda$ represents a degree of freedom that could be used to connect the probability matrix $M$ with an evolutionary time scale. If only 40 substitutions per amino acid are allowed, then **find the appropriate value of $\lambda$** that could be used to calculate the appropriate probabilities for PAM40 matrix $M$.  

**Hint:** $M_{ij} = 1 - \lambda \, m_i$  

| Amino Acid       | K    | L    | M    | N    | O    |
|------------------|------|------|------|------|------|
| Relative Mutability | 0.321 | 0.217 | 0.217 | 0.51 | 0.321 |
| Compositional Frequencies | 0.2  | 0.2  | 0.2  | 0.2  | 0.2  |

**B.** Suppose you want to align the following sequences (X and Y) using FASTA algorithm with the k-tuple value of three (i.e., k = 3). Can you score the diagonals using this k-tuple value in order to locate high hit diagonals?  

X = C A C A T C T A  
Y = G C A C A T G A  

---

**Question # 05:**  

[Marks: 5+5+5]  

**A.** Consider the following two clusters of protein sequences with 80% similarity. In order to derive the BLOSUM80 matrix for the amino acids present in these sequences, do the following tasks:  

1. Derive matrix of weighted counts ($F_{ij}$).  
2. Derive matrix of observed frequencies ($Q_{ij}$).  
3. Derive matrix of expected frequency ($E_{ij}$).  

```
M L M L K
M L M K K
K M M K M
K M L K M
K L L K M
```

---

😊😊😊 Good Luck! 😊😊😊  
If you change the way, you look at things, you look at things you look at change.  
#WayneDyer  

---

*Introduction to Bioinformatics (CS 460)*
