# sessional-2

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** Fall – 2015  
**Time Allowed:** 1:00 hour  
**Course:** Discrete Structures  

**Examination:** Sessional-II  
**Total Marks:** 33  
**Weightage:** 15%  
**Date:** 29th October 2015  
**Instructor:** Shoaib M. Khan  

---

**NOTE:** Attempt all questions.

---

## 1. Determine whether the relations represented by these Zero-one matrices are equivalence relations. (6 marks)

a) $\begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}$  
b) $\begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \end{bmatrix}$  
c) $\begin{bmatrix} 1 & 1 & 1 & 0 \\ 1 & 1 & 1 & 0 \\ 1 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$

---

## 2. Solve the traveling salesman problem for this graph by finding the total weight of all Hamilton circuits and determining a circuit with minimum total weight. (6 marks)


![Graph with vertices a, b, c, d and weighted edges: a-b=3, b-c=6, c-d=7, d-a=2, a-c=5, b-d=4](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    a -->|3| b
    b -->|6| c
    c -->|7| d
    d -->|2| a
    a -->|5| c
    b -->|4| d
```

- The graph is undirected, but Mermaid's `graph TD` is directed; edges are shown in both directions implicitly via bidirectional connections.
- All edge weights are preserved as labeled in the diagram.
- Vertices are labeled a, b, c, d as shown.

</details>


---

## 3. Can someone cross all the bridges shown in this map exactly once and return to the starting point? (6 marks)


![Map with landmasses A, B, C, D connected by bridges](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Landmass A] --- B[Landmass B]
    B --- C[Landmass C]
    A --- D[Landmass D]
    B --- D
    A --- C
```

- The diagram shows four landmasses (A, B, C, D) connected by bridges (represented as lines).
- Each bridge is a direct connection between two landmasses.
- The figure is a topological representation, not to scale, with landmasses labeled A, B, C, D and bridges connecting them as shown.
- Handwritten annotations (e.g., "C" and "D" near the edges) are ignored per instructions.

</details>


---

## 4. What results when the projection P 1, 3 is applied to the 4-tuples (2, 3, 0, 4), (Ahmad Khan, 123, Geography, 3.14), and (a1, a2, a3, a4)? (3 marks)

---

P.T.O

<!-- page 2 -->

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** Fall – 2015  
**Time Allowed:** 1:00 hour  
**Course:** Discrete Structures  
**Examination:** Sessional-II  
**Total Marks:** 33 Weightage: 15%  
**Date:** 29th October 2015  
**Instructor:** Shoaib M. Khan  

---

**NOTE:** Attempt all questions.

---

## 1. Determine whether the relations represented by these Zero-one matrices are equivalence relations. (6 marks)

a) $\begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}$  
b) $\begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \end{bmatrix}$  
c) $\begin{bmatrix} 1 & 1 & 1 & 0 \\ 1 & 1 & 1 & 0 \\ 1 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix}$

---

## 2. Solve the traveling salesman problem for this graph by finding the total weight of all Hamilton circuits and determining a circuit with minimum total weight. (6 marks)


