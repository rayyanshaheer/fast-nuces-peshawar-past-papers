# 2023-fall-sessional-2

**Program:** BS (SE/AI)  
**Semester:** Fall 2023  
**Time Allowed:** 1 hour  
**Course:** CS2001 - Data Structures  
**Examination:** Sessional-II  
**Marks:** 30, Weightage: 15  
**Date:** 11-11-2023  
**Instructor:** Waqas Ali  

---

**NOTE:** Attempt all questions.

---

### 1. Write code for Enqueue and Dequeue operations using Array data structure. The code must have all necessary checks for overflow and underflow in both the functions. Consider that you do not have access to a variable that counts the number of elements in the array i.e., provide a solution that does not have such variable. Only a pointer based solution is acceptable (No indices should be used).

[CLO 1, 10 points]

---

### 2. Consider an empty AVL tree. Perform the following sequence of insertions and deletions (in the order given below) and after each insertion/deletion perform rotations to fix the balance when required.

Insert 66, 84, 44, 38, 40  
Delete 84  
Insert 35, 70, 42, 50  
Delete 38  

Note: Show each step of the process otherwise points will be deducted.

[CLO 2, 10 points]

---

### 3. Assume that a binary tree with integer info exists in memory. Create a recursive function that counts and returns the number of nodes whose info (value) is a divisor of the root node's info (value).

For example, in the following binary tree, nodes with info 2, 4, 6, and 12 satisfy the condition specified in the question, hence the function should return 4 in this situation.


![Binary tree with root 24, left child 15 (with children 2 and 22, where 22 has child 12), right child 4 (with children 6 and 10)](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[24] --> B[15]
    A --> C[4]
    B --> D[2]
    B --> E[22]
    E --> F[12]
    C --> G[6]
    C --> H[10]
```

- Root node is 24 with left child 15 and right child 4.
- Node 15 has children 2 and 22; node 22 has child 12.
- Node 4 has children 6 and 10.
- All edges are directed downward, indicating parent-to-child relationships.

</details>


Note: Use of an external count variable is not allowed.

[CLO 3, 10 points]

---

********** The End **********
