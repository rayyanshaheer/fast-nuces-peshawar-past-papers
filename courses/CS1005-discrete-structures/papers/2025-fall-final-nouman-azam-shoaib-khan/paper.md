# 2025-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**CLO #2: Organize and develop ideas effectively, with logical and well-supported arguments. Develop the ability to read and write for academic purposes through various rhetorical patterns.**

**QUESTION-2 [Marks: 7+5+3=15]**

---

**Part-A: Write a short paragraph (5–6 sentences) on the benefits of reading regularly, using any one rhetorical pattern (cause–effect, comparison–contrast, or classification).**

---

**Part-B: The sentences below are jumbled. Rearrange them to show your understanding of logic and coherence.**  
**NOTE: Write each sentence on a separate line and number them clearly as shown below. Writing it in the form of a paragraph will not be accepted.**

**Jumbled Sentences:**

1. As a consequence, traffic congestion worsens, leading to delays and frustration.  
2. Rapid urbanization has increased the number of vehicles on city roads.  
3. City authorities are planning to improve public transportation and develop bike lanes.  
4. This situation also contributes to air pollution and higher stress levels among commuters.  
5. Implementing these measures can reduce traffic problems and improve overall quality of life.  

---

**Part-C: Summarize the following paragraph into 2–3 sentences:**

Many people today rely heavily on smartphones for communication, work, and entertainment. While these devices provide convenience and instant access to information, excessive use can lead to problems such as reduced attention span, poor sleep, and social isolation. Experts suggest using smartphones responsibly, setting limits on screen time, and engaging in offline activities to maintain a healthy balance.

---

**CLO #3: Analyze and demonstrate effective paragraph development by organizing ideas logically, maintaining unity and coherence, and applying appropriate paragraph structures for clarity and purpose. Draw logical inferences by interpreting implicit information, identifying unstated assumptions, and connecting textual clues to reach reasonable conclusions.**

**QUESTION-3 [Marks: 9+6=15]**

---

**Part-A: Read the paragraph and answer the questions that follow:**

Despite the heavy rain, the villagers continued their work in the fields. Some carried tools and seeds, while others repaired the irrigation channels. Their determination and teamwork ensured that the crops were sown on time, despite the challenging weather.

---

Fall-25  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Discrete Structures  
**(CS1005)**  
Date: Dec, 2025  
Course Instructor: Dr. Nouman Azam/Shoaib M. Khan  

Final Exam  
Total Time (Hrs): 3  
Total Marks: 49  
Total Questions: 9  



Attempt all the questions.

---

## CLO 1: Express statements in terms of predicates, quantifiers and logical connectives.

**Q1:** Expand the following expression and find the value of $\neg \forall x \neg \exists y \left( P(x, y) \right)$ for the domain of $x, y = \{1, 20\}$. [Marks 3]  

Note 1: The expanded expression should have no quantifiers.  
Note 2: The expanded expression should only contain the $P(\_, \_)$, conjunction, disjunction and negation and nothing else.

---

## CLO 2: Apply formal logic proofs, logical reasoning to practical problems related to offered program.

**Q2. Definition 1 (Edge Coloring):** Edge coloring of a graph is an assignment of colors to the edges of a graph such that no two edges that share a common vertex have the same color. [Marks 6]  
**Definition 2 (Chromatic Index):** The minimum number of colors needed to properly color the edges of a graph is called the chromatic index of the graph.  

Use edge coloring to color the graphs given below and determine their chromatic index.  

a. $W_4$  

b. $C_5$

---

## CLO 3: Apply mathematical induction to prove properties of sequences, recursive relations.

**Q3.** Consider the following definitions. [Marks 6]  
**Definition (Asymmetric):** $\forall a,b \in A \quad \text{if } (a,b) \in R \rightarrow (b,a) \notin R$.  
**Definition (Irreflexive):** $\forall a \in A, \; (a,a) \notin R$.  
**Definition (Dense):** $\forall a,b,c \in A \; \text{if } (a,b) \in R \rightarrow \exists c \; (a,c) \in R \land (c,b) \in R$.  

Now considering a relation $R = \{(1,1), (1,2), (2,2), (2,3)\}$ defined on $A = \{1, 2, 3\}$.  
Note: if a property holds, just say it holds. If the property does not hold, give a counter example.

---

**Q4:** Note Section CS-A, CS-B, CS-C, CS-D) must attempt Part a and (AI, SE) must attempt Part b. [Marks 6]

---

Spring 2025  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

a. Consider the Poset ({1}, {2}, {4}, {1,2}, {1,4}, {2,4}, {1,3,4}, {2,3,4}, ⊆). Determine the following. Draw the Hasse diagram. minimum element, maximum element, least element, greatest element, upper bound of {{2}, {4}}.

b. Part 1: Can someone cross all the bridges shown on this map exactly once and return to the starting point?  

![schematic map with bridges over water connecting landmasses](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Landmass 1] -- Bridge 1 --> B[Landmass 2]
    A -- Bridge 2 --> C[Landmass 3]
    B -- Bridge 3 --> C
    B -- Bridge 4 --> D[Landmass 4]
    C -- Bridge 5 --> D
    D -- Bridge 6 --> E[Landmass 5]
    D -- Bridge 7 --> F[Landmass 6]
    E -- Bridge 8 --> F