![Graph with vertices a, b, c, d and edge weights: a-b=3, a-d=2, a-c=5, b-c=6, b-d=4, c-d=7](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    a -->|3| b
    a -->|2| d
    a -->|5| c
    b -->|6| c
    b -->|4| d
    c -->|7| d
```

- The graph is undirected, but Mermaid's `graph TD` is directed; edges are shown in both directions implicitly by bidirectional connections.
- All edge weights are preserved as labeled in the diagram.
- Vertices are labeled a, b, c, d as shown.

</details>


---

## 3. Can someone cross all the bridges shown in this map exactly once and return to the starting point? (6 marks)


![Map with regions A, B, C, D and bridges connecting them](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[A] --- B[B]
    B --- C[C]
    A --- D[D]
    B --- D[D]
```

- Regions A, B, C, D are connected by bridges (edges) as shown.
- The diagram represents a classic Königsberg bridge problem topology.
- Each bridge is represented as a direct connection (edge) between two regions (nodes).

</details>


---

## 4. What results when the projection P 1, 3 is applied to the 4-tuples (2, 3, 0, 4), (Ahmad Khan, 123, Geography, 3.14), and (a1, a2, a3, a4)? (3 marks)

---

P.T.O

<!-- page 3 -->

5. Find the Euler and Hamilton circuits in the following graph. (6 marks)


![Graph with vertices: Manhattan, Tonopah, Warm Springs, Dyer, Silverpeak, Goldfield, Lida, Oasis, Deep Springs, Gold Point, Beatty, and weighted edges between them](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    Manhattan -->|80| Dyer
    Manhattan -->|35| Tonopah
    Manhattan -->|60| Warm Springs
    Tonopah -->|55| Warm Springs
    Tonopah -->|40| Silverpeak
    Dyer -->|25| Silverpeak
    Dyer -->|32| Oasis
    Silverpeak -->|20| Goldfield
    Goldfield -->|35| Tonopah
    Goldfield -->|20| Lida
    Goldfield -->|70| Beatty
    Lida -->|25| Oasis
    Lida -->|12| Gold Point
    Oasis -->|10| Deep Springs
    Deep Springs -->|30| Gold Point
    Gold Point -->|45| Beatty
```

- All edges are undirected (as per typical graph representation in such problems unless specified otherwise).
- Edge weights are printed along the connecting lines.
- The graph contains 11 vertices: Manhattan, Tonopah, Warm Springs, Dyer, Silverpeak, Goldfield, Lida, Oasis, Deep Springs, Gold Point, Beatty.

</details>


6. What relation results when the operator J₂ is used to combine the relations displayed in the following tables? (6 marks)

| Professor | Dpt          | Course # |
|-----------|--------------|----------|
| Cruz      | Zoology      | 335      |
| Cruz      | Zoology      | 412      |
| Farber    | Psychology   | 501      |
| Farber    | Psychology   | 617      |
| Grammer   | Physics      | 544      |
| Grammer   | Physics      | 551      |
| Rosen     | Computer Science | 518  |
| Rosen     | Mathematics  | 575      |

| Dpt           | Course # | Room   | Time     |
|---------------|----------|--------|----------|
| Computer Science | 518    | N521   | 2:00 PM  |
| Mathematics     | 575    | N502   | 3:00 PM  |
| Mathematics     | 611    | N521   | 4:00 PM  |
| Physics         | 544    | B505   | 4:00 PM  |
| Psychology      | 501    | A100   | 3:00 PM  |
| Psychology      | 617    | A110   | 11:00 AM |
| Zoology         | 335    | A100   | 9:00 AM  |
| Zoology         | 412    | A100   | 8:00 AM  |

Discrete Structures Page 2 of 2

<!-- page 4 -->

5. (4 marks)  
Find the truth values of the following where $P(x,y) = x^2 > y$ and the domain of $x = \{1,2,3,4,5\}$ and the domain of $y = \{20,21,22,23,24\}$?  
a. $\forall x \forall y \; P(x,y) =$  
b. $\exists x \forall y \; P(x,y) =$  
c. $\forall x \exists y \; P(x,y) =$  

d. $\exists x \exists y \; P(x,y) =$  

Part 3: Rules of Inference  

6. (Marks 5)  
Use the principle of resolution to show that the hypothesis “Chohan works hard”, “If Chohan works hard then he is a dull boy”, “if Chohan is a dull boy, he will not get a job” imply the conclusion “Chohan will not get the job”  

Notes on solving this  
1. First write it in proper form that is premises and conclusion.  
2. Apply first step of resolution that is determine the clauses corresponding to premises and conclusion.  
3. Repeatedly apply rule of resolution and obtain an empty clause if possible.  

7. (5 Marks)  

a. Suppose that Prolog facts are used to define the predicates mother(M, Y) and father(F, X), which represent that M is the mother of Y and F is the father of X, respectively. Moreover, we also have the rules sister(X,Y) and brother(X,Y) which states that X is the brother/sister of Y. Write a Prolog rule to define the predicate cousin(X, Y), which represents that X and Y are cousins in terms of the rules mother, father, brother and sister.  

Notes on solving this  
Cousin means that X’s father/mother and Y’s father/mother are brothers/sisters.  

Part 4: Relations  

8. (8 Marks)  
Find out all the possible relations on the set $A = \{2, -2\}$ that are (Marks 8)  

a. Reflexive  

b. Symmetric  

c. Anti Symmetric  

d. Transitive  

Good luck  

Discrete Structures
