# 2026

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


![Array: [1, 4, 6, 11, 3, 15, 8, 9, _, _](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
| 1 | 4 | 6 | 11 | 3 | 15 | 8 | 9 |   |   |
```

- The array is presented as a horizontal sequence of 10 boxes.
- The first 8 boxes contain the numbers: 1, 4, 6, 11, 3, 15, 8, 9.
- The last two boxes are empty, indicating missing values.
- All elements are aligned in a single row, with consistent spacing and borders.

</details>
]

The function call: `shift(3)` will shift the elements of the list 3 places to the right. The resultant array should be as follows:


![Array: [15, 8, 9, 1, 4, 6, 11, 3, _, _](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
| 15 | 8  | 9  | 1  | 4  | 6  | 11 | 3  | _  | _  |
```

- The array is represented as a horizontal sequence of 10 boxes.
- The first 8 boxes contain the numbers: 15, 8, 9, 1, 4, 6, 11, 3.
- The last two boxes are empty (denoted by `_`).
- All elements are separated by vertical lines, forming a single row.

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

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Data Structures (CS2001)  
**Sessional-II Exam**  

Date: 29th October 2026  
Course Instructor(s): Samin Ahmed / Waqas Ali  
Total Time (Hrs): 1  
Total Marks: 30  
Total Questions: 3  



---  

Attempt all the questions.  

## CLO 1: Demonstrate basic concepts of data structure and algorithms. [10]  

**Q1:** Write recursive functions for the following (ZERO credit for non-recursive solution):  

a. To check whether a given binary tree is a binary search tree or not (the function should return true if it is, it should return false otherwise). [6]  

b. To count the number of nodes in a binary search tree. [4]  

## CLO 3: Design appropriate data structures to solve real world problems related to the program. [10]  

**Q2:** Write a function `reverseOdd` that takes a queue of integers as a parameter, and the function modifies that queue, reversing the order of the odd integers in the queue while leaving the even integers in place. For example given this queue (rear to front):  

| 14 | 13 | 17 | 8 | 4 | 10 | 11 | 4 | 15 | 18 | 19 |  

calling the function would change it to:  

| 14 | 19 | 15 | 8 | 4 | 10 | 11 | 4 | 17 | 18 | 13 |  

Note: You must modify the original queue using only enqueue and dequeue operations. You are not allowed to use a second queue. However, you can use any other data structure to help you reorder the numbers.  

## CLO 4: Determine bugs in programs and recognize required operations with data structures. [10]  

**Q3:** Dry-run the following code against the tree (shown in Figure 1) by visualizing / drawing its call stack. Your call stack should clearly show the values changed at each recursive call.  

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

Fall 2026  
Department of Computer Science
