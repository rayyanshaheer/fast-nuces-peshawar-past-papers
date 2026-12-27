# 2025-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  

**Graph Theory (MT3001)**  
**Sessional-I Exam**  
Date: November 7th, 2025  
Course Instructor: Sanaa Jeehan  
Total Time (Hrs): 1  
Total Marks: 45  
Total Questions: 4  


Attempt all the questions.  

**CLO #2: Understand and prove central theorems about trees, matching, connectivity, colouring and planar graphs.**

---

**1.** Given is a graph G, which is a 4-Regular Planar Graph of 8 vertices.  

a. Construct its geometric Dual G', highlighting the degrees of all nodes. Comment whether G' is Planar or not, your comment must be supported by facts from the graph, or related theorems.  

b. Can there be another 4-Regular Graph with 8 vertices but is not Planar? If yes, show the graph. If no, provide reason.  


![Geometric dual of a 4-regular planar graph with 8 vertices: a square with diagonals and an inner square with diagonals, forming a 4-cycle inside a 4-cycle, with all vertices connected to both inner and outer cycles](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    subgraph Outer Square
        A[Outer Top-Left] --- B[Outer Top-Right]
        B --- C[Outer Bottom-Right]
        C --- D[Outer Bottom-Left]
        D --- A
    end

    subgraph Inner Square
        E[Inner Top-Left] --- F[Inner Top-Right]
        F --- G[Inner Bottom-Right]
        G --- H[Inner Bottom-Left]
        H --- E
    end

    A --- E
    B --- F
    C --- G
    D --- H

    A --- F
    B --- E
    C --- H
    D --- G

    E --- F
    F --- G
    G --- H
    H --- E

    A --- B
    B --- C
    C --- D
    D --- A
```

- The diagram represents a 4-regular planar graph with 8 vertices: 4 outer square vertices (A, B, C, D) and 4 inner square vertices (E, F, G, H).
- Each vertex has degree 4: outer vertices connect to two adjacent outer vertices, one inner vertex, and one diagonally opposite inner vertex.
- Inner vertices similarly connect to two adjacent inner vertices and two outer vertices (one adjacent, one diagonal).
- The structure forms a 4-cycle (outer square) nested within another 4-cycle (inner square), with all vertices connected to both cycles.

</details>


[Time: 15 Min, Marks: 6 + 5]

---

**2.** There are six FYP projects, and each project has to be evaluated by two faculty members. Following are the details of Evaluation:

| Project | Jury |
|---------|------|
| P1      | Usman Abbasi, Najmul Hassan |
| P2      | Hafeez Anwar, Usman Abbasi |
| P3      | Najmul Hassan, Umer Haroon |
| P4      | Hafeez Anwar, Umer Haroon |
| P5      | Usman Abbasi, Umer Haroon |
| P6      | Hafeez Anwar, Najmul Hassan |

Schedule the evaluation with minimum possible time slots.  

[Time: 10 Min, Marks: 10]

---

Fall 2025  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

CLO #3: Understand Eulerian and Hamiltonian graphs.

3. Consider the following Graph G:


![Graph G with nodes r1, r2, r3, r4, j12, j11, j10, j9, j8, j7, j6, j5, j18 and weighted edges](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    r1 -->|3| r2
    r2 -->|14| r3
    r3 -->|3| r4
    r4 -->|7| r1
    r1 -->|2| j12
    r1 -->|4| j11
    r2 -->|3| j5
    r2 -->|2| j6
    r3 -->|12| j7
    r4 -->|2| j10
    r4 -->|4| j9
    r4 -->|8| j8
    j12 -->|3| j11
    j12 -->|5| j13
    j11 -->|1| j10
    j10 -->|2| j9
    j9 -->|3| j8
    j8 -->|5| j7
    j7 -->|1| j6
    j6 -->|1| j5
    j5 -->|1| j13
    j13 -->|2| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j13 -->|1| j6
    j13 -->|2| j10
    j13 -->|3| j11
    j13 -->|5| j8
    j13 -->|1| j12
    j13 -->|1| j5
    j

</details>


a. Does G contain Euler Line? If yes, report it by providing the sequence in which the nodes are traversed, highlighting the starting and ending nodes. If no, justify your answer.

b. Can the identified Euler Line be extended to Euler Path?

c. Does G contain Hamiltonian Path? If yes, report it by providing the sequence in which the nodes are traversed, highlighting the starting and ending nodes. Calculate the cost by adding the edge weights traversed.

d. Can the identified Hamiltonian Path be extended to Hamiltonian Cycle?

[Time: 20 Min, Marks: 6 + 1 + 6 + 1]

---

CLO #4: Integrate core theoretical knowledge of graph theory to solve problems.

4. For the given graph, find the value of Maximum Flow from 1 (the source) to 8 (the sink).


![Flow network graph with nodes 1 to 8 and edge capacities](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    1 -->|4| 2
    1 -->|18| 3
    1 -->|5| 4
    2 -->|2| 5
    2 -->|6| 6
    3 -->|10| 5
    3 -->|3| 6
    3 -->|2| 7
    4 -->|8| 3
    4 -->|8| 7
    5 -->|9| 8
    6 -->|7| 8
    7 -->|10| 8
```

- Nodes 1 to 8 represent vertices in a directed flow network.
- Edge weights denote capacities (e.g., edge from 1 to 2 has capacity 4).
- All edges are directed as shown by arrows; no undirected edges present.

</details>


[Time: 15 Min, Marks: 10]

Fall 2025  
Department of Computer Science
