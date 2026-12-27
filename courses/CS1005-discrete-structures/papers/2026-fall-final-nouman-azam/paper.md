# 2026-fall-final

# Discrete Structures (CS1005)

**Date:** Dec, 2026  
**Course Instructor:** Dr. Nouman Azam  
**Total Time (Hrs):** 3  
**Total Marks:** 56  
**Total Questions:** 10  

---

**Roll No**  
**Section**  
**Student Signature**

---

*Do not write below this line*

**Attempt all the questions.**

---

## CLO 1: Express statements in terms of predicates, quantifiers and logical connectives.

**Q1:** Expand the following expression and find the value of $\neg \forall x \, \exists y \, (P(x, y))$ for the domain of $x, y = \{5, 2\}$.

**Note 1:** The expanded expression should have no quantifiers. [Marks 3]  
**Note 2:** First simplify $\neg \forall x \, \exists y$ and then expand. Marks will be deducted if you perform direct expansion without simplification.  
**Note 3:** The expanded expression should only contain the $P(\_, \_)$, conjunction, disjunction and negation and nothing else.

---

## CLO 2: Apply formal logic proofs, logical reasoning to practical problems related to offered program.

**Q2:** Consider the poset $(P, \supseteq)$ where $P = \{ \{a\}, \{b\}, \{c\}, \{a,b\}, \{a,c\}, \{b,c\}, \{a,b,c\} \}$. Determine the following. [Marks 6]

a. Draw the Hasse diagram.  

b. determine the minimal elements,  

c. Determine the maximal elements,  

d. least element,  

e. greatest element,  

f. greatest lower bound of $\{ \{b\}, \{c\} \}$

---

## CLO 3: Apply mathematical induction to prove properties of sequences, recursive relations.

**Q3:** Edge coloring of a graph is an assignment of colors to the edges of a graph such that no two edges that share a common vertex, have the same color. [Marks 6]  
**Chromatic Index:** The minimum number of colors needed to properly color the edges of a graph is called the chromatic index of the graph.  
Use edge coloring to color the graphs given below and determine their chromatic index.

a. $K_4$  

b. $C_6$

---

**Spring 2025**  
**Department of Computer Science**

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

Q 4. A **regular graph** is a graph in which every vertex has the same degree. A **k-regular graph** is a graph in which every vertex has the same degree of k. [Marks 6]  

a. For which values of m and n, the graph $k_{m,n}$ will be a regular graph.  

b. For what values of n, the graph $W_n$ will be a regular graph.  

Q 5. The **degree sequence** of a graph is the sequence of the degrees of the vertices of the graph in a decreasing order. For instance, the degree sequence of $W_5$ is 5,3,3,3,3,3. [Marks 6]  

a. Can a graph with the degree sequence 3,3,3,2,2,2 exist according to handshaking theorem. Give reasons. If the graph exists, draw it.  

b. Can a graph with the degree sequence 5,5,4,3,2,1 exist according to handshaking theorem. Give reasons. If the graph exists, draw it. Finally how many edges will there be in the graph.  

Note: The graphs in the above questions may not be necessarily simple and may be multi-graphs.  

CLO 4: Apply graph theory concepts to compute network related metrics and develop solutions for computing applications related to the program.  

Q 6: Consider the weighted directed graph G with the following details. [Marks 5]  

| Edge     | Weight |
|----------|--------|
| (A, B)   | 6      |
| (A, C)   | 3      |
| (B, C)   | 4      |
| (B, D)   | 8      |
| (C, D)   | 7      |
| (C, E)   | 5      |
| (D, E)   | 6      |
| (E, F)   | 4      |
| (F, A)   | 9      |

Apply Dijkstra algorithm on the graph and determine the shortest distance from E to every other vertex. Show the complete Table depicting different iterations of the algorithm and how the weights are being updated at each step.  

Q 7: Definition (Complementary Graph): The complementary graph $CG$ of a simple graph $G$ has the same vertices as $G$. Two vertices are adjacent in $CG$ if and only if they are not adjacent in $G$. [Marks 6]  

a. Draw the complementary graph corresponding to $K_4$.  

b. Draw the complementary graph corresponding to $W_4$.  

