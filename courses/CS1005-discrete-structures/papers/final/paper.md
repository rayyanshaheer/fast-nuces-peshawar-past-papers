# final

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:** Owais  
**Program:** BS (CS)  
**Semester:** Fall – 2015  
**Time Allowed:** 3:00 hour  
**Course:** Discrete Structures  

**Examination:** Final  
**Total Marks:** 71  
**Date:** 15th December, 2015  
**Instructor:** Shoaib M. Khan  

---

**NOTE:** Attempt all questions.

---

## 1. Determine whether $f$ is a function from $\mathbb{Z}$ to $\mathbb{R}$ if  
a) $f(n) = \pm n$.  
b) $f(n) = \sqrt{n^2 + 1}$.  
c) $f(n) = 1/(n^2 - 4)$.  

**marks:** 3

---

## 2. Determine whether each of these functions from $\{a, b, c, d\}$ to itself is one-to-one.  
a) $f(a) = b$, $f(b) = a$, $f(c) = c$, $f(d) = d$  
b) $f(a) = b$, $f(b) = b$, $f(c) = d$, $f(d) = c$  
c) $f(a) = d$, $f(b) = b$, $f(c) = c$, $f(d) = d$  

**marks:** 3

---

## 3. Draw graphs of each of these functions.  
a) $f(x) = \lfloor x + \frac{1}{2} \rfloor$  
b) $f(x) = \lfloor 2x + 1 \rfloor$  

**marks:** 6

---

## 4. Give an explicit formula for a function from the set of integers to the set of positive integers that is  
a) one-to-one, but not onto.  
b) onto, but not one-to-one.  
c) one-to-one and onto.  
d) neither one-to-one nor onto.  

**marks:** 8

---

## 5. Show that the hypotheses “It is not sunny this afternoon and it is colder than yesterday,” “We will go swimming only if it is sunny,” “If we do not go swimming, then we will take a canoe trip,” and “If we take a canoe trip, then we will be home by sunset” lead to the conclusion “We will be home by sunset.”  

**marks:** 5

---

## 6. Define a relation $R$ on the set of all integers $\mathbb{Z}$ as follows: for all integers $m$ and $n$, $m \, R \, n \Leftrightarrow m \equiv n \pmod{3}$. Prove that $R$ is an equivalence relation.  

**marks:** 3

---

Discrete Structures

<!-- page 2 -->

Find the matrix representing the relations S∘R and R∘S where the matrices representing R and S are

$$  
M_R = \begin{bmatrix} 1 & 0 & 1 \\ 1 & 1 & 0 \\ 0 & 0 & 0 \end{bmatrix}, \quad M_S = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 1 \end{bmatrix}
$$

Let

$$  
A = \begin{bmatrix} 1 & 1 & 2 \\ 1 & 0 & 1 \\ 2 & 1 & 0 \end{bmatrix}  
$$

be the adjacency matrix of a graph G with vertices v1, v2, and v3. Find

a. the number of walks of length 2 from v2 to v3  

b. the number of walks of length 3 from v1 to v3

Show that for all integer $n \geq 1$, the number of edges of $K_n$ is $n(n-1)/2$.

How many vertices does a regular graph of degree four with 10 edges have?

Does each of these lists of vertices form a path in the following graph? Which paths are simple? Which are circuits? What are the lengths of those that are paths?

a) $a, e, b, c, b$  
b) $a, e, a, d, b, c, a$  
c) $e, b, a, d, b, e$  
d) $c, b, d, a, e, c$


