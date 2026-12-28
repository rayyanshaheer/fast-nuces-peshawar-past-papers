# 2019-fall

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** Fall-2019  
**Time Allowed:** 1 hour  
**Course:** MT104-Linear Algebra  

**Examination:** Sessional-I  
**Total Marks:** 30, Weightage: 15  
**Date:** 25 / 09 / 2019  
**Instructor:** Mr. Osama Sohrab  

---

**NOTE:** Attempt all questions.

---

## Q1. A network of one-way streets is shown in the accompanying diagram. [13 Marks]


![Diagram of a network with intersections A, B, C, D and flows f1 to f6. Flow into A is 500, out of B is 400, out of C is 100. Edges: A→B (f1), A→D (f2), A→C (f3), D→B (f4), D→C (f5), B→D (f6).](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[500] -->|f1| B[400]
    A -->|f2| D
    A -->|f3| C
    D -->|f4| B
    D -->|f5| C
    B -->|f6| D
    C -->|100| C
```

- Nodes A, B, C, D represent junctions with external flows: 500 into A, 400 out of B, 100 out of C.
- Edges are labeled with flow variables f1 to f6, directed as shown.
- The diagram represents a flow network with conservation of flow at each node.

</details>


The rate of flow of cars into intersection $A$ is 500 cars per hour, and 400 and 100 cars per hour emerge from $B$ and $C$, respectively. Find the possible flows along each street.

---

## Q2. Solve the following system of equations for $x$ and $y$. [06 Marks]

$$
\begin{aligned}
x^2 + xy - y^2 &= 1 \\
2x^2 - xy + 3y^2 &= 13 \\
x^2 + 3xy + 2y^2 &= 0
\end{aligned}
$$

---

## Q3. Determine whether the following sets are subspaces of $\mathbb{R}^3$ with respect to the standard operation of vector addition and scalar multiplication. [06 Marks]

**(a)** $A = \{(x, y, z) \in \mathbb{R}^3 : x + 2y - z = 0 = 3x - 5z\}$

**(b)** $B = \{(x, y, z) \in \mathbb{R}^3 : x + 2y - z = 1\}$
