# 2026-bilal-jan

National University of Computer and Emerging Sciences  
Peshawar Campus  

**Artificial Intelligence (AI2002)**  
**Adv. Artificial Intelligence (AI5001)**  
Date: 25th May 2026  
Course Instructor(s): Bilal Jan / Shahzeb Khan / Waqas Ali  

**Final Exam**  
Total Time (Hrs): 3  
Total Marks: 100  
Total Questions: 8  



---

Attempt all the questions.

**CLO 1: Summarize the notions of rational behavior and intelligent agents.**

**Q1:** Consider the following asymmetric zero-sum game tree. The root is a MAX node.  

![Game tree with root MAX, children MIN_1, MIN_2, MIN_3; MIN_1 has children MAX_A (3,5,-2) and MAX_B (8); MIN_2 has children (6), (1), (9); MIN_3 has child MAX_C (7,4)](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[MAX] --> B[MIN_1]
    A --> C[MIN_2]
    A --> D[MIN_3]
    B --> E[MAX_A]
    B --> F[MAX_B]
    E --> G[3]
    E --> H[5]
    E --> I[-2]
    F --> J[8]
    C --> K[6]
    C --> L[1]
    C --> M[9]
    D --> N[MAX_C]
    N --> O[7]
    N --> P[4]
```

- The root is a MAX node, with three children: MIN_1, MIN_2, and MIN_3.
- MIN_1 has two children: MAX_A (with leaves 3, 5, -2) and MAX_B (with leaf 8).
- MIN_2 has three direct leaf children: 6, 1, 9.
- MIN_3 has one child: MAX_C (with leaves 7, 4).
- All nodes are labeled as per the diagram, with leaf values in parentheses.

</details>


a. Assuming strict left-to-right node generation, execute Alpha-Beta pruning on this tree. State the final Minimax value at the root. Crucially, list out the terminal nodes that are never evaluated (completely pruned).  
[7]

b. Suppose player MIN discovers a cheat code: It can swap the positions of branch [MIN_1] and branch [MIN_3] before MAX even makes a move. If MIN executes this swap, trace how the Alpha-Beta pruning changes (again, evaluating left-to-right). Does this swap increase, decrease, or maintain the number of pruned nodes compared to part A? Prove it by listing the newly pruned nodes.  
[8]

**Q2:** Consider the following state-space tree where [S] is the start node and [G] is the goal node. The numbers inside the parentheses next to the nodes represent the heuristic value h(n) (estimated cost to the goal).  
[[FIGURE: 350,670,750,850 | State-space tree: Root [S] (15) branches to [A] (12), [B] (14), [C] (10). [A] branches to [D] (8), [E] (11). [D] branches to [J] (5), [K] (4). [E] branches to [L] (7). [B] branches to [F] (9), [G] (0). [F] branches to [M] (3). [C] branches to [H] (6), [I] (9). [H] branches to [N] (2). [I] branches to [O] (4).]]

Spring 2026  
Department of Computer Science