![Graph with vertices a, b, c, d, e and edges: a-d, a-e, d-e, e-b, b-c, c-e](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    a --> d
    a --> e
    d --> e
    e --> b
    b --> c
    c --> e
```

- The graph is undirected as per the description, but Mermaid's `graph TD` renders directed edges; for undirected, use bidirectional arrows or note that edges are symmetric.
- Vertices: a, b, c, d, e.
- Edges: a-d, a-e, d-e, e-b, b-c, c-e (as specified).

</details>


Discrete Structures

<!-- page 3 -->

12. Can someone cross all the bridges shown in this map exactly once and return to the starting point?


![diagram of interconnected bridges forming a multigraph with multiple edges between nodes](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Node A] --- B[Node B]
    A --- C[Node C]
    B --- D[Node D]
    C --- D
    D --- E[Node E]
    E --- F[Node F]
    F --- G[Node G]
    G --- H[Node H]
    H --- I[Node I]
    I --- J[Node J]
    J --- K[Node K]
    K --- L[Node L]
    L --- M[Node M]
    M --- N[Node N]
    N --- O[Node O]
    O --- P[Node P]
    P --- Q[Node Q]
    Q --- R[Node R]
    R --- S[Node S]
    S --- T[Node T]
    T --- U[Node U]
    U --- V[Node V]
    V --- W[Node W]
    W --- X[Node X]
    X --- Y[Node Y]
    Y --- Z[Node Z]
    Z --- A
```

- The diagram represents a multigraph with multiple edges between nodes, forming a continuous loop.
- Each "bridge" or edge is depicted as a curved line connecting two nodes, with some nodes having multiple connections.
- The structure resembles a chain of interconnected loops, with nodes at the vertices and edges as the connecting curves.

</details>


13. Use Kruskal’s algorithm to find a minimum spanning tree in the weighted graph.


![weighted graph with cities: Manhattan, Tonopah, Warm Springs, Dyer, Silverpeak, Goldfield, Oasis, Lida, Deep Springs, Gold Point, Beatty, and edges labeled with weights](assets/fig_p03_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    Manhattan -->|25| Tonopah
    Manhattan -->|60| Warm Springs
    Tonopah -->|55| Warm Springs
    Tonopah -->|40| Silverpeak
    Tonopah -->|35| Goldfield
    Silverpeak -->|25| Dyer
    Silverpeak -->|20| Goldfield
    Dyer -->|80| Manhattan
    Dyer -->|21| Oasis
    Dyer -->|25| Silverpeak
    Oasis -->|23| Silverpeak
    Oasis -->|10| Deep Springs
    Oasis -->|25| Lida
    Lida -->|20| Goldfield
    Lida -->|12| Gold Point
    Deep Springs -->|30| Gold Point
    Gold Point -->|45| Beatty
    Goldfield -->|70| Beatty
    Goldfield -->|20| Lida
```

- All edges are undirected (bidirectional) as implied by the graph structure and lack of arrowheads.
- Edge weights represent distances or costs between cities.
- The graph is a weighted, undirected network connecting 11 cities.

</details>


14. Find a route with the least total airfare that visits each of the cities in this graph, where the weight on an edge is the least price available for a flight between the two cities.


![complete weighted graph with cities: Seattle, Boston, New York, Phoenix, New Orleans, and edges labeled with airfare prices in dollars](assets/fig_p03_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Seattle] ---|$409$| B[Boston]
    A ---|$389$| C[New York]
    A ---|$429$| D[Phoenix]
    A ---|$379$| E[New Orleans]
    B ---|$109$| C
    B ---|$319$| D
    B ---|$239$| E
    C ---|$229$| E
    D ---|$309$| E
    D ---|$119$| A
```

- All edges are undirected and labeled with airfare prices in dollars.
- The graph is complete: every pair of distinct cities is connected by a direct edge.
- Node labels are city names; edge labels are monetary values.

</details>


Discrete Structures

<!-- page 4 -->

| Rule of Inference | Tautology | Name |
| --- | --- | --- |
| $p$<br>$p \to q$<br>$\therefore q$ | $[p \land (p \to q)] \to q$ | Modus ponens |
| $\neg q$<br>$p \to q$<br>$\therefore \neg p$ | $[\neg q \land (p \to q)] \to \neg p$ | Modus tollens |
| $p \to q$<br>$q \to r$<br>$\therefore p \to r$ | $[(p \to q) \land (q \to r)] \to (p \to r)$ | Hypothetical syllogism |
| $p \lor q$<br>$\neg p$<br>$\therefore q$ | $[(p \lor q) \land \neg p] \to q$ | Disjunctive syllogism |
| $p$<br>$\therefore p \lor q$ | $p \to (p \lor q)$ | Addition |
| $p \land q$<br>$\therefore p$ | $(p \land q) \to p$ | Simplification |
| $p$<br>$q$<br>$\therefore p \land q$ | $[(p) \land (q)] \to (p \land q)$ | Conjunction |
| $p \lor q$<br>$\neg p \lor r$<br>$\therefore q \lor r$ | $[(p \lor q) \land (\neg p \lor r)] \to (q \lor r)$ | Resolution |

Discrete Structures

<!-- page 5 -->

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** Fall – 2018  
**Time Allowed:** 3:00 hour  
**Course:** Discrete Structures  

**Examination:** Final  
**Weightage:** 30%  
**Total Marks:** 59  
**Date:** 2<sup>nd</sup> January, 2018  
**Instructor:** Dr. Nouman Azam  

---

**NOTE:** Attempt all questions.

---

## Equivalence Relation

### 1. Determine whether the relation represented by the following graphs are equivalence relations or not. Give the reasons (Points 2*2)

a)  

![Directed graph with nodes a, b, c, d. Node a has a self-loop and edges to c and d. Node c has a self-loop and edge to a. Node d has a self-loop and edge to a. Node b has a self-loop and no other edges.](assets/fig_p05_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    a --> a
    a --> c
    a --> d
    c --> a
    c --> c
    d --> a
    d --> d
    b --> b
```

- Node `a` has self-loop and outgoing edges to `c` and `d`.
- Nodes `c` and `d` each have self-loops and an edge back to `a`.
- Node `b` has only a self-loop and no other connections.

</details>


b)  

![Directed graph with nodes a, b, c, d. Node a has a self-loop and bidirectional edge with d. Node b has a self-loop and bidirectional edge with c. Node c has a self-loop. Node d has a self-loop.](assets/fig_p05_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    a --> a
    d --> d
    a --> d
    d --> a
    b --> b
    c --> c
    b --> c
    c --> b
```

- Nodes `a` and `d` form a bidirectional edge with self-loops on each.
- Nodes `b` and `c` form a bidirectional edge with self-loops on each.
- The graph consists of two disconnected components: `{a, d}` and `{b, c}`.

</details>


**Hint:** I need only the names of the properties which are satisfied/not satisfied based on which you are concluding that the relations are equivalence or not.

---

### 2. Determine whether the relation represented by the following matrices are equivalence relations or not. Give the reasons (Points 2*2)

a)  

| 1 0 1 0 |
| --- |
| 0 1 0 1 |
| 1 0 1 0 |
| 0 1 0 1 |

b)  

