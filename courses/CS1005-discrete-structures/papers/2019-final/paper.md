# 2019-final

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:**  
**Program:** BS (CS-18AB)  
**Semester:** Fall – 2019  
**Time Allowed:** 3: 00 hour  
**Course:** Discrete Structures  
**Examination:** Final  
**Weight:** 45%  
**Total Marks:** 56  
**Date:** Dec 18<sup>th</sup>, 2019  
**Instructor:** Dr. Nouman Azam  

---

## NOTES:
1. Attempt all questions.
2. There are 4 pages of the question paper. Make sure you receive all the pages.
3. Don’t rush, think over each question before attempting it. The short questions are a bit tricky.
4. Keep an eye over the weight of each question and give it the time it deserves.
5. Ideally you should attempt the questions in the order in which they appear. If for some reason you want to break the sequence in which they are appearing in the appear then clearly mention the question number.
6. Remember that there are questions from almost all the topics.
7. A question which may appear easy may not be necessarily easy. Think hard before solving.
8. Give me feedback at the end of the paper if you have time. Focusing on  

   a. How I can improve further my teaching style or methodology.  

   b. Which topics you find hard to understand.  

   c. Which topics you liked.  

   d. Anything else  

---

## Partial Order

---

### 1. Consider Hasse diagram with only four elements. Construct all possible types of Hasse diagrams that can constructed. (Points 3)  
Note: I need only the diagrams.

### 2. Consider a total order (Points 1 + 1 + 1 = 3)  
a) Can we have a Euler circuit in a total order  
b) Can we have a Euler path in the total order  
c) Can we have simple circuit in a total order  

### 3. Suppose a total order has only a single element (Points 0.5 + 0.5 + 0.5 + 0.5 = 2)  
a) Do we have maximal element in such a total order  
b) Do we have a minimal element in such a total order  
c) Do we have a greatest element in such a total order  
d) Do we have a least element in such a total order  

---

Page 1

<!-- page 2 -->

# Common, Bipartite Graph and Circular Graphs

---

4. The degree sequence of a graph is the sequence of the degrees of the vertices of the graph in descending order. For example, the degree sequence of $K_4$ will be 4, 4, 4, 4. Find the degree sequence of (Points 0.5 + 0.5 + 0.5 + 0.5 = 2)

a) $C_4$  
b) $W_4$  
c) $K_{2,3}$  
d) $K_{m,n}$

5. Consider the following degree sequence for a Graph G which is given by 4, 3, 3, 2, 2? How many edges does a graph G have (Points 2)

6. Draw a circular graph for the graph represented by sets of vertices = $V = \{a,b,c,d\}$, and set of edges = $E = \{(a,b), (c,d), (a,c), (b,d)\}$ (Points 1)

7. Draw a circular graph representing $K_{3,3}$. Assume that the first group/set of vertices include $\{a,b,c\}$ and the second group/set of vertices include $\{d,e,f\}$ (Points 1)

---

# Representing Graphs and Graph Isomorphism

---

8. A graph is given by the following two sets, $V = \{a,b,c,d\}$ and $E = \{(a,b), (a,c), (b,d), (d,c), (a,d)\}$ (Points 1 + 2 + 2 = 5)

a) Compute the adjacency matrix of this graph  
b) Draw a circular graph corresponding to this graph  
c) Compute how many paths of length 3 will exist between any (all) pair of vertices

9. Determine whether the graphs corresponding to the following two matrices are isomorphic or not (Points 3)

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

Hint: I need the 9 step procedure outlined in the class. You will first need to draw the graphs.

---

# Euler and Hamilton paths and circuits

---

10. Answer the following questions (Points 1 + 1 + 1 + 1 = 4)

a) Does the graphs $W_N$ and $C_N$ have a Euler path when N is odd.  
b) Does the graphs $W_N$ and $C_N$ have a Euler circuit when N is even.  
c) Does the graphs $W_N$ and $C_N$ have a Hamilton path when N is even.  
d) Does the graph $W_N$ and $C_N$ have a Hamilton circuit when N is odd.

---

Discrete Structure Final  
Page 2

<!-- page 3 -->

# Connectedness and Graph Coloring

---

**11.** How many cut edges and cut vertices are there in the following graph (Points 2+2 = 4)


