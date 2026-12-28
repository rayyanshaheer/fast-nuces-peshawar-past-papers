# 2023-spring

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BSCS  
**Semester:** Spring-2023  
**Time Allowed:** 1:00 hour  
**Course:** MT3001 - Graph Theory  
**Examination:** Sessional-I  
**Total Marks:** 40   **Weightage:** 15%  
**Date:** 13 March 2023  
**Instructor:** Dr. Usman Abbasi / Sanaa Jeehan  

---

**NOTE:** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question.

---

## 1. 
If 10 people each shake hands with each other, how many handshakes took place? Relate the problem to graphs and solve it using theorems/formulas.

[CLO 1: 6 Marks]

---

## 2. 
A bridge builder has come to Königsberg and would like to add bridges so that it is possible to travel over every bridge exactly once. How many bridges must be built? Draw the final shape of the graph. (The original problem is shown in the given graph.)


![Figure 1: Graph with vertices A, B, C, D and multiple edges between A-B, A-C, A-D, B-C, B-D, C-D](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[A] -- -- B[B]
    A -- -- C[C]
    A -- -- D[D]
    B -- -- C
    B -- -- D
    C -- -- D
```

- The diagram shows a complete graph with 4 vertices: A, B, C, D.
- Multiple edges are present between A-B, A-C, A-D, B-C, B-D, and C-D.
- Vertex labels are clearly marked as A, C, D, and E (note: E is labeled at the bottom, possibly intended as B, but as per visual, it is labeled E; however, the original caption mentions B, so this may be a labeling discrepancy in the image).
- The image appears to be a hand-drawn graph with curved and straight edges, but the structure is a multigraph with multiple edges between the same pairs of vertices.

</details>


[CLO 2: 6 Marks]

---

## 3. 
Edward has just finished his brand-new house. The floor plan is shown below:


![Figure 2: Floor plan with rooms labeled A, B, C, D, E, F and doorways between them](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A --> B
    B --> C
    B --> D
    B --> E
    B --> F
    C --> D
    D --> E
    E --> F
    F --> A
```

- Nodes A, B, C, D, E, F represent rooms in the floor plan.
- Directed edges represent doorways or accessible paths between rooms.
- The diagram is a simplified representation of the connectivity shown in the figure, ignoring handwritten annotations.

</details>


a. Edward wants to give a tour of his new pad to his friend. Is it possible for them to walk through every doorway exactly once? If so, in which rooms must they begin and end the tour? Explain.

[CLO 2: 6 Marks]

b. Is it possible to tour the house visiting each room exactly once (not necessarily using every doorway)? Explain.

[CLO 2: 4 Marks]

---

## 4. 
Construct 6 random spanning trees from a K5 graph with vertex labels a, b, c, d, e.

[CLO 3: 6 Marks]

<!-- page 2 -->

5. A Garbage truck in Figure 3 needs to clean every street and get back to its original location. Help it find the shortest route for this. How can you relate this to Euler Path?


![Grid of 4x4 streets with garbage truck at bottom-right corner, labeled "One Unit Step" with arrows indicating direction](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Garbage Truck] -->|One Unit Step| B[Bottom-Right Corner]
    B -->|One Unit Step| C[Adjacent Grid Point]
    C -->|Grid Path| D[4x4 Grid of Streets]
```

- The diagram shows a 4x4 grid of streets (4 rows, 4 columns of blocks), forming 5 horizontal and 5 vertical lines.
- A garbage truck is positioned at the bottom-right corner intersection (coordinate (5,5) if counting from (1,1) at bottom-left).
- Two arrows labeled "One Unit Step" indicate movement: one upward along the vertical line, and one leftward along the horizontal line.
- The grid is composed of 16 rectangular blocks (4x4), with intersections at integer coordinates from (1,1) to (5,5).

</details>


Figure 3

[CLO 3: 6 Marks]

6. Infer whether the graph shown in Figure 4 is a directed acyclic graph or not? If yes, what is its topological order? If not, what is the reason?


![Directed graph with nodes A, B, C, D, E, F, G and edges: A→B, B→C, B→D, B→E, C→E, D→E, F→E, G→D](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A --> B
    B --> C
    B --> D
    B --> E
    C --> E
    D --> E
    F --> E
    G --> D
```

- Nodes: A, B, C, D, E, F, G
- All edges are directed as specified; no weights or labels on edges.
- Node E has multiple incoming edges (from B, C, D, F).

</details>


Figure 4

[CLO 3: 6 Marks]