| 1 1 1 0 |
| --- |
| 1 1 1 0 |
| 1 1 1 0 |
| 0 0 0 1 |

**Hint:** I need only the names of the properties which are satisfied/not satisfied based on which you are concluding that the relations are equivalence or not.

---

PAGE 1.

<!-- page 6 -->

# Discrete Structure Final

---

## Partial Order

### 3. Consider Hasse diagram with only three elements. Construct all possible types of Hasse diagrams that can be constructed. (Points 2)  
Hint: There are less than 5 possibilities. Guess the number 😊. I need only the diagrams.

### 4. Consider the following partial order $((0, 2, 5, 10, 11, 15), \geq)$ (Points 5*1)  
a) Define the partial order relation (Hint: I need a set containing tuples satisfying the relation)  
b) Construct the corresponding Hasse diagram of the relation defined in part (a)  
c) Is this a lattice (Hint: Yes / No)  
d) What is the greatest and least element.  
e) What is maximal and minimal element.

---

## Common Graph Types and Bipartite Graph

### 5. How many vertices and how many edges does each of these graphs have (Points 5*2)  
a) $K_n$  
b) $C_n$  
c) $W_n$  
d) $K_{m,n}$  
e) $Q_n$  
Hint: I need two numbers for each part

### 6. Are the following graphs bipartite (Points 1*2)  
a) $C_5$  
b) $C_6$

