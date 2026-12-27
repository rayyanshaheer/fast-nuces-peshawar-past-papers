# 2026-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Data Structures (CS2001)  
**Date:** 21st December 2026  
**Course Instructor(s):** Samin Ahmed / Waqas Ali  
**Final Exam**  
**Total Time (Hrs):** 3  
**Total Marks:** 100  
**Total Questions:** 6  


---

Attempt all the questions.

## CLO 1: Demonstrate basic concepts of data structure and algorithms.

### Q1:  
An emergency response center keeps its active dispatch zones in an AVL tree. Each zone is stored using its Zone Priority ID as the key. Because an AVL tree always stays balanced, dispatchers can find a zone and send an ambulance in quick time. The tree below shows the currently active zones (each node is a Zone Priority ID):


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

- This is a binary search tree (BST) structure, not explicitly stated as AVL, but visually balanced.
- All nodes are labeled with integers; edges are unweighted and directed from parent to child.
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

### Q2:  
The Civil Aviation Authority of Pakistan runs one-way direct flights between major cities. The directed, unweighted graph below shows these flights, starting from Peshawar:  
[15]

---

Fall 2026  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  


![Directed graph of cities with edges representing flights](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    Peshawar --> Islamabad
    Peshawar --> Lahore
    Peshawar --> Quetta
    Islamabad --> Gilgit
    Islamabad --> Lahore
    Quetta --> Lahore
    Quetta --> Sukkur
    Lahore --> Gilgit
    Lahore --> Sukkur
    Gilgit --> Skardu
    Gilgit --> Multan
    Multan --> Skardu
    Multan --> Lahore
    Sukkur --> Multan
    Sukkur --> Karachi
    Karachi --> Multan
    Karachi --> Skardu
```

- Nodes represent cities: Peshawar, Islamabad, Lahore, Quetta, Gilgit, Sukkur, Multan, Karachi, Skardu.
- Directed edges represent one-way flights between cities.
- The graph is a directed network with no edge weights or labels.

</details>


A route planner needs the fewest flights (hops) from Peshawar to every other city it can reach. Do the following:

a. Choose Breadth-First Search (BFS) or Depth-First Search (DFS) to find the fewest flights from Peshawar to every other city. Explain why your choice always gives the shortest path in this unweighted graph and the other does not.  
[3]

b. Perform your search from Peshawar using the right data structure (Queue or Stack). At each step, show the data structure, the visited cities, and each city’s parent (the city it was reached from). Break ties alphabetically by city name.  
[7]

c. Redraw the graph with only the cities and directed edges that your search used from Peshawar.  
[2]

d. The graph you obtained from part c, which other data structure does it resemble? Give at least two properties that confirm that this graph is that data structure and check each one on your graph. Also state whether your graph includes every city from the original graph.  
[3]

---

**CLO 2: Evaluate different data structures in terms of memory complexity and time.**

**Q3:** A food delivery app stores the IDs of active orders in a hash table, so the support team can find any order instantly. All order IDs end in 0 or 5. The developers made these choices:  
- Table size 25, with $h(x) = x \bmod 25$  
- Collisions are handled with linear probing  
- When an order is delivered, its slot is set back to $-1$ (empty)  
- The table is rehashed only when an insert fails  

Do the following:

a. Evaluate $h(x) = x \bmod 25$ for these IDs. Explain what went wrong and how many different slots can an ID hash to? Suggest a better table size and explain why it helps.  
[4]

b. Using three order IDs of your own, show that after one order is delivered, searching for an order that is still in the table can wrongly report "not found". Explain why this happens, and suggest a fix that still uses linear probing.  
[5]

c. As the table fills up, searches for IDs that are not in the table slow down much faster than searches for IDs that are. Explain why.  
[4]

d. Is "rehash only when an insert fails" a good rule? Compare it with rehashing when the table is 70% full. Then explain why one rehash is slow but inserts are still fast on average.  
[4]

e. The manager wants a screen that always shows the 10 lowest order IDs. Is the hash table a good fit for this? Explain, and suggest a better structure from the course.  
[3]

---

**CLO 3: Design appropriate data structures to solve real world problems related to the program.**

**Q4:** Ali has a deck of $n$ cards. He repeats the following two steps, in order:  

(i) Put the top card of the deck on top of a pile on the table,  

(ii) Move the top card of the deck to the bottom of the deck.  
He stops as soon as the deck is empty. Design and implement the following function to find the  

Fall 2026  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

final pile:  
void cardDeck(Stack s, Queue q, int *cards, int n);  

- cards is an array of size n. The deck is stored in it from index 0 to n-1, index 0 is the top card.  
- s and q are empty. Use them as needed.  
- Store the final pile in cards, from top to bottom.  

You are only allowed to use isempty(), push(x), pop(), top() functions from the Stack class and the isempty(), front(), enQueue(x), deQueue() functions from the Queue class. pop() and deQueue() return nothing, so read the value with top() or front() first. Do not write your own stack or queue class, and do not use anything from std:: (such as std::stack or std::queue).  

Consider the following Example:  

| Step             | Deck (top to bottom) | Pile (top to bottom) |
|------------------|----------------------|----------------------|
| Start            | 1 2 3 4 5 (Input)    | empty                |
| Put 1 on pile    | 2 3 4 5              | 1                    |
| Move 2 to bottom | 3 4 5 2              | 1                    |
| Put 3 on pile    | 4 5 2                | 3 1                  |
| Move 4 to bottom | 5 2 4                | 3 1                  |
| Put 5 on pile    | 2 4                  | 5 3 1                |
| Move 2 to bottom | 4 2                  | 5 3 1                |
| Put 4 on pile    | 2                    | 4 5 3 1              |
| Move 2 to bottom | 2                    | 4 5 3 1              |
| Put 2 on pile    | empty                | 2 4 5 3 1 (Output)   |

CLO 4: Determine bugs in programs and recognize required operations with data structures.  

Q5: Consider the following code to calculate the height of a tree:  
```cpp
int height(Node* root) {
    if (root == nullptr) return -1;
    if (height(root->left) > height(root->right))
        return 1 + height(root->left);
    else
        return 1 + height(root->right);
}
```

This function returns the correct height, but it becomes very slow on larger trees. Consider the following tree:  


![Binary tree with root 100, left child 50 (with children 32 and 75), right child 150](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[100] --> B[50]
    A --> C[150]
    B --> D[32]
    B --> E[75]
```

- Root node is 100 with left child 50 and right child 150.
- Node 50 has left child 32 and right child 75.
- All nodes are leaf nodes except 100 and 50.
- Handwritten annotation "44ms!" is ignored per instructions.

</details>


a. Analyze the code by tracing every call to height() on the tree above, starting from the root node.  

Fall 2026  
Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

b. Determine how many times is height called on node 75? [3]  

c. Diagnose the cause of the slowdown? Identify the problematic part in the code. [3]  

d. Debug the function and write a corrected version that finds the height of a binary tree efficiently. [4]  

Q6: A network router keeps queued packets in a min-heap keyed on priority class (a smaller value is forwarded first). The heap is stored in array heap with the root at index 1, and size holds the number of packets. A junior developer wrote deleteMin() as follows: [15]  

```cpp
int deleteMin() {
    int minItem = heap[1];
    int last = heap[size]; size--;
    int hole = 1;
    while (2 * hole <= size) {
        int child = 2 * hole;
        if (heap[child] >= last) break;
        heap[hole] = heap[child];
        hole = child;
    }
    heap[hole] = last;
    return minItem;
}
```

Current heap:  

| Index | 1  | 2  | 3  | 4  | 5  | 6  |
|-------|----|----|----|----|----|----|
| Priority | 2  | 5  | 9  | 8  | 6  | 10 |

| Index | 7  | 8  | 9  | 10 | 11 | 12 |
|-------|----|----|----|----|----|----|
| Priority | 15 | 14 | 16 | 13 | 20 | 12 |

a. Trace this code on the heap above and show the array it produces. [6]  

b. Analyze the resulting array to decide whether it is a valid min-heap? If not, name every parent-child pair (indices and keys) that violates the heap order property. [4]  

c. Determine the bugs in the code and state why they occur. [5]  

The End  

Fall 2026  
Department of Computer Science
