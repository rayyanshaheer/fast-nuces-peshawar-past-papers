# 2026-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  

d. Considering the conflict in part (c), which implementation would you finally choose for this waiting list, and why? Explain which requirement (fast direct access, easy insertion/deletion, or low memory use) matters most in this situation.  
[2]  

CLO 4: Determine bugs in programs and recognize required operations with data structures.  

Q3: You are given two sorted singly linked lists (non-circular). Complete the function below so that it:  
[10]  

a. Merges both lists in-place into a single sorted linked list and preserves the order of the duplicates. Do not create any new nodes. Reuse the existing nodes by rearranging their next pointers only.  
[7]  

b. Converts the merged list into a circular singly linked list.  
[2]  

c. Return the head of the final circular merged list.  
[1]  

The prototype of the function is given as:  

```cpp
Node* mergeAndMakeCircular(Node* head1, Node* head2);
```

Consider the following two lists are passed to the function:  


![Two sorted singly linked lists: 1 → 3 → 5 and 2 → 4 → 6](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[1] --> B[3]
    B --> C[5]
    D[2] --> E[4]
    E --> F[6]
```

- Two separate singly linked lists are shown: `1 → 3 → 5` and `2 → 4 → 6`.
- Each node contains a value and a pointer (represented by the dot) to the next node.
- The lists are sorted in ascending order.
- No connections exist between the two lists.

</details>
  

The returned merged circular linked should be as follows:  


![Circular singly linked list: 1 → 2 → 3 → 4 → 5 → 6, with tail pointing back to head](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[1] --> B[2]
    B --> C[3]
    C --> D[4]
    D --> E[5]
    E --> F[6]
    F --> A
```

- Circular singly linked list with 6 nodes: 1 → 2 → 3 → 4 → 5 → 6 → 1.
- Each node contains a data value and a pointer to the next node.
- The last node (6) points back to the first node (1), forming a cycle.

</details>
  

The End  

Fall 2026  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

```cpp
void main()
{
    Node* head = nullptr;
    Node* previous = nullptr;
    func(root, head, previous);
    // suppose the address of root passed here is 0x10.
}
```

After the complete dry-run, answer the following questions:  

a. How many total recursive calls were made?  

b. Re-draw the tree with final updated pointers.  

c. Briefly explain what is the purpose of the code.  

d. Does this code also sort data, if (yes/no)? give reason.  


![Binary Search Tree diagram with root at 0x10 (value 100, left child 0x20, right child 0x30); node 0x20 (value 50, left child 0x40, right child 0x50); node 0x30 (value 150, left and right children nullptr); node 0x40 (value 32, left and right children nullptr); node 0x50 (value 75, left and right children nullptr). Handwritten note "n x 2 + 1" appears above the tree.](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Root Address=0x10] -->|0x20| B[0x20]
    A -->|0x30| C[0x30]
    B -->|0x40| D[0x40]
    B -->|0x50| E[0x50]
    C -->|nullptr| F[nullptr]
    C -->|nullptr| G[nullptr]
    D -->|nullptr| H[nullptr]
    D -->|nullptr| I[nullptr]
    E -->|nullptr| J[nullptr]
    E -->|nullptr| K[nullptr]

    A[Root Address=0x10] -->|100| A
    B[0x20] -->|50| B
    C[0x30] -->|150| C
    D[0x40] -->|32| D
    E[0x50] -->|75| E
```

- Node labels include memory address, value, and child pointers (nullptr for leaves).
- Root node at 0x10 has value 100, left child 0x20, right child 0x30.
- All leaf nodes (0x40, 0x50, 0x30) have nullptr for both children.
- Handwritten note "n x 2 + 1" is ignored per instructions.

</details>
  

Figure 1: Binary Search Tree  

Note: The box for each node in the above tree contains the following information:  

| Node Address | Left Child Address | Node Value | Right Child Address |  
|--------------|--------------------|------------|---------------------|  
|              |                    |            |                     |  

The End  

Fall 2026  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

**Data Structures (CS2001)**  
Date: 23rd September 2026  
Course Instructor(s): Samin Ahmed / Waqas Ali  
Sessional-I Exam  
Total Time (Hrs): 1  
Total Marks: 30  
Total Questions: 3  



---

Attempt all the questions.

---

**CLO 1: Demonstrate basic concepts of data structure and algorithms.**

**Q1:** Write a function named `shift(int s)` that performs a circular right shift by $s$ positions on an array-based list of integers. Consider that the array has a fixed capacity of 10 elements, but it currently stores $n$ integers ($n \leq 10$). The remaining indexes past the first $n$ elements contain garbage values. The function should shift only the $n$ active elements to the right by $s$ positions, wrapping any elements that overflow past the end back to the beginning of the active section of the array.

For Example:


![Array: [1, 4, 6, 11, 3, 15, 8, 9, _, _](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
| 1 | 4 | 6 | 11 | 3 | 15 | 8 | 9 |   |   |
```

- The array is represented as a horizontal sequence of 10 cells.
- The first 8 cells contain the numbers: 1, 4, 6, 11, 3, 15, 8, 9.
- The last two cells are empty (blank), indicating missing values.
- All elements are separated by vertical lines, forming a single row grid.

</details>
]

