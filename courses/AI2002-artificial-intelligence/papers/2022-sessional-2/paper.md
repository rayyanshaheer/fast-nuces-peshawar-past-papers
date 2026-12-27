# 2022-sessional-2

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** SPRING - 2022  
**Time Allowed:** 1.00 hour  
**Course:** Artificial Intelligence (AI 2002)  

**Examination:** Sessional - II  
**Total Marks:** 60  
**Weightage:** 15  
**Date:** 11/05/2022  
**Instructor:** Dr. Hafeez ur Rehman  

---

**NOTE:** Attempt all questions in the GIVEN ORDER. Distribute your time according to question’s overall weightage.

---

## Question # 01:  
[Marks: 10 + 10]

a. Differentiate between informed and uninformed search strategies? Also write completeness and optimality conditions for Iterative Deepening Search & Uniform Cost search strategies?

b. Consider an infinite depth tree with branching factor of 20 and depth of the shallowest goal state at 10th level (assuming the worst case). What is Time and Space complexity (in terms of # of nodes) of Depth First Search and Iterative deepening search strategies for this tree (don’t write asymptotic notation but actual number of nodes)?

---

## Question # 02:  
[Marks: 5+5+5+5]

Consider the following training data:

| Example | A1 | A2 | A3 | A4 | y (label) |
|---------|----|----|----|----|-----------|
| X₁      | 1  | 1  | 1  | 1  | 1         |
| X₂      | 0  | 0  | 0  | 1  | 1         |
| X₃      | 0  | 1  | 1  | 0  | 0         |
| X₄      | 0  | 1  | 1  | 1  | 0         |
| X₅      | 1  | 0  | 0  | 0  | 0         |
| X₆      | 0  | 1  | 0  | 1  | 1         |
| X₇      | 1  | 1  | 0  | 0  | 0         |
| X₈      | 1  | 1  | 0  | 1  | 1         |

In the context of the above, answer the following questions:

A. If we want to search for a hypothesis for the above data. What will be the size of the hypothesis space? And why? Elaborate your answer.

B. Explain how a new example, say X = [1, 1, 1, 0] will be classified using KNN with the value of k=5.

C. How the value of k is related to overfitting/underfitting? Explain each case with an example graph.

D. In your opinion, for which type of problems you will prefer KNN classification and for which type you will not prefer? And why? Elaborate your answer with an example.

---

## Question # 03:  
[Marks: 10+10]

A. Design an ANN architecture with converged weights that implements the XOR function.

B. Derive a generalized (for ith input) gradient descent weight update rule for the following unit with inputs $x_0, x_1, \dots, x_n$ (including bias) as well as output Out which is a sigmoid function.

Whereas,  
$$
\text{net} = w_0 + (w_1 x_1 + w_1 x_1^2) + \dots + (w_n x_n + w_n x_n^2)
$$  
//Read carefully


![Diagram of a perceptron unit with inputs x₀, x₁, xₙ, weights w₀, w₁, wₙ, net, and output Out = σ(net)](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    x0 -->|w₀| net
    x1 -->|w₁| net
    xn -->|wₙ| net
    net -->|a(net)| Out
    style net fill:#f9f,stroke:#333,stroke-width:2px
    style Out fill:#fff,stroke:#333,stroke-width:2px
```

- The circle is divided vertically into two halves: left labeled `net` and right labeled `a(net)`.
- Inputs `x₀`, `x₁`, `xₙ` enter from the left with corresponding weights `w₀`, `w₁`, `wₙ`.
- The output `Out` exits to the right from the `a(net)` half.
- The diagram represents a single perceptron unit with weighted inputs, summation (`net`), and activation function (`a(net)`).

</details>


---

Artificial Intelligence (AI 2002)
