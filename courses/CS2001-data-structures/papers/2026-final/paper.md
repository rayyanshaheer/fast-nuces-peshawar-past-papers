# 2026-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**Data Structures (CS2001)**  
**Date:** 21st December 2026  
**Course Instructor(s):** Samin Ahmed / Waqas Ali  
**Final Exam**  
**Total Time (Hrs):** 3  
**Total Marks:** 100  
**Total Questions:** 6  

---

Roll No  
Section  
Student Signature  

---

Attempt all the questions.

**CLO 1: Demonstrate basic concepts of data structure and algorithms.**

---

**Q1:** An emergency response center keeps its active dispatch zones in an AVL tree. Each zone is stored using its Zone Priority ID as the key. Because an AVL tree always stays balanced, dispatchers can find a zone and send an ambulance in quick time. The tree below shows the currently active zones (each node is a Zone Priority ID):


![AVL tree with root 60, left child 30 (with children 15 and 45), right child 80 (with children 70 and 90). Node 15 has children 10 and 20. Node 45 has children 40 and 50. Node 40 has child 38. Node 50 has child 58. Node 70 has child 75.](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[60] --> B[30]
    A --> C[80]
    B --> D[15]
    B --> E[45]
    D --> F[10]
    D --> G[20]
    E --> H[40]
    E --> I[50]
    H --> J[38]
    I --> K[58]
    C --> L[70]
    C --> M[90]
    L --> N[75]
```

- Tree structure represents a binary search tree (BST) with root 60.
- All left children are smaller than parent; all right children are larger.
- Leaf nodes: 10, 20, 38, 58, 75, 90.

</details>


During a shift change, Zone 70 handles its last emergency call and goes offline. It must be removed from the tree right away so that lookups stay fast.

a. Apply the BST deletion rule to remove Zone 70 and draw the resulting tree.  
[2]

b. Calculate the balance factors of the affected nodes. Then name the Zone Priority ID (node) that is now unbalanced and breaks the AVL rule.  
[2]

c. List all the rotation(s) needed to balance the tree again at this node.  
[2]

d. Explain why these rotation(s) are needed instead of the other rotation types. Base your answer on the shape of the subtrees.  
[4]

e. Do the rotations one step at a time and draw the tree after each step. For each step, state the rotation type, the Zone Priority ID where it is applied, and the new balance factors.  
[10]

**OR**

Complete these two C++ rotation functions that rebalance the tree:  
```cpp
ZoneNode* leftRotation(ZoneNode* unbalancedZone) { ...... }
ZoneNode* rightRotation(ZoneNode* unbalancedZone) { ...... }
```

---

**Q2:** The Civil Aviation Authority of Pakistan runs one-way direct flights between major cities. The directed, unweighted graph below shows these flights, starting from Peshawar:  
[15]

---

Fall 2026  
Department of Computer Science
