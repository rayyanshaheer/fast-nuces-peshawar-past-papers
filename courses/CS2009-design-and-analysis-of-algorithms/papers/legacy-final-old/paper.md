# legacy-final-old

## page_01.jpg (`page_01.jpg`)
_Transcribed by `qwen2.5vl:3b` in 148.9s (privacy-scrubbed)_

# NO ANSWER SHEET REQUIRED

## Attempt all questions. Note: Additional Rough can be taken, if required, but must be attached with notebook. Maximum Time is mentioned with each question.

## Q. 1) (a) Design a recursive algorithm to print a given array with n elements in reverse order. For example, if the input is [3, 5, 1, 7, 9], then the output should be 9 7 5 1 3. No credit will be given if you use any kind of loop.

```python
def fun(A, s):
    if s == 0:
        print(A[s])
        return 0
    else:
        print(A[s])
        return fun(A, s - 1)
```

(b) Extract the recurrence relation from the recursive algorithm you wrote in part (a).

```latex
T(n) = T(n - 1) + \Theta(1)
```

(c) Solve the recurrence found in part (b).

```latex
T(n) = T(n - 1) + c
T(n) = T(n - 2) + c
T(n) = T(1) + c
T(n) = 1 + c
T(n) = \Theta(n^2)

---

## page_02.jpg (`page_02.jpg`)
_Transcribed by `qwen2.5vl:3b` in 148.5s (privacy-scrubbed)_

# Q. 2
If $f(n) = \sum_{k=1}^{n} (2k - 1)$ is found from any algorithm, what would be its running time. Conclude in step by step fashion.

\begin{equation}
f(n) = \sum_{k=1}^{n} (2k - 1)
\end{equation}

\begin{equation}
= 2 \sum_{k=1}^{n} k - \sum_{k=1}^{n} 1
\end{equation}

\begin{equation}
= 2 \left( \frac{n(n+1)}{2} \right) - n
\end{equation}

\begin{equation}
= n^2 + n - n
\end{equation}

\begin{equation}
= n^2
\end{equation}

\begin{equation}
f(n) = \Theta(n^2)
\end{equation}

# Q. 3
Differentiate between Optimization & Decision problem. Give an example, how one can map Optimization problem into Decision problem.

- **Optimization problems** are those problems which have many other solutions or can be solved by other algorithms.
- **Decision problems** are not NP-complete, so they can be either True or False in solution. Given an algorithm, we can map Optimization problems into Decision problems.

Example: Shortest path problem. We can find the shortest path of a graph through DP approach. But if we solve it by using Kruskal's algorithm, it shows greediness.

---

## page_03.jpg (`page_03.jpg`)
_Transcribed by `qwen2.5vl:3b` in 123.8s (privacy-scrubbed)_

# Q. 4
If $T(n) = T(\lfloor n/2 \rfloor) + O(1)$, find its running time using Substitution Method.

## Q. 5
Suppose we want to sort $n$ numbers stored in an array. The value stored at each location of the array is either 7 or 9. Write the names of two asymptotically efficient algorithms/techniques for this problem with running time.

## CLO
1. Counting Sort:
   - $O(n \cdot \log n)$

## My Algorithm
```text
f(A, s) {
    ptr = A
    ptr2 = A[s-1]
    for (i = 0, [s/2]; i < n/2) {
        if (ptr > ptr2) {
            swap(ptr, ptr2)
        }
        ptr += 2
    }
}

---

## page_04.jpg (`page_04.jpg`)
_Transcribed by `qwen2.5vl:3b` in 143.7s (privacy-scrubbed)_

# University Exam Paper

## Q. 6
We have two input arrays, an array A with m elements and an array B with n elements, where m ≤ n. There may be duplicate elements. We want to decide if every element of B is an element of A. Describe an algorithm/ pseudocode etc. to solve this problem in O(n log n) worst-case time. (15 min) [9]

```text
n > m
A = {1, 2, 3, 4, 5, 6, 7, 8, 9}
B = {3, 4, 5, 6, 7, 8, 9}

fun(A, m, B, n):
    temp[n]:
        for i in range(n):
            temp[i] = 0
        for i in range(m):
            temp[A[i]] = 1
        for i in range(n):
            if temp[B[i]] == 0:
                return False
        return True
```

## Q. 7
Indicate for each of the following statements if it is true or false. You must justify your answers to get credit.
(a) The sub tree of the root of a red-black tree is always itself a red-black tree. (Use carefully the definition of red-black tree from literature)
(b) The sibling (Brother/Sister) of a null child reference in a red-black tree is either another null child reference or a red node. (12 min) [3+3]

```text
a) True
b) True

---

## page_05.jpg (`page_05.jpg`)
_Transcribed by `qwen2.5vl:3b` in 341.8s (privacy-scrubbed)_

```markdown
# The change-making problem or Coin Change Problem

## Question 8

The change-making problem or Coin Change Problem addresses the following question: how can a given amount of money be made with the least number of coins/changes of given denominations i.e. finding the number of ways of making least number of changes for a particular amount of cents/rupees, n, using a given set of denominations C = (c₁, c₂, ..., cₖ). For example in Pakistani coin/rupee system: C = {1, 2, 5, 10, 20, 50, 100, 500, 1000, 5000} and n can be any number whose change is required.