The function call: `shift(3)` will shift the elements of the list 3 places to the right. The resultant array should be as follows:


![Array: [15, 8, 9, 1, 4, 6, 11, 3, _, _](assets/fig_p03_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
| 15 | 8  | 9  | 1  | 4  | 6  | 11 | 3  | _  | _  |
```

- The array consists of 10 cells, with the first 8 filled with integers: 15, 8, 9, 1, 4, 6, 11, 3.
- The last two cells are empty (represented by `_`), indicating missing or to-be-filled values.
- All elements are presented in a single row, left to right, in fixed-width boxes.

</details>
]

Note: You are not allowed to use index of the array to access its elements, use pointers instead. You only need to write the shift function itself, not the surrounding array list code.

---

**CLO 2: Evaluate different data structures in terms of memory complexity and time.**

**Q2:** You are building a simple app for a library to manage a waiting list of students for a popular book. Students can join the waiting list at any position (not just the end, since some requests are marked urgent by the librarian), and students often leave the list early if they find the book elsewhere. The librarian also frequently needs to check "who is 10th in line" by directly asking for that position number. The app will run on an old computer with very little memory, and the waiting list can grow very large during exam season.

You must choose either a Linear List (array-based list) or a Linked List to implement this waiting list, and justify your choice.

**a.** Briefly write general properties of a Linear (List) Data Structure.  
[1]

**b.** Compare how insertion and deletion would work in both implementations for this waiting list. For each one, explain the best, worst, and average case with a simple example (for instance, adding an urgent request in the middle vs. adding a normal request at the end).  
[4]

**c.** The librarian's need to instantly find "who is 10th in line" favors one data structure, while the concern about low memory favors the other. Explain which data structure gives faster access when jumping directly to a position, and which one uses memory more efficiently, using an example to support your answer.  
[3]

---

Fall 2026  
Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Data Structures (CS2001)  
**Date:** 29th October 2026  
**Course Instructor(s):** Samin Ahmed / Waqas Ali  

**Sessional-II Exam**  
**Total Time (Hrs):** 1  
**Total Marks:** 30  
**Total Questions:** 3  



---

Attempt all the questions.  

## CLO 1: Demonstrate basic concepts of data structure and algorithms.  

**Q1:** Write recursive functions for the following (ZERO credit for non-recursive solution):  
**[10]**  

a. To check whether a given binary tree is a binary search tree or not (the function should return true if it is, it should return false otherwise).  
**[6]**  

b. To count the number of nodes in a binary search tree.  
**[4]**  

## CLO 3: Design appropriate data structures to solve real world problems related to the program.  

**Q2:** Write a function `reverseOdd` that takes a queue of integers as a parameter, and the function modifies that queue, reversing the order of the odd integers in the queue while leaving the even integers in place. For example given this queue (rear to front):  

| 14 | 13 | 17 | 8 | 4 | 10 | 11 | 4 | 15 | 18 | 19 |  

calling the function would change it to:  

| 14 | 19 | 15 | 8 | 4 | 10 | 11 | 4 | 17 | 18 | 13 |  

**Note:** You must modify the original queue using only enqueue and dequeue operations. You are not allowed to use a second queue. However, you can use any other data structure to help you reorder the numbers.  

## CLO 4: Determine bugs in programs and recognize required operations with data structures.  

**Q3:** Dry-run the following code against the tree (shown in Figure 1) by visualizing / drawing its call stack. Your call stack should clearly show the values changed at each recursive call.  
**[10]**  

```cpp
void func( Node* node, Node* &head, Node* &previous)
{
    if (!node) return;
    func(node->left, head, previous);
    if (!previous)
        head = node;
    else
    {
        previous -> right = node;
        node -> left = previous;
    }
    previous = node;
    func(node->right, head, previous);
}
```  

---

Fall 2026  
Department of Computer Science