```

- The diagram represents a network of landmasses connected by bridges over water, resembling the classic Königsberg Bridge Problem.
- There are 6 landmasses (A to F) and 8 bridges connecting them.
- The central landmasses (B and C) are connected by two bridges (Bridge 3 and Bridge 5), forming a central loop.
- The outer landmasses (A, E, F) are connected to the central region via single bridges.

</details>
  

Part 2: For which values of m and n does the complete bipartite graph K_{m,n} have an Euler circuit? Euler path?

---

CLO 4: Apply graph theory concepts to compute network related metrics and develop solutions for computing applications related to the program.

Q 5: Consider the weighted directed graph G = (V, E) with V = {A, B, C, D, E, F} and the following edges (written in the format of (Initial vertex, Final vertex, Weight)): [Marks 5]  
(A, B, 4), (A, C, 2), (B, C, 1), (B, D, 5), (C, D, 8), (C, E, 10), (D, E, 2), (D, F, 6), (E, F, 3).  

Apply Dijkstra algorithm on the graph and determine the shortest distance from D to every other vertex. Show the complete Table depicting different iterations of the algorithm and how the weights are being updated at each step.

---

Q 6: A small town has a road network connecting several neighborhoods. The network can be represented as a graph where Vertices = neighborhoods and Edges = direct roads connecting neighborhoods. The network is as follows: [Marks 6]  
Vertices: A, B, C, D, E, F, G  
Edges: (A, B), (A, C), (B, C), (B, D), (C, E), (D, F), (E, F), (F, G)  

a. Identify any cut vertices in the network.  

b. Identify any cut edges in the network.  

c. Suppose neighborhoods D and F are under construction and closed, meaning all roads connected to them are removed. Determine the connected components of the remaining network.

---

Q 7: Definition (Complementary Graph): The complementary graph $\bar{G}$ of a simple graph $G$ has the same vertices as $G$. Two vertices are adjacent in $\bar{G}$ if and only if they are not adjacent in $G$. [Marks 6]  

a. Draw the complementary graph corresponding to $K_{2,3}$. (First draw $K_{2,3}$ and label the vertices and then draw complementary graph $\bar{K}_{2,3}$ with the same vertex labels)  

b. Draw the complementary graph corresponding to $C_5$

---

CLO 4:  

Q 8: Note Section CS-A, CS-B, CS-C, CS-D) must attempt part a and AI and SE must attempt part b. [Marks 5]  

a. A small company has 3 workers $W = \{Alice, Bob, Carol\}$ and 3 tasks $T = \{T1, T2, T3\}$. The following are however some constraints.

---

Spring 2025  
Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

- Alice cannot do Task T2.  
- Bob must do Task T1 or T3.  
- Carol cannot do Task T1.  

Use backtracking to find the first available two solutions. Show your working tree.  

b. Consider the following undirected weighted graph.  

Part 1: List the edges that are in the minimum spanning tree that Kruskal’s algorithm would find in the order that Kruskal’s algorithm would add them to the MST.  

Part 2: List the edges that are in the minimum spanning tree that Prim’s algorithm would find if it used vertex A as the root in the order that Prim’s algorithm would add them to the MST.  


![Undirected weighted graph with vertices A, B, C, D, E, F and weighted edges: A-B (1), A-D (12), A-E (7), B-C (4), B-D (6), B-E (15), C-D (14), C-F (10), D-E (18), E-F (8), D-F (5)](assets/fig_p04_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[A] -- 1 --> B[B]
    A -- 12 --> D[D]
    A -- 7 --> E[E]
    B -- 4 --> C[C]
    B -- 6 --> D
    B -- 15 --> E
    C -- 14 --> D
    C -- 10 --> F[F]
    D -- 18 --> E
    E -- 8 --> F
    D -- 5 --> F
```

- All edges are undirected; the diagram is an undirected weighted graph.
- Vertices: A, B, C, D, E, F.
- Edge weights are explicitly labeled on each connection.
- The graph is fully connected with 6 vertices and 11 edges.

</details>
  

Q 9: Definition (Graceful Tree): A tree with n vertices is called graceful, if its vertices can be labelled with integers 1,2,3, ..., n such that the absolute difference of the labels of adjacent vertices are all different. The vertices can be assigned the labels in any order. An example graceful tree is given below. [Marks 6]  


![Example graceful tree: vertices labeled 5, 4, 2, 3, 1 with edges: 5-4 (weight 1), 5-2 (weight 5), 2-3 (weight 3), 3-1 (weight 2)](assets/fig_p04_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    5 -- 1 --> 4
    5 -- 5 --> 2
    2 -- 3 --> 3
    3 -- 2 --> 1
    4 -- 4 --> 2
```

- Node labels: 5, 4, 2, 3, 1 (as per diagram)
- Edge weights: 5-4 (1), 5-2 (5), 2-3 (3), 3-1 (2), 4-2 (4)
- The node labeled "2" is visually filled in black, but this is not a structural property; it is a visual annotation.
- The diagram is undirected, so edges are bidirectional.

</details>
  

Determine if the trees below are graceful or not? If they are, try numbering its vertices so that the graceful property holds:  

(a)  

![Tree (a): a central vertex connected to three leaves, and one of the leaves connected to another leaf (a path of three vertices attached to a central vertex)](assets/fig_p04_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A --> B
    A --> C
    A --> D
    D --> E
```

- The central node `A` connects to three leaves: `B`, `C`, and `D`.
- Node `D` is further connected to another leaf `E`, forming a path of three vertices (`D`–`E`) attached to the central node.
- All edges are undirected and unweighted.

</details>
  

(b)  
*[Figure: Tree (b): a straight path of four vertices]*  

Spring 2025  
Department of Computer Science
