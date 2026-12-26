# Sessional_2/Batch14_Unspecified

## page_01.jpg (`Sessional_2/Batch14_Unspecified/page_01.jpg`)
_Transcribed by `qwen2.5vl:3b` in 118.0s_

# National University
## Computer & Engineering Sciences (Undergraduate) Campus
## Computer Design & Analysis of Algorithms
## Student Name: [UNCLEAR]
## Roll No.: [UNCLEAR]
## Course: [UNCLEAR]
## Date: [UNCLEAR]
## Time: [UNCLEAR]
## Total Marks: [UNCLEAR]

---

## Q1. [UNCLEAR]
The largest possible number of internal nodes in a Binary Search Tree (BST) is [UNCLEAR]. In case of a balanced BST, the number of internal nodes is [UNCLEAR].

---

## Q2. [UNCLEAR]
If the largest number in an array is [UNCLEAR], then the performance of counting sort is [UNCLEAR].

---

## CLO
1. [UNCLEAR]
2. [UNCLEAR]

---

## page_02.jpg (`Sessional_2/Batch14_Unspecified/page_02.jpg`)
_Transcribed by `qwen2.5vl:3b` in 128.8s_

# Q3
In tree representation of an 'n' element heap, the height is more precisely $\Theta(\lg n)$ or $\Omega(n)$. Only choose one of the mentioned bound and justify your answer.

In tree representation of heap with 'n' element will have height of $\Theta(\lg n)$ because if the n is 6 then it will have height of 3 and if n is 8 then height will be 3. This is why height is more precisely $\Theta(\lg n)$. There are chance that one level may not have element except only 1. In that case only upper bound is suitable.

# Q4
Keeping in mind the Array & Tree based representations of an 'n' element heap, the running time of Max-Heapify() on a node of height 'h' will be $\Theta(\lg n)$ or $\Omega(h)$. Can it be $\Theta(\lg n)$? If yes how? If no why?

The running time of Max-Heapify is $\Theta(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Theta(\lg n)$ because element may not heapify if its parent is already

---

## page_03.jpg (`Sessional_2/Batch14_Unspecified/page_03.jpg`)
_Transcribed by `qwen2.5vl:3b` in 132.5s_

# Differential between Divide & Conquer and Dynamic Programming

## Divide & Conquer
1. **Don't handle overlap**
2. **Solution isn't optimal**
3. **Problem is solved only with recursion**
4. **Similar structure (recursive code) is written to solve the problem**

## Dynamic Programming
1. **Handle overlapping**
2. **Optimal solution are available**
3. **Tables are created to avoid duplication**
4. **Table and recursion can be used**
5. **Problem is divided into modules**

## Q.6
**When does the worst-case running time of Quick sort happen? Suppose that the partitioning algorithm in Quick sort always produces two subarrays, one with size n-2 and other with size 1. Write down the recurrence that represents this case and solve it using iterative/substitution method. Also draw a recursion tree for this case. Assume n is always even.**

**Worst case of Quick Sort happens when the pivot is a smallest or largest element of array.**

**Recurrence Equation:**
\[ T(n) = T(n-2) + T(1) + \Theta(n) \]

**Recursion Tree:**
```
        T(n)
       /   \
    T(n-2) T(1)
   /   \   /   \
T(n-4) T(1) T(1)
```
So on.

---
