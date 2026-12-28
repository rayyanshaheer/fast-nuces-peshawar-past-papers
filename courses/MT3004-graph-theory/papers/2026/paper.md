# 2026

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Graph Theory (MT3001)  
**Date:** October 31st, 2026  
**Course Instructor:** Sanaa Jeehan  
**Sessional-II Exam**  
**Total Time (Hrs):** 1  
**Total Marks:** 45  
**Total Questions:** 5  

---

Roll No  
Section  
Student Signature  


Attempt all the questions.  

---

## CLO #2: Apply appropriate graph algorithms to solve computational and optimization problems.  

### 1. Which of the following graphs contain an Euler path? Which contain an Euler circuit?  
a. $K_5$  

b. $K_4$  

c. $K_{5,7}$  

d. $K_{2,7}$  

[10 Minutes, 8 Marks]  

---

### 2. Explain why the given graph cannot have an Euler or Hamiltonian Path and cycle? What structural property directly implies absence of all 4?  


![A star-like graph with a central node connected to five outer nodes, and the outer nodes fully connected to each other (forming a 5-clique)](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Center] --> B[Outer1]
    A --> C[Outer2]
    A --> D[Outer3]
    A --> E[Outer4]
    A --> F[Outer5]
    B --> C
    B --> D
    B --> E
    B --> F
    C --> D
    C --> E
    C --> F
    D --> E
    D --> F
    E --> F
```

- The central node is connected to all five outer nodes.
- The five outer nodes form a complete graph (5-clique), with every pair connected.
- All edges are undirected and unweighted.

</details>
  

[Time: 5 Min, Marks: 5]  

---

## CLO #3: Analyze the complexity and suitability of different approaches for solving graph-based problems.  

### 3. A security robot must patrol a facility containing nine checkpoints, A–I, connected by bidirectional corridors, as shown in the graph below. The robot starts and finishes at checkpoint A. Management wants to avoid repeating checkpoints or corridors unnecessarily.  

#### a. Two engineers propose different strategies: one requires the robot to visit every checkpoint exactly once, while the other requires it to traverse every corridor exactly once. Determine the feasibility of both strategies using appropriate graph-theoretic concepts. Justify your conclusions.  

#### b. Management decides that both requirements must be satisfied simultaneously. Determine whether this is possible. If not, find the minimum number of corridors that must be removed to make it possible, without disconnecting any checkpoint. Justify your solution.  


![A graph with 9 labeled nodes (A, B, C, D, E, F, G, H, I, L) and multiple edges connecting them, forming a complex network](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A --> L
    A --> K
    A --> B
    A --> J
    B --> L
    B --> K
    B --> J
    B --> I
    B --> D
    B --> C
    C --> D
    D --> J
    D --> E
    E --> J
    E --> F
    F --> G
    F --> I
    G --> H
    H --> K
    H --> I
    I --> J
    J --> E
    J --> D
    J --> B
    J --> A
    K --> L
    K --> H
    L --> A
    L --> B
    L --> K
```

- Nodes: A, B, C, D, E, F, G, H, I, L (10 nodes total, not 9 as stated in prompt; L is included)
- All edges are undirected (represented as bidirectional in Mermaid for simplicity, though graph is undirected)
- The graph is dense with multiple triangles and cycles, especially around central nodes B and J.

</details>
  

[Time: 15 Min, Marks: 5 + 5]  

---

Fall 2026  
Department of Computer Science
