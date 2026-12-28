# 2026-fall

# National University of Computer and Emerging Sciences
Peshawar Campus

---

**CLO #4: Apply graph models and analytical techniques to contemporary computing applications and real-world networks.**

---

## 4. A university must schedule twelve laboratory sessions, A–L, in consecutive time slots on one day. A pair of sessions sharing students or instructors cannot run simultaneously. The conflicting pairs are:

A–B, A–C, A–D, A–I, A–L,  
B–C, B–D, B–G, B–H, B–J,  
C–D, C–E, C–F, C–G, C–H, C–I, C–J, C–K,  
D–H, D–K,  
E–F,  
F–J, F–K,  
G–H,  
H–L.

**Additional university rules:**
- Sessions E and I share specialized equipment and cannot run simultaneously.
- Session C must be scheduled in the first slot.
- Session D must take place strictly before session G.
- At most three sessions may be scheduled in any one slot.
- The total number of slots should be minimized.

**a.** Model the sessions as a conflict graph, including the equipment restriction. State which rules are not captured by ordinary proper vertex coloring.

**b.** Determine the chromatic number of the augmented conflict graph. Give a valid coloring and prove that fewer colors are impossible.

**c.** Determine the minimum number of time slots satisfying all the rules. Construct a valid schedule and prove optimality.

**d.** A student suggests the following four-slot allocation. Identify all violated rules and explain whether any four-slot schedule can satisfy every requirement.

| Slot | Sessions         |
|------|------------------|
| 1    | C, L             |
| 2    | B, F, I          |
| 3    | A, E, H, J, K    |
| 4    | D, G             |

[Time: 20 Min, Marks: 3 + 4 + 4 + 4]

---

## 5. Residual Graphs guarantees to give you correct value of max flow, no matter how long it takes. What will be the maximum number of steps the system might take in order to find max flow of the following graph using residual graph method?


![Directed graph with nodes S, u, v, t and edges S→u (150), S→v (100), u→t (100), u→v (5), v→t (150)](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    S -->|150| u
    S -->|100| v
    u -->|100| t
    u -->|5| v
    v -->|150| t
```

- Nodes: S (source), u, v, t (sink)
- All edges are directed with specified capacities
- The graph represents a flow network with source S and sink t

</details>


[Time: 5 Min, Marks: 7]

---

Fall 2026  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Graph Theory (MT3001)  
Sessional-II Exam  

Date: October 31st, 2026  
Course Instructor: Sanaa Jeehan  

Total Time (Hrs): 1  
Total Marks: 45  
Total Questions: 5  



Attempt all the questions.  

---

**CLO #2: Apply appropriate graph algorithms to solve computational and optimization problems.**  

**1.** Which of the following graphs contain an Euler path? Which contain an Euler circuit?  

a. $K_5$  

b. $K_4$  

c. $K_{5,7}$  

d. $K_{2,7}$  

[10 Minutes, 8 Marks]  

**2.** Explain why the given graph cannot have an Euler or Hamiltonian Path and cycle? What structural property directly implies absence of all 4?  


![A graph with 6 vertices: one central vertex connected to 5 outer vertices, and the 5 outer vertices form a pentagon with all diagonals drawn (i.e., a complete graph K5 on the outer vertices plus a central vertex connected to all five)](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    C1["Central Vertex"] 
    O1["Outer Vertex 1"]
    O2["Outer Vertex 2"]
    O3["Outer Vertex 3"]
    O4["Outer Vertex 4"]
    O5["Outer Vertex 5"]

    C1 --> O1
    C1 --> O2
    C1 --> O3
    C1 --> O4
    C1 --> O5

    O1 --> O2
    O2 --> O3
    O3 --> O4
    O4 --> O5
    O5 --> O1

    O1 --> O3
    O1 --> O4
    O2 --> O4
    O2 --> O5
    O3 --> O5
```

- The outer vertices form a complete graph K5 (all pairs connected).
- The central vertex is connected to each of the five outer vertices.
- The diagram is undirected and symmetric, forming a star-like structure with a pentagon and its diagonals at the center.

</details>
  

[Time: 5 Min, Marks: 5]  

---

**CLO #3: Analyze the complexity and suitability of different approaches for solving graph-based problems.**  

**3.** A security robot must patrol a facility containing nine checkpoints, A–I, connected by bidirectional corridors, as shown in the graph below. The robot starts and finishes at checkpoint A. Management wants to avoid repeating checkpoints or corridors unnecessarily.  

a. Two engineers propose different strategies: one requires the robot to visit every checkpoint exactly once, while the other requires it to traverse every corridor exactly once. Determine the feasibility of both strategies using appropriate graph-theoretic concepts. Justify your conclusions.  

b. Management decides that both requirements must be satisfied simultaneously. Determine whether this is possible. If not, find the minimum number of corridors that must be removed to make it possible, without disconnecting any checkpoint. Justify your solution.  


![A graph with 9 labeled vertices: A, B, C, D, E, F, G, H, I, and edges connecting them in a complex network. A is connected to L, K, B, and J. L is connected to A, K, and B. K is connected to A, L, B, H, and I. B is connected to A, L, K, C, D, E, F, G, H, I, J. J is connected to B, C, D, E, F, G, H, I. C is connected to B, J, D. D is connected to B, J, C, E, I. E is connected to B, J, D, F, I. F is connected to B, J, E, G, I. G is connected to B, J, F, H, I. H is connected to K, B, J, G, I. I is connected to K, B, J, D, E, F, G, H. L is an additional vertex connected to A, K, and B.](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A --> L
    A --> K
    A --> B
    A --> J
    L --> A
    L --> K
    L --> B
    K --> A
    K --> L
    K --> B
    K --> H
    K --> I
    B --> A
    B --> L
    B --> K
    B --> C
    B --> D
    B --> E
    B --> F
    B --> G
    B --> H
    B --> I
    B --> J
    J --> B
    J --> C
    J --> D
    J --> E
    J --> F
    J --> G
    J --> H
    J --> I
    C --> B
    C --> J
    C --> D
    D --> B
    D --> J
    D --> C
    D --> E
    D --> I
    E --> B
    E --> J
    E --> D
    E --> F
    E --> I
    F --> B
    F --> J
    F --> E
    F --> G
    F --> I
    G --> B
    G --> J
    G --> F
    G --> H
    G --> I
    H --> K
    H --> B
    H --> J
    H --> G
    H --> I
    I --> K
    I --> B
    I --> J
    I --> D
    I --> E
    I --> F
    I --> G
    I --> H
```

- All edges are undirected; the Mermaid syntax uses directed arrows for representation, but the graph is undirected as per the description.
- Vertex L is connected only to A, K, and B — no other connections.
- The graph is dense, with vertex B and J having high connectivity.

</details>


[Time: 15 Min, Marks: 5 + 5]  

Fall 2026  
Department of Computer Science