![Graph with 8 vertices arranged in two rows: top row has 4 vertices, bottom row has 4 vertices. Edges connect top vertices to bottom vertices in a crisscross pattern, forming a zigzag structure. There is also a diagonal edge from the third top vertex to the fourth bottom vertex.](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A1[Top1] --- B1[Bottom1]
    A1 --- B2[Bottom2]
    A2[Top2] --- B2
    A2 --- B3[Bottom3]
    A3[Top3] --- B3
    A3 --- B4[Bottom4]
    A4[Top4] --- B4
    A4 --- B5[Bottom5]
    A3 --- B5
    A4 --- B6[Bottom6]
    A4 --- B7[Bottom7]
    A4 --- B8[Bottom8]
    A3 --- B8
```

- The graph consists of 8 vertices: 4 top vertices (A1 to A4) and 4 bottom vertices (B1 to B8).
- Edges form a zigzag pattern: each top vertex connects to two bottom vertices, with overlapping connections creating diamond shapes.
- A diagonal edge connects A3 to B8, which is an additional edge not part of the base zigzag pattern.

</details>


Note: I need two numbers.

**12.** Draw a graph (Points 1+1 = 2)  
a) Having 5 connected components and no edge.  
b) What is the chromatic number of the graph in part (a)

**13.** How many connected components are there in a graph (Points 1+1 = 2)  
a) with 1000 vertices and 3 edges, assuming that the graph is a simple graph with no circuits.  
b) With 1000 vertices and 1 simple circuit of length 10 and no other edges. Moreover, assume that the graph is a simple graph

**14.** How many cut edges and cut vertices are there in the following graphs (Points 1 + 1 + 2 = 4)  
a) $C_N$  
b) $Q_3$  
c) A total order with N elements

**15.** What are the possible values for the chromatic number of a graph with 1000 vertices and one edge (Points 2)

**16.** What is the value for the chromatic number of a graph with 1000 vertices and one edge, given that the graph is a simple graph. (Points 1)

---

# Tree Traversal

**17.** Consider the following sets $A = \{a1, a2\}$ and $B = \{a1, a2, a3\}$ and $C = \{a1, a2, a3, a4\}$ and the universal set $U = \{a1, a2, a3, ..., a10\}$ (Points 2 + 2 = 4)  
a) Compute the following expression which is in prefix form  
$P(.) \cap \cap U A B C U A B$ (Please note that U in this expression is the union operation and P(.) is the power set operation of a certain set)  
b) Compute the actual expression corresponding to the expression in part (a)

---

Page 3

<!-- page 4 -->

# Shortest Paths and Spanning Trees

---

## 18. Consider the weighted graph shown below. Use the Dijkstra algorithm to find the minimum path between A and C. (Points 2 + 0.5 + 0.5 = 3)


![Circular weighted graph with nodes A, B, C, D, E, F, G, H, K and edge weights](assets/fig_p04_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A -->|10| E
    E -->|20| K
    K -->|20| G
    G -->|11| C
    C -->|30| B
    B -->|30| F
    F -->|12| D
    D -->|30| A
    K -->|7| F
    K -->|8| H
    H -->|8| D
    E -->|28| F
    G -->|8| F
    E -->|5| H
    G -->|29| H
```

- Nodes A, B, C, D, E, F, G, H, K form a circular weighted graph with two concentric circles.
- The outer circle connects A–B–C–D–A with weights 30, 30, 30, 30 respectively.
- The inner circle connects E–F–G–H–E with weights 28, 8, 29, 5 respectively.
- The center node K connects to E, F, G, H with weights 20, 7, 20, 8 respectively.
- Additional edges: A–E (10), G–C (11), F–B (12), H–D (8).

</details>


I need  

1. A table which shows the application of the Dijkstra algorithm.  
2. The minimum path  
3. The minimum distance  

---

## 19. Use backtracking to solve the problems of (Points 2 + 2 = 4)  
a) 5-Queens  
b) Find the subset, if it exists, of the set {27, 24, 19, 14, 11, 8} with a sum of 41.

---

## 20. Consider the graph in Question 18, construct the minimum spanning tree of the graph using (Points 2 + 2 = 4)  
a) Prim's algorithm (show me the final table)  
b) Using Kruskal's algorithm (show me the final table)

---

Good Luck

Page 4
