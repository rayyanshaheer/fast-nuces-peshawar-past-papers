# 2022-spring-final

# National University of Computer & Emerging Sciences

---

**Program:** BS (CS/SE)  
**Semester:** Spring 2022  
**Time Allowed:** 3 hours  
**Course:** CS2001 - Data Structures  

**Examination:** Final  
**Marks:** 80, **Weightage:** 50  
**Date:** 21-06-2022  
**Instructor:** Waqas Ali  

---

**NOTE:** Attempt all questions.

---

### 1. Write a function named `sortedIntersect`. The function should take two unsorted arrays (of the same size) as parameters. It should create and return a new array representing the intersection (common elements) of the two arrays. The original arrays should not be changed. The new array should be filled in such a way that after each insertion the array is in descending order. You are not allowed to sort the array after all the intersection elements are inserted into it.

**Note:** Use of index is not allowed, use pointers instead (ZERO credit for index based solution).

**For example,**  
A = [6, 5, 7, 1, 9]  
B = [4, 9, 3, 7, 1]  
A ∩ B = [9, 7, 1]

---

### 2. The following questions are regarding linked lists: [8 + 6 = 14]

**a.** Assume that a circular link list with integer info exists in memory. Write code that counts how many combinations of adding two integers at prime positions in the list (i.e. 2, 3, 5, 7, 11, ... etc) result in a prime number.

**b.** Write a recursive function that counts and returns the number of nodes in a doubly link list. ZERO credit for non-recursive solution. Use of an external count variable is not allowed.

---

### 3. Consider an array based implementation of a stack. If the push and pop operations are only performed at the start of the array (i.e. at index 0 only) will it effect the performance of the stack? Provide arguments to aid your answer and demonstrate diagrammatically whether doing so is a good or a bad idea.

---

### 4. Assume that a binary tree with integer info exists in memory. Write a recursive function that finds and returns the maximum value in the tree. ZERO credit for non-recursive solution.

---

### 5. Write a recursive function that counts and returns the number of nodes in a binary search tree that are not balanced (i.e. balance other than -1, 0, or 1).

**Note:** The function should not be dependent on variables that are external to the function e.g. global variables. Write the entire code yourself, do not assume that some of the functions are already present. ZERO credit for non-recursive solution.

---

### 6. The following questions are regarding AVL trees: [5 + 3 = 8]

**a.** In an AVL tree, each node must have a balance of either -1, 0 or 1. Argue why AVL trees are considered more practical even though a perfect balance can be achieved in a tree if every node has a balance of 0, which is far better than an AVL tree. Demonstrate your argument with the help of an example.
