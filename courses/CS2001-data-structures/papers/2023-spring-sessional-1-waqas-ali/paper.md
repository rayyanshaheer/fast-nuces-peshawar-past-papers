# 2023-spring

# National University of Computer & Emerging Sciences

---

**Program:** BS (CS/SE)  
**Semester:** Spring 2023  
**Time Allowed:** 1 hour  
**Course:** CS2001 - Data Structures  

**Examination:** Sessional-I  
**Marks:** 45, Weightage: 15  
**Date:** 13-03-2023  
**Instructor:** Waqas Ali  

---

**NOTE:** Attempt all questions.

---

## 1.  
Suppose that an array-based list of integers exists in memory i.e., the ArrayList class is already present. Write a function (named `resizeList`) that resizes the list to a new size, without losing any elements in the list. The new size should be the parameter of the function. If the new size is smaller than the current size, reduce the list to the new size. If the new size is larger than the current size, add the elements of the original list to the start of the new list. Your function should return `true` if the resize operation was successful, and `false` otherwise (e.g., if the new size is less than zero).

**Note:** Use of index is not allowed, you can only use pointers (ZERO credit for index based solution).

[CLO 3, 10 points]

---

## 2.  
Assume you are given a linked list of sorted integers. Create a function (called `sortedInsert`, has one integer parameter) that inserts a value into the linked list at its proper position while keeping the list sorted. The list can be in ascending or descending order, and your function must work for both. A separate function can be written to determine whether the linked list is sorted ascending or descending order. Consider that the linked list class is already present.

[CLO 3, 10 points]


![Linked list: 15 → 11 → 9 → 5 → 3](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[15] --> B[11]
    B --> C[9]
    C --> D[5]
    D --> E[3]
```

- The linked list is ordered in descending sequence: 15 → 11 → 9 → 5 → 3.
- The last node (3) has a null pointer (empty box), indicating the end of the list.
- The text below suggests inserting 8 between 9 and 5, which would maintain the descending order.

</details>


If we want to insert 8 into the above linked list, the correct position of 8 is between 9 and 5.

**Note:** You are not allowed to sort the list after insertion, you have to insert the value in its proper position.

---

## 3.  
Consider that the same operation (`sortedInsert` in question 2) needs to be performed on an array-based list and the fixed size of the list is not an issue. Comment on whether a linked list or an array-based list is better in this situation. Show, using an example, which one will require the least number of operations.

[CLO 2, 7 points]

---

## 4.  
In an array-based implementation of a stack, is it a good idea to insert (push) and delete (pop) only at index 0 of the array? Provide arguments and use an example to demonstrate (diagrammatically) whether it is a good or a bad idea.

[CLO 2, 8 points]

---

## 5.  
Create a function (named `hasLoop`) that determines whether or not a circular linked list contains a loop. If the circular linked list contains a loop, the function should return `true`; otherwise, it should return `false`. Every circular linked list contains a loop, which means that the last node points to the first node (head). This function should not detect such a loop; instead, it should detect whether the final node's next pointer is pointing to the final node itself or any other node other than the head node. Following are examples of a loop in a circular linked list.

[CLO 4, 10 points]


![Circular linked list: 3 → 5 → 7 → 11, with 11's next pointing back to 5](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[3] --> B[5]
    B --> C[7]
    C --> D[11]
    D --> B
```

- The diagram represents a circular linked list where the last node (11) points back to the second node (5), forming a loop.
- The first node (3) points to the second node (5), and there is no backward link from 3 to any previous node.
- All nodes are connected in sequence: 3 → 5 → 7 → 11 → 5 → ...

</details>


![Circular linked list: 3 → 5 → 7 → 11, with 11's next pointing back to 7](assets/fig_p01_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[3] --> B[5]
    B --> C[7]
    C --> D[11]
    D --> C
```

- The linked list consists of four nodes: 3 → 5 → 7 → 11.
- The last node (11) points back to node 7, forming a cycle.
- This is a circular linked list with the cycle starting at node 7.

</details>


![Circular linked list: 7 → 11, with 11's next pointing back to 7](assets/fig_p01_04.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[7 •] --> B[11 •]
    B --> A
```

- Nodes represent linked list elements with data and next pointer (dot).
- Directed edges indicate next pointers.
- The structure forms a circular linked list: 7 → 11 → 7.

</details>


---

********** The End **********