Note: Loops are not allowed in complimentary graph. The complimentary $CG$ is also a simple graph.  

Q 8: Consider the following undirected weighted graph. [Marks 6]  

Spring 2025  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  


![Graph with vertices A, B, C, D, E, F, G and weighted edges: A-B:4, A-C:1, A-D:5, B-E:3, C-D:12, C-F:7, D-E:15, D-F:14, E-G:8, F-G:10](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A ---|4| B
    A ---|1| C
    A ---|5| D
    B ---|3| E
    C ---|12| D
    C ---|7| F
    D ---|15| E
    D ---|14| F
    E ---|8| G
    F ---|10| G
```

- All edges are undirected and weighted as shown.
- Vertices: A, B, C, D, E, F, G.
- Edge weights are explicitly labeled on each connection.

</details>


a. Apply the Prim's algorithm on the graph to find the minimum spanning tree. List down the table containing all the edges in the order they were added to the minimum spanning tree.  

b. Apply the Kruskal's algorithm to find the minimum spanning tree. List down the table containing all the edges in the order they were added to the minimum spanning tree.  

Q 9: Definition (Graceful Tree): A tree with n vertices is called graceful, if its vertices can be labelled with numbers 0,1,2,3, ..., n such that the absolute difference of the labels of adjacent vertices are all different. The vertices can be assigned the labels in any order. An example graceful tree is given below. Note that the vertices must be numbered from 0 onwards with no number being missing. [Marks 6]  


![Example graceful tree with vertices labeled 0, 1, 2, 3, 4, 5: root 0 connected to 4 and 3; 4 connected to 2 and 1; 3 connected to 5; 5 connected to 1](assets/fig_p03_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[0] -->|4| B[4]
    A -->|3| C[3]
    B -->|2| D[2]
    B -->|1| E[1]
    C -->|5| F[1]
    D --> G[2]
    E --> H[5]
    F --> I[1]
```

- Node labels are integers from 0 to 5, as shown in the diagram.
- Edges are labeled with weights (e.g., 4, 3, 2, 1, 5) as printed on the connecting lines.
- The tree structure is rooted at node 0, with branches descending to leaves 2, 5, and 1.
- Handwritten annotations (e.g., "D", "N", "3", "u") are ignored per instructions.

</details>
  

Determine if the trees below are graceful or not? If they are, try numbering its vertices so that the graceful property is being held.  


![Tree (a) with 5 vertices: root connected to two children, each child connected to one leaf](assets/fig_p03_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A --> B
    A --> C
    B --> D
    B --> E
    C --> F
```

- Tree has 5 nodes: root (A), two internal nodes (B, C), and three leaves (D, E, F).
- Structure: Root A connects to B and C; B connects to D and E; C connects to F.
- All edges are undirected in visual representation, but Mermaid uses directed syntax for clarity.

</details>
  

![Tree (b) with 6 vertices: root connected to two children; left child connected to one leaf; right child connected to two leaves; one of the right child's leaves connected to an additional leaf](assets/fig_p03_04.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A --> B
    A --> C
    B --> D
    C --> E
    C --> F
    F --> G
```

- Root node A has two children: B (left) and C (right).
- Node B has one child: D (leaf).
- Node C has two children: E and F.
- Node F has one child: G (leaf).
- Total of 6 vertices as described.

</details>
  

Q 10. Consider the following adjacency matrix below. [Marks 6]  

|       | a | b | c | d |
|-------|---|---|---|---|
| a     | 0 | 1 | 1 | 0 |
| b     | 1 | 0 | 0 | 1 |
| c     | 1 | 0 | 0 | 1 |
| d     | 0 | 1 | 1 | 0 |

Spring 2025  
Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

Draw the corresponding graph and then answer the questions below.  
a. How many distinct path of length 3 exists between a and c.  

b. how many distinct simple paths of length 4 exists between a and d.  

Bonus Questions: Attempt only if you have missed a quiz.  

Q1: Evaluate the following postfix expression: 6 2 3 - + 2 3 1 * + - 6 2 3 - + 2 3 1 * + - -.  

Q2: A circular graph (also called circle graph) has 199 chords which are parallel to each other. How many vertices and edges will be there in the corresponding graph?
