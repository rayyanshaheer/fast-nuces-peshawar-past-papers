# 2019-final

# FAST National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** Spring-2019  
**Time Allowed:** 3:00 hour  
**Course:** Natural Language Processing  

**Examination:** FINAL  
**Total Marks:** 100  **Weightage:** 50  
**Date:** 28/0/2019  
**Instructor:** Taimoor Khan  

---

**NOTE:** Attempt all questions.

---

## Question 1: Answer the following briefly. [6 x 5 = 30 Marks]

a) What are the distinguishing features of natural languages?  
b) What is meant by Bag-of-Words Approach?  
c) What is the advantage of using Logged-Frequency over raw frequency based representation.  
d) What are the major issues concerned with sentence level sentiment analysis?  
e) What is the role of hyper-parameters (Alpha & Beta) in Topic Models?  
f) Differentiate between precision and recall.

---

## Question 2: Write algorithm for finding edit distance between two sentences. [10 Marks]

---

## Question 3: Considering the following dataset, calculate normalized Bi-gram probabilities for P(am | I) and P(I | <s>) using smoothing factor of 0.05. [10 Marks]

```
<s> I am Sam </s>
<s> Sam I am </s>
<s> I do not like green eggs and beef </s>
```

---

## Question 4: Calculate mutual information I(book, pen), where I(X, Y) = H(X) - H(X | Y). Consider the dataset has total 10 occurrences of the word book where it co-occurs with the word pen on 8 occasions. [10 Marks]

---

## Question 5: Considering two documents represented by their normalized vectors as d₁ = {0.2, 0.3, 0.8, 0.4} and d₂ = {0.1, 0.2, 0.3, 0.4}, calculate their similarity using dot product i.e., sim(x, y) = Σ xᵢ · yᵢ. [10 Marks]

---

## Question 6: Perform hierarchical clustering using the following data having documents and their distances. Use single-linkage as the measure for cluster to cluster or cluster to object distances. [10 Marks]

|       | D1 | D2 | D3 | D4 | D5 |
|-------|----|----|----|----|----|
| D1    | 0  | 8  | 8  | 7  | 7  |
| D2    |    | 0  | 2  | 4  | 4  |
| D3    |    |    | 0  | 3  | 3  |
| D4    |    |    |    | 0  | 1  |
| D5    |    |    |    |    | 0  |

---

## Question 7: Answer the following about topic models. [20 Marks]

a) Explain the symbols and their types in the following diagram.  
b) Which nodes in the following diagram represent the state of the model?  
c) How a new topic is calculated for a word occurrence.


![Diagram showing nodes α, θ, z, w, φ, β with arrows and labels K, N, M](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    α --> θ
    θ --> z
    z --> w
    β --> φ
    φ --> w
    subgraph M
        subgraph N
            z
            w
        end
    end
    subgraph K
        φ
    end
```

- Nodes α, θ, z, w, φ, β are represented as circles; w is shaded black.
- The diagram includes nested rectangular plates labeled K, N, and M, with K containing φ, N containing z and w, and M containing the entire N block.
- Arrows indicate directed dependencies: α → θ → z → w, and β → φ → w.

</details>


---

Natural Language Processing
