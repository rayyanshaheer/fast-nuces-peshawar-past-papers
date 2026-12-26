# Sessional_2/2022_MrFazleBasit

## page_01.jpg (`Sessional_2/2022_MrFazleBasit/page_01.jpg`)
_Transcribed by `qwen2.5vl:3b` in 145.4s_

# National University
## Computer & Emerging Sciences Peshawar Campus
### Student Name: [UNCLEAR]
### Program: BS (CS) Sec: A & B
### Section: [UNCLEAR]
### Roll No: [UNCLEAR]
### Examination: Sessional - II
### Total Marks: 30
### Weightage: 15%
### Date: 11th May, 2022
### Time Allowed: 1 hour
### Course: Design & Analysis of Algorithms
### Instructor: Mr. Fazl-e-Basit

**NOTE:** Attempt all questions. NO ANSWER SHEET REQUIRED

**Q.1)** If the black-height of any node in (RB) Tree is supposed to be X, what we can conclude about the black-height of its both children. Give reasoning.

**[3]**

- If black-height is X, then the black-height of its both children will be:
  - Left child: $2^{bh(x)-1} - 1$
  - Right child: $2^{bh(x)-1} - 1$

- Because the height of the tree is X.

**Q.2)** Suppose that you want to sort n numbers, each of which is either 0 or 1 as a value and stored in an array. Write names of two asymptotically efficient algorithms/techniques for this problem with running time.

- Divide & Conquer
  - $T(n) = \begin{cases} 
    \Theta(1) & \text{if } n = 1 \\
    2T(\frac{n}{2}) + \Theta(n) & \text{otherwise}
    \end{cases}$

- Merge Sort
  - $T(n) = \Theta(n \log n)$

**[6]**

Design & Analysis of Algorithms
Page 1 of 5

---

## page_02.jpg (`Sessional_2/2022_MrFazleBasit/page_02.jpg`)
_Transcribed by `qwen2.5vl:3b` in 130.3s_

# Design & Analysis of Algorithms

## Page 2 of 5

**Q.3) Keeping in mind different Graph Implementations, provide which implementation is more suitable from Time & Space Complexity point of view.**

**[6]**

Adjacency list implementation is more suitable from time & space complexity. Because the time for finding a number in the adjacency list is the combination of # of vertices and # of edges, i.e. $V + E$. And time for $V$ is $\Theta(V)$ and for $E$ is $\Theta(E)$. So $\Theta(V + E)$ or $\Theta(n)$ as let $V$ are $n$ and $E$ are $n$ so $(n + n) \Rightarrow (2n) \Rightarrow n \Rightarrow \Theta(n)$. And space complexity is also $\Theta(n)$.

**Adjacency List Implementation**

| Vertex | Adjacent Vertices |
|--------|--------------------|
| 0      | [1, 2]             |
| 1      | [3]                |
| 2      | [4]                |
| 3      | [4]                |
| 4      | [0, 1]             |

---

## page_03.jpg (`Sessional_2/2022_MrFazleBasit/page_03.jpg`)
_Transcribed by `qwen2.5vl:3b` in 120.0s_

# Design & Analysis of Algorithms

## Page 3 of 5

**Q4**  
Show that the longest path from a node x in a red-black tree to any descendant leaf has length at most twice that of the shortest path from node x to any other descendant leaf.

The height of the RB tree is h.  
and length from a node x to any descendant leaf will also be h but the shortest path from node x will be $\frac{h}{2}$.  
Let the length is 4 then for the shortest path will be $\frac{h}{2}$ that is $\frac{4}{2} = 2$.  
In shortest path we will count the black nodes only so the length will be shortest.

---

## page_04.jpg (`Sessional_2/2022_MrFazleBasit/page_04.jpg`)
_Transcribed by `qwen2.5vl:3b` in 137.4s_

Q.5) Given the following array [10, 5, 3, 9, 22, 24, 28, 27, ?] and assuming that Quicksort will be used to sort this array in ascending order:

a) Select a value & mention all possible values for the last element of the array (indicated by "?", pivot position) such that the partitioning performed after choosing ideal value by Quicksort is most balanced. Explain why this makes Quicksort perform efficiently.

b) Show the results of the first two rounds of the Quicksort algorithms based on the number you have chosen.

Let the last value be 13. So the array will be [10, 5, 3, 9, 22, 24, 28, 27, 13].

So the first partition will be against the 13, i.e. [10, 5, 3, 9, 22, 24, 28, 27, 13].

The possible values for "?" can be 13, 16, 18, 19.

[10, 5, 3, 9, 22, 24, 28, 27, 13]

[5, 3, 9, 10, 22, 24, 28, 27]

---

## page_05.jpg (`Sessional_2/2022_MrFazleBasit/page_05.jpg`)
_Transcribed by `qwen2.5vl:3b` in 140.4s_

# Design & Analysis of Algorithms

## [6] Prove Greedy Choice Property and Optimal Substructure in Huffman Encoding Algorithm by providing suitable justification.

1. **Greedy Choice Property:**
   - Select any character and find its frequency.
   - As the greedy algorithm follows the Top to Bottom style, place the frequency of the character in the array.

2. **Optimal Substructure:**
   - In Huffman Encoding, after the frequency table (priority queue), a tree is generated.
   - The tree is constructed and has substructures.
   - Every substructure has the solution.
   - The optimal solution is the optimal substructure.
   - Therefore, why Huffman Encoding Algorithm contains the Greedy algorithm.

3. **Frequency Table:**
   - Frequency: $f = 1$
   - $H = 1$
   - $e = 2$
   - $l = 2$
   - $o = 1$

4. **Tree Structure:**
   - $26$
     - $10$
       - $5$
         - $7$
       - $8$
         - $4$
         - $2$

5. **DP Table:**
   - $DP = B \rightarrow T$
   - $G_1 = T \rightarrow B$

6. **Greedy Choice Property:**
   - The greedy choice property does not hold in Huffman Encoding because the characters are arranged in the descending order of their frequencies and there is no option for the greedy choice.

---
