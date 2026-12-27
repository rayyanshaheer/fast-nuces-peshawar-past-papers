# 2023

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:**  
**Program:** BS (CS, AI)  
**Semester:** Fall 2023  
**Time Allowed:** 3:00 hour  
**Course:** Discrete Structures  
**Examination:** Final  
**Weight:** 55%  
**Total Marks:** 62  
**Date:** Dec, 2023  
**Instructor:** Dr. Nouman Azam  

---

## NOTES:
1. Attempt all questions.

---

### 1. Suppose the domain of the Q(x,y,z) consists of the triplets x,y,z where x = {0, 1, 2}, y = z = {0, 1}. Write out these propositions using conjunction, disjunction and negation. (Points 9, CLO 1)
a. ∀y Q(0,y,0) =  

b. ∃x Q(x,1,1) =  

c. ∃z ¬Q(0,0,z) =  

---

### 2. Consider the poset ({1, 2, 3, 4, 5, 6, 10, 12, 15, 20, 30, 60}, | ), where | is the divides relation. (Points 9, CLO 2)
a) Draw the Hasse diagram for the given poset.  
b) Determine the minimum and maximum in the Hasse diagram.  
c) Find the least and greatest in the Hasse diagram.  

---

### 3. Circular Graphs (Points 9, CLO 3)
a) Draw a circular graph for the graph represented by set of vertices = {a,b,c,d}, set of edges = {(a,b), (c,d), (a,c), (b,d)}.  
b) A circular graph has 199 chords which are parallel to each other. How many vertices and edges will be there in the corresponding graph.  
c) Draw a circular graph corresponding to the adjacency matrix below

|     | a | b | c | d |
|-----|---|---|---|---|
| a   | 0 | 1 | 1 | 1 |
| b   | 1 | 0 | 0 | 1 |
| c   | 1 | 0 | 0 | 1 |
| d   | 1 | 1 | 1 | 0 |

---

### 4. We need to schedule the final exam using the least number of time slots for the courses named as A, B, C, D, E. Moreover, we are given that there are no common students in the courses D & E, A & B, A & C, C & D. There are however common students in the remaining combination of the courses. Using Graph coloring, show the minimum number of time slots that are needed to conduct the exam. (Points 3, CLO 3)

---

### 5. Construct the following (Points 6, CLO 3)
a) Adjacency matrix representing K₆  
b) Incidence matrix representing K₁,₃

---

Discrete Structure Final  
Page 1

<!-- page 2 -->

6. An edge coloring of a graph is an assignment of colors to edges so that edges incident with a common vertex are assigned different colors. Use edge coloring to color the following graphs (Points 6, CLO 3)  
a. $K_6$  

b. $C_6$

7. Using Dijkstra algorithm, find the minimum path from node d to all other nodes. Show all the steps and the tables. (Points 5, CLO 3)  

![Graph with nodes a, b, c, d, e, f, g, z and weighted edges: a-b=4, a-c=3, b-c=2, b-d=5, c-d=3, d-e=1, d-f=5, e-g=5, f-g=2, f-z=7, g-z=4](assets/fig_p02_01.png)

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

- Nodes: a, b, c, d, e, f, g, z
- All edges are undirected in visual representation, but Mermaid uses directed arrows for clarity; weights are preserved.
- The graph is a weighted undirected graph with 8 nodes and 11 edges.

</details>


8. Consider the graph below (Points 6, CLO 4)  

![Graph with nodes a, b, c, d, e and weighted edges: a-b=1, a-e=2, a-c=4, b-e=3, b-d=3, c-d=1, c-e=3, d-e=2](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    a---|1|b
    a---|2|e
    a---|4|c
    b---|3|e
    b---|3|d
    c---|1|d
    c---|3|e
    d---|2|e
```

- Nodes: a, b, c, d, e
- All edges are undirected and weighted as shown.
- The graph is a complete graph on 5 nodes with specified edge weights.

</details>
  
a) Use Prim’s algorithm to find a minimum spanning tree for the given weighted graph. (The starting edge should be (c,d))  
b) Use Kruskal algorithm to find a minimum spanning tree for the given weighted graph (The starting edge should be (c,d))

9. Compute the values of the following. (Points 6, CLO 4)  
a) Prefix Notation: $\cap \{a\} \cup \{a,b\} \cap \{a,b,c\} \{d,e,a,b\}$  
b) Postfix Notation: $\{2,3,4\} \{3,4,5\} \{4,3,5,7\} \{2,3,4\} \cap \cap \cap$

10. Use backtracking to solve the following problems 3-Queens (show the computation even if there is no solution) (Points 3, CLO 4)

Good Luck

---

Discrete Structure Final  
Page 2
