# 2022

National University  
of Computer & Emerging Sciences FAST Peshawar Campus  

Name: _________________  
Program: BS (CS)  
Semester: Fall – 2022  
Time Allowed: 3:00 hour  
Course: Discrete Structures  
Examination: Final  
Weight 50%   Total Marks: 53  
Date: Dec, 2022  
Instructor: Dr. Nouman Azam  

NOTES:  

1. Attempt all questions.  


![Graph with 10 vertices arranged in two rows, forming a zigzag pattern with crossing edges; top row has 5 vertices, bottom row has 5 vertices, connected by edges forming diamond-like shapes with some diagonal crossings](assets/fig_p01_01.png)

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
    A5[Top5] --- B5
    A5 --- B6[Bottom6]
    B1 --- A2
    B2 --- A3
    B3 --- A4
    B4 --- A5
    B5 --- A1
    B6 --- A2
```

- The graph consists of 10 vertices: 5 labeled Top1 to Top5 (top row), and 6 labeled Bottom1 to Bottom6 (bottom row). However, visually, there are only 5 bottom vertices — this suggests Bottom6 may be a mislabel or artifact; the diagram shows 5 bottom nodes.
- Edges form a zigzag pattern with diamond-like structures and crossing diagonals (e.g., Top1 to Bottom2, Bottom1 to Top2).
- The structure is undirected, with each top vertex connected to two bottom vertices, and each bottom vertex connected to two top vertices, forming a ladder-like or zigzag chain with crossings.

</details>
  

1. Graph basics (Points 2*5 = 10) [CLO 3]  
   a) Determine the chromatic number of the graph shown above.  
   b) What are the possible values for the chromatic number of a graph with 1000 vertices and one edge.  
   c) A circular graph has 199 chords which are parallel to each other. How many vertices and edges will be there in the corresponding graph.  
   d) Draw a circular graph corresponding to the adjacency matrix below  

   |     | a | b | c | d |  
   |-----|---|---|---|---|  
   | a   | 0 | 1 | 1 | 1 |  
   | b   | 1 | 0 | 0 | 1 |  
   | c   | 1 | 0 | 0 | 1 |  
   | d   | 1 | 1 | 1 | 0 |  

   e) Compute the degrees of the individual vertices in the graph above in part (a)  

2. Construct the following (Points 2*4 = 8) [CLO 3]  
   a) Adjacency matrix representing K₆  
   b) Adjacency matrix representing Q₃  
   c) Incidence matrix representing C₄  
   d) Incidence matrix representing K₁₃  

3. How many connected components are there in the graph with 1000 vertices (Points 2*4 = 8) [CLO 3]  
   a) Having one edge which is not a loop.  
   b) Having two edges which are not loops and are between two distinct pair of vertices.  
   c) Having 3 edges, assuming that the graph is a simple graph with no circuits. Moreover, the maximum length of any path in the graph is 1.  
   d) Having 1 simple circuit of length 10 and no other edges. Moreover, assume that the graph is a simple graph  

4. An edge coloring of a graph is an assignment of colors to edges so that edges incident with a common vertex are assigned different colors. Use edge coloring to color the following graphs (Points 2*2 = 4) [CLO 3]  

Discrete Structure Final  
Page 1

<!-- page 2 -->

**Note:** I am talking about edges and not vertices. If you colored the vertices you receive zero.

---

5. Consider the weighted graph shown below. Use the Dijkstra algorithm to find the minimum path between f and a. (Points 5) [CLO 4]


![Weighted graph with vertices a, b, c, d, e, f, g, z and weighted edges](assets/fig_p02_01.png)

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
    c -->|6| e
    d -->|5| f
    e -->|5| g
    f -->|2| g
    f -->|7| z
    g -->|4| z
```

- All edges are undirected (as implied by the diagram's symmetric layout and lack of arrows).
- Edge weights are labeled directly on the edges.
- The graph is connected with 8 vertices: a, b, c, d, e, f, g, z.

</details>


Hint: I need:

1. A table which shows the application of the Dijkstra algorithm.
2. The minimum path
3. The minimum distance

6. Consider the graph in Question 5, construct the minimum spanning tree of the graph using (Points 2 * 2 = 4) [CLO 4]  
a) Prim's algorithm (show me the final table)  
b) Using Kruskal's algorithm (show me the final table)

7. How many cut edges and cut vertices are there in the following graphs. First draw the graphs and then show the cut edges and cut vertices (Points 2*2 = 4) [CLO 4]  
a) $C_n$  
b) $K_{3,3}$

8. Use backtracking to solve the problems of (Points 2*2 = 4) [CLO 4]  
a) 5-Queens  
b) Find the subset, if it exists, of the set $\{27, 24, 19, 14, 11, 8\}$ with a sum of 41.


![Graph with vertices a, b, c, d, e, f, g, h, i and edges](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    a --- b
    a --- c
    a --- i
    b --- c
    b --- h
    c --- d
    c --- g
    d --- e
    e --- f
    i --- h
    i --- g
    h --- g
    h --- e
    g --- e
    g --- f
    e --- f
```

- The graph is undirected, with all edges represented as bidirectional connections.
- Nodes are labeled with lowercase letters: a, b, c, d, e, f, g, h, i.
- All edges are simple (no multiple edges or loops) and unweighted.

</details>


9. Consider the graph above, determine if the graph has (Points 2*2 = 4) [CLO 4]  
a) Euler circuit, if yes, construct it and show it  
b) Hamilton circuit, if yes, construct it and show it

10. Use backtracking to solve the following problems 3-Queens (show the computation even if there is no solution) (Points 2) [CLO 4]

Good Luck

---

Discrete Structure Final

Pag