---

## Representing Graphs and Graph Isomorphism

### 7. Draw the adjacency matrix for the graph $K_{3,3}$ (Points 2)  
Hint: One adjacency matrix is needed

### 8. Determine whether the graphs corresponding to the following two matrices are isomorphic or not (Points 3)  
$$
\begin{bmatrix}
0 & 0 & 1 \\
0 & 0 & 1 \\
1 & 1 & 0
\end{bmatrix}
\quad
\begin{bmatrix}
0 & 1 & 1 \\
1 & 0 & 0 \\
1 & 0 & 0
\end{bmatrix}
$$  
Hint: I need the 7 step procedure outlined in the class. You will first need to draw the graphs.

---

## Euler and Hamilton paths and circuits

### 9. For what minimum value of $n$, does the graph $K_n$ have both Euler path and Euler circuit. (Points 2*1)  
Hint: Tell me the value of $n$

---

Discrete Structure Final  
Page 2

<!-- page 7 -->

10. Consider the graph below (Points 4*1)  
a) Does the graph have an Euler path. If yes, construct one.  
b) Does the graph have an Euler circuit. If yes, construct one.  
c) Does the graph have a Hamilton path. If yes, construct one.  
d) Does the graph have a Hamilton circuit. If yes, construct one.  
Hint: The answers should contain two parts.  
1. Yes / No  
2. In case of yes, a path.  


