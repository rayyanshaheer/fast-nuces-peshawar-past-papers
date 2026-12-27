# 2024-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Data Structures (CS2001)  
**Date:** 23rd September 2024  
**Course Instructor(s):** Waqas Ali / Qasim Jan  
**Sessional-I Exam**  
**Total Time (Hrs):** 1  
**Total Marks:** 30  
**Total Questions:** 3  

---

Attempt all the questions.  


---

## CLO 1: Understand basic concepts of data structure and algorithms.  

### Q1:  
You are given an array of integers. Write a function named `rearrangePosNeg` that rearranges the array so that positive and negative numbers alternate i.e., One positive number followed by a negative number and so on. The function should maintain the relative order of positive and negative numbers. For example, given the following array:  

| 4 | 2 | -1 | 5 | -3 | -6 |  

After calling `rearrangePosNeg`, the array should be:  

| 4 | -1 | 2 | -3 | 5 | -6 |  

**Note:** You must use pointers to traverse the array without using index-based operations. You are not allowed to use any extra arrays.  

---

## CLO 1: Understand basic concepts of data structure and algorithms.  

### Q2:  
Write a function named `mergeSortedLists` that merges two sorted linked lists into a single sorted linked list. For example, given the following two lists:  

**List 1:**  

![List 1: 1 → 2 → 7](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[1] --> B[2]
    B --> C[7]
```

- Nodes represent elements in a linked list: each box contains a value and a pointer (dot or blank).
- Arrows indicate the direction of the next pointer in the list.
- The last node (7) has an empty pointer field, indicating the end of the list.

</details>
  

**List 2:**  

![List 2: 3 → 6 → 8 → 12](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[3 •] --> B[6 •]
    B --> C[8 •]
    C --> D[12]
```

- Each node represents a linked list element with data and a pointer (•).
- The last node (12) has no next pointer, indicating the end of the list.
- The diagram shows a singly linked list: 3 → 6 → 8 → 12.

</details>
  

The resultant merged list should be:  

**Merged List:**  

![Merged List: 1 → 2 → 3 → 6 → 7 → 8 → 12](assets/fig_p01_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[1] --> B[2]
    B --> C[3]
    C --> D[6]
    D --> E[7]
    E --> F[8]
    F --> G[12]
```

- The diagram represents a singly linked list with nodes containing integer values and pointers to the next node.
- The sequence of values is: 1 → 2 → 3 → 6 → 7 → 8 → 12.
- Each node is depicted as a rectangle with the data value on the left and a dot (representing the pointer) on the right.
- The final node (12) has an empty pointer field, indicating the end of the list.

</details>
  

**Note:** Do not use additional data structures for storage. The function should handle lists of different lengths.  

---

Fall 2024  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**CLO 3: Design appropriate data structures to solve real world problems related to the program.**

**Q3:** Consider a linked list which may not be a valid circular linked list i.e., the last node’s next pointer might not point to the head node, it may be pointing to some other node in the list. Write a function named `findLengthOfCycle` that finds and returns the length of the cycle in the linked list. For example, given the following list:


![Diagram of a linked list with nodes A → B → C → D → E, and an arrow from E back to C, forming a cycle C → D → E → C](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A --> B
    B --> C
    C --> D
    D --> E
    E --> C
```

- The diagram represents a singly linked list with nodes A → B → C → D → E.
- A cycle is formed as node E points back to node C, creating a loop: C → D → E → C.
- All nodes are connected sequentially except for the backward edge from E to C.

</details>


In this case, the cycle includes three nodes C, D and E. Therefore, the length of the cycle is 3.

---

-------------------------- The End --------------------------

Fall 2024  
Department of Computer Science