An Example: n = 4, C = {1, 2, 3}, Possible Solutions are: (1, 1, 1, 1), (1, 1, 2), (2, 2), (1, 3)

Propose a solution for this problem using any popular algorithmic strategies such as Divide & Conquer, Dynamic Programming, or Greedy Algorithm etc. Also provide the Complexity Analysis of your proposed solution.

## Complexity Analysis

1. **Time Complexity**: O(n * k)
2. **Space Complexity**: O(n * k)

## Pseudocode

```text
function changeMaking(C, n):
    if n < 0:
        return 0
    if n == 0:
        return 1
    if C is null:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:
        return 0
    if n is less than or equal to 0:
        return 0
    if n is greater than or equal to k:

---

## page_06.jpg (`page_06.jpg`)
_Transcribed by `qwen2.5vl:3b` in 130.8s (privacy-scrubbed)_

# Q. 9) Kruskal's Algorithm for finding MST is Greedy algorithm. Prim's Algorithm uses what? Greedy, Dynamic Programming or any other algorithmic strategy. Justify your answer. Use Prim's algorithm (starting from A) to find Minimum Spanning Tree (MST) of attached graph. Show step by step diagram while finding MST. (12 Min) [7]

1) Prim's Algorithm uses Greedy technique to compare currently non-adjacent edges' weights and after comparison, it chooses the smallest edge. So, it has Greedy property.

As you can see in this example, we use the path (E → C) in Gr. Then the total weight is 35 but it violates the Prim's algo. Hence, Prim's uses Greedy approach.

Q. 10) Worst case of Insertion Sort & Quick Sort is same. Under what situations it will be faster to use Insertion Sort to sort an array over Quick Sort? (8 Min) [5]

- If we want to sort an array in reverse order, then insertion sort is better than Quick Sort in worst case.

---

## page_07.jpg (`page_07.jpg`)
_Transcribed by `qwen2.5vl:3b` in 130.5s (privacy-scrubbed)_

# Q.11
We have an array 'A' that contains n integers. Another value is inputted in variable T. We need to find whether or not the array 'A' contains any two elements A[i] and A[j] such that A[i] + A[j] = T. Try to design a greedy algorithm in plain English/Pseudo code etc whose time should not exceed O(n log n).

```text
fun(A, n, T):
    for (i = 0 to n - 1):
        if (A[i] >= T):
            return False
    return True
```

# Q.12
For Topological Sort, why the graph must be Acyclic? Prove your argument.

If graph is cyclic, while using Topological Sort, e.g., figure it will make a continuous linked list with a same sequence of data just like:
a -> b -> c -> b -> ...

Thus, that's why the graph must be Acyclic.

---

## page_08.jpg (`page_08.jpg`)
_Transcribed by `qwen2.5vl:3b` in 133.6s (privacy-scrubbed)_

# Q. 13
In how much time one can determine that undirected graph G = (V, E) contains a cycle or not? Give an efficient solution in plain English or pseudo code.

## CLO 1
- If graph has (E ≥ V - 1) edges.
- Graph is undirected, so, we consider every edge in the graph.
- If there are at least two edges between two nodes in the undirected graph, then there is a cycle.
- So, if whole graph has a node, then one push is required to determine that there is no cycle using BFS.

## CLO 2
- Otherwise, we push and are required to determine that there is a cycle when we are using BFS.

## Time Complexity
- O(1)

# Q. 14
Prove mathematically that f(n) = n.log n - 12n + 13 = Ω(n.log n)

## CLO 1
- If n ≥ 2 and c ≤ 1.5, then f(n) = Ω(n.log n)

## Time Complexity
- O(1)

---

## page_09.jpg (`page_09.jpg`)
_Transcribed by `qwen2.5vl:3b` in 151.2s (privacy-scrubbed)_

# Q. 15

**Mention following statements are True or False. Justify your answer by giving logical reason.**

(5+7+4 Min) [4+4+3]

(I) Let T be a complete binary tree with n nodes. Finding a path from the root of T to a given vertex v ∈ T using breadth-first search takes O(log n) time.

1) True.

2) Because, CBT has the property of balancing while insertion and deletion nodes in CBT are 2^k + 1 = n.

   n = 2^(k + 1)

   log₂ n = k + 1

   log₂ n - (k + 1) = 0

3) Given an unsorted array A[1..n] of n integers, building a max-heap out of the elements of A can be performed asymptotically faster than building a red-black tree out of the elements of A.

   Build Heap = O(n)

   Heapify = O(log n)

   Max-HeapSort = O(n log n) = (n - 1) . O(log n)

   RB Tree has O(log n) for insertion.

   Because RB Tree is kind of BST with minor changing of colors of nodes. So, if unsorted data comes in RB Tree due to repetition, it loses the data. But if all elements are unique, then RB Tree O(log n) time in insertion, deletion, search etc. So, it also takes O(n log n) time. Then both are some in performance asymptotically.

4) If a dynamic programming problem satisfies the optimal-substructure property, then a locally optimal solution is globally optimal.

   True.

   Because, it saves the previous data (memoization) while determining the next sub-problem until the final solution.

5) Best of luck!