![Graph with vertices a, b, c, d, e, f and edges: a-c, a-b, b-c, c-f, f-d, f-e, d-e](assets/fig_p07_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    a --- c
    a --- b
    b --- c
    c --- f
    f --- d
    f --- e
    d --- e
```

- Nodes: a, b, c, d, e, f
- All edges are undirected (represented by `---`)
- The graph forms a symmetric "bowtie" shape with central edge c-f connecting two triangles: (a-b-c) and (d-e-f)

</details>


Connectedness and Graph Coloring  

11. How many cut edges and cut vertices are there in the following graph (Points 4)  
[[FIGURE: 300,420,800,530 | Graph with multiple vertices and edges, some labeled with x, y, z, and numbers 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223, 224, 225, 226, 227, 228, 229, 230, 231, 232, 233, 234, 235, 236, 237, 238, 239, 240, 241, 242, 243, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 261, 262, 263, 264, 265, 266, 267, 268, 269, 270, 271, 272, 273, 274, 275, 276, 277, 278, 279, 280, 281, 282, 283, 284, 285, 286, 287, 288, 289, 290, 291, 292, 293, 294, 295, 296, 297, 298, 299, 300, 301, 302, 303, 304, 305, 306, 307, 308, 309, 310, 311, 312, 313, 314, 315, 316, 317, 318, 319, 320, 321, 322, 323, 324, 325, 326, 327, 328, 329, 330, 331, 332, 333, 334, 335, 336, 337, 338, 339, 340, 341, 342, 343, 344, 345, 346, 347, 348, 349, 350, 351, 352, 353, 354, 355, 356, 357, 358, 359, 360, 361, 362, 363, 364, 365, 366, 367, 368, 369, 370, 371, 372, 373, 374, 375, 376, 377, 378, 379, 380, 381, 382, 383, 384, 385, 386, 387, 388, 389, 390, 391, 392, 393, 394, 395, 396, 397, 398, 399, 400, 401, 402, 403, 404, 405, 406, 407, 408, 409, 410, 411, 412, 413, 414, 415, 416, 417, 418, 419, 420, 421, 422, 423, 424, 425, 426, 427, 428, 429, 430, 431, 432, 433, 434, 435, 436, 437, 438, 439, 440, 441, 442, 443, 444, 445, 446, 447, 448, 449, 450, 451, 452, 453, 454, 455, 456, 457, 458, 459, 460, 461, 462, 463, 464, 465, 466, 467, 468, 469, 470, 471, 472, 473, 474, 475, 476, 477, 478, 479, 480, 481, 482, 483, 484, 485, 486, 487, 488, 489, 490, 491, 492, 493, 494, 495

<!-- page 8 -->


![A graph with 9 vertices labeled a, b, c, d, e, f, g, h, i, and edges connecting them in a complex structure](assets/fig_p08_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    a --- b
    b --- c
    c --- d
    d --- h
    h --- a
    a --- c
    c --- h
    h --- d
    d --- a
    a --- f
    f --- c
    c --- h
    h --- f
    f --- d
    d --- a
    a --- i
    i --- h
    h --- a
    a --- g
    g --- f
    f --- h
    h --- g
    g --- e
    e --- f
    f --- e
    e --- d
    d --- e
    e --- c
    c --- e
    f --- i
    i --- g
    g --- f
    f --- e
    e --- d
    d --- h
    h --- i
    i --- a
    a --- b
    b --- c
    c --- d
    d --- h
    h --- a
    a --- f
    f --- c
    c --- h
    h --- f
    f --- d
    d --- a
    a --- i
    i --- h
    h --- a
    a --- g
    g --- f
    f --- h
    h --- g
    g --- e
    e --- f
    f --- e
    e --- d
    d --- e
    e --- c
    c --- e
    f --- i
    i --- g
    g --- f
    f --- e
    e --- d
    d --- h
    h --- i
    i --- a
```

- The graph is undirected and contains 9 vertices: a, b, c, d, e, f, g, h, i.
- Multiple edges exist between some pairs (e.g., a–c, a–h, etc.), indicating a dense, non-planar structure.
- The diagram includes curved edges (e.g., a–i, i–h, g–f, etc.) and a large outer loop connecting a–c–d–h–a, with internal chords and diagonals.

</details>


---

## Tree Traversal

---

### 14. Consider the following set theoretic expression $(A \cap B) - (A \cup (B - A))$ (Points 4*1)

a) Represent the above expression using ordered rooted tree.

b) Write this expression in prefix notation.

c) Write this expression in postfix notation.

d) Write this expression in infix notation.

**Hint:** It’s a friendly question. In part (a) I expect a tree and in the (b–c) I expect expressions.

---

## Shortest Paths and Spanning Trees

---

### 15. Consider the weighted graph shown below. Use the Dijkstra algorithm to find the minimum path between g and b. (Points 3)


![A weighted undirected graph with vertices a, b, c, d, e, f, g, z and edge weights: a-b:4, a-c:3, b-c:2, b-d:5, c-d:3, d-e:1, d-f:5, e-g:5, f-g:2, f-z:7, g-z:4](assets/fig_p08_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    a -->|4| b
    a -->|3| c
    b -->|2| c
    b -->|5| d
    c -->|3| d
    d -->|1| e
    d -->|5| f
    e -->|5| g
    f -->|2| g
    f -->|7| z
    g -->|4| z
```

- The graph is undirected, so edges are bidirectional (though Mermaid shows directed arrows for clarity; weights are symmetric).
- All edge weights are explicitly labeled as shown in the diagram.
- Vertices: a, b, c, d, e, f, g, z — all connected as per the diagram.

</details>


**Hint:** I need  
1. A table which shows the application of the Dijkstra algorithm.  
2. The minimum path  
3. The minimum distance

---

### 16. Consider the graph of $K_5$ and $C_6$, construct the spanning tree of these graphs using (Points 2*2)

a) Construct spanning trees of these graphs using depth first search.

b) Construct spanning trees of these graphs using breadth first search.

---

**Good Luck**

---

Discrete Structure Final  
Page 4
