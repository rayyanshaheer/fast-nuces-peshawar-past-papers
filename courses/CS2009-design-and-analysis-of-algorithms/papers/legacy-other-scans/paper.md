# legacy-other-scans

## page_01.jpg (`page_01.jpg`)
_Transcribed by `qwen2.5vl:3b` in 124.6s (privacy-scrubbed)_

# Farvah Ahmed

## Q.4
The mode of a set of numbers is the number that occurs most frequently in the set. The set (4, 6, 2, 4, 3, 1) has a mode of 4. Give an efficient and correct algorithm to compute the mode of a set of n numbers.

## Q.5
Suppose you must take 'n' specified courses to earn a college degree, and each course has a set of required prerequisite courses. Design an efficient greedy algorithm that determines the lowest number of semesters that would be needed to take all 'n' courses, assuming that there is no limit to the number of courses you can take simultaneously.

## CLO
To Topological Sort can be used here to have these courses.
We will take courses where there are no incoming arrows, less than 1 and make the topological sort.
Here is a topological sort algorithm to be applied.

---

## page_02.jpg (`page_02.jpg`)
_Transcribed by `qwen2.5vl:3b` in 134.7s (privacy-scrubbed)_

# Farvah Ahmed

## Q.1
Suppose that you want to sort $n$ numbers. Value of each number is either 0 or 1. Write asymptotically efficient algorithms/techniques for this problem with running time.

- Binary Search: $O(\log n)$
- Insertion Sort: $O(n^2)$

## Q.2
Assume that we are given as input $n$ pairs of items, where the first item in each pair is a number and the second item is one of three colors (red, blue, or yellow). Further, assume that the items are sorted by number. Give an O(n) algorithm (Pseudo code or in plain English) to sort the items by color such that the numbers for identical colors stay sorted.

For example: (1, blue), (3, red), (4, blue), (6, yellow), (9, red) should become (3, red), (9, red), (1, blue), (4, blue), (6, yellow).

## Q.3
Huffman code will be used here. It takes the frequencies and the frequencies start placing it in a tree. When making a new node and deleting the tree, place it at the place of its frequency in the right.

---

## page_03.jpg (`page_03.jpg`)
_Transcribed by `qwen2.5vl:3b` in 342.9s (privacy-scrubbed)_

```markdown
# Farvah Ahmed

## Q.6
When does the worst-case running time of Quick sort happen? Suppose that the partitioning algorithm in Quicksort always produces two subarrays, one with size $n-2$ and either with size 1. Write down the recurrence that represents this case and solve it using iterative substitution method. Also draw a recursion tree for this case. Assume $n$ is always even.

### Recurrence Relation
$$T(n) = T(n-1) + T(n-2) + n$$

### Iterative Substitution
$$T(n-1) = T(n-2) + (n-1) + 1$$
$$T(n-2) = T(n-3) + (n-2) + 1$$
$$T(n-3) = T(n-4) + (n-3) + 1$$
$$\vdots$$
$$T(2) = T(1) + 1$$
$$T(1) = 1$$

### General Form
$$T(n) = T(n-2) + 2n + 1$$

### Asymptotic Analysis
$$T(n) = T(n-2) + 2n + 1$$
$$T(n-2) = T(n-4) + (n-3) + 1$$
$$T(n-4) = T(n-6) + (n-5) + 1$$
$$\vdots$$
$$T(2) = T(4) + 3$$
$$T(4) = T(6) + 5$$
$$T(6) = T(8) + 7$$
$$\vdots$$
$$T(2k) = T(2k-2) + 2k + 1$$
$$T(2k-2) = T(2k-4) + (2k-3) + 1$$
$$T(2k-4) = T(2k-6) + (2k-5) + 1$$
$$\vdots$$
$$T(2) = T(4) + 3$$
$$T(4) = T(6) + 5$$
$$T(6) = T(8) + 7$$
$$\vdots$$
$$T(2k) = T(2k-2) + 2k + 1$$
$$T(2k-2) = T(2k-4) + (2k-3) + 1$$
$$T(2k-4) = T(2k-6) + (2k-5) + 1$$
$$\vdots$$
$$T(2) = T(4) + 3$$
$$T(4) = T(6) + 5$$
$$T(6) = T(8) + 7$$
$$\vdots$$
$$T(2k) = T(2k-2) + 2k + 1$$
$$T(2k-2) = T(2k-4) + (2k-3) + 1$$
$$T(2k-4) = T(2k-6) + (2k-5) + 1$$
$$\vdots$$
$$T(2) = T(4) + 3$$
$$T(4) = T(6) + 5$$
$$T(6) = T(8) + 7$$
$$\vdots$$
$$T(2k) = T(2k-2) + 2k + 1$$
$$T(2k-2) = T(2k-4) + (2k-3) + 1$$
$$T(2k-4) = T(2k-6) + (2k-5) + 1$$
$$\vdots$$
$$T(2) = T(4) + 3$$
$$T(4) = T(6) + 5$$
$$T(6) = T(8) + 7$$
$$\vdots$$
$$T(2k) = T(2k-2) + 2k + 1$$
$$T(2k-2) = T(2k-4) + (2k-3) + 1$$
$$T(2k-4) = T(2k-6) + (2k-5) + 1$$
$$\vdots$$
$$T(2) = T(4) + 3$$
$$T(4) = T(6) + 5$$
$$T(6) = T(8) + 7$$
$$\vdots$$
$$T(2k) = T(2k-2) + 2k + 1$$
$$T(2k-2) = T(2k-4) + (2k-3) + 1$$
$$T(2k-4) = T(2k-6) + (2k-5) + 1$$
$$\vdots$$
$$T(2) = T(4) + 3$$
$$T(4) = T(6) + 5$$
$$T(6) = T(8) + 7$$
$$\vdots$$
$$T(2k) = T(2k-2) + 2k + 1$$
$$T(2k-2) = T(2k-4) + (2k-3) + 1$$
$$T(2k-4) = T(2k-6) + (2k-5) + 1$$
$$\vdots$$
$$T(2) = T(4) + 3$$
$$T(4) = T(6) + 5$$
$$T(6) = T(8) + 7$$
$$\vdots$$
$$T(2k) = T(2k-2) + 2k + 1$$
$$T(2k-2) = T(2k-4) + (2k-3) + 1$$
$$T(2k-4) = T(2k-6) + (2k-5) + 1$$
$$\vdots$$
$$T(2) = T(4) + 3$$
$$T(4) = T(6) + 5$$
$$T(6) = T(8) + 7$$
$$\vdots$$
$$T(2k) = T(2k-2) + 2k + 1$$
$$T(2k-2) = T(2k-4) + (2k-3) + 1$$
$$T(2k-4) = T(2k-6) + (2k-5) + 1$$
$$\vdots$$
$$T(2) = T(4) + 3$$
$$T(4) = T(6) + 5$$
$$T(6) = T(8) + 7$$
$$\vdots$$
$$T(2k) = T(2k-2) + 2k + 1$$
$$T(2k-2) = T(2k-4) + (2k-3) + 1$$
$$T(2k-4) = T(2k-6) + (2k-5) + 1$$
$$\vdots$$
$$T(2) = T(4) + 3$$
$$T(4) = T(6) + 5$$
$$T(6) = T(8) + 7$$
$$\vdots$$
$$T(2k) = T(2k-2) + 2k + 1$$
$$T(2k-2) = T(2k-4)

---

## page_04.jpg (`page_04.jpg`)
_Transcribed by `qwen2.5vl:3b` in 342.6s (privacy-scrubbed)_

```markdown
# Farvah Ahmed

## Q.8
Use the substitution method to prove a tight asymptotic lower bound (Ω notation) on the solution of the recurrence: $T(n) = 4T(n/2) + n^2$

Suppose $n^3lnn$ is guessed.

$\begin{aligned}
n^3lnn &\leq 4T(n/2) + n^2 \\
n^3lnn &\leq 4T(n/2) \cdot 4n^2 \\
T(n/2) &= 4T(n/4) + n^2 \\
T(n/4) &= 4T(n/8) + n^2 \\
T(n/8) &= 4T(n/16) + n^2 \\
T(n/32) &= 4T(n/64) + n^2 \\
T(n/128) &= 4T(n/256) + n^2 \\
T(n/512) &= 4T(n/1024) + n^2 \\
T(n/2048) &= 4T(n/4096) + n^2 \\
T(n/8192) &= 4T(n/16384) + n^2 \\
T(n/32768) &= 4T(n/65536) + n^2 \\
T(n/131072) &= 4T(n/204800) + n^2 \\
T(n/524288) &= 4T(n/819200) + n^2 \\
T(n/2097152) &= 4T(n/3276800) + n^2 \\
T(n/8388608) &= 4T(n/13107200) + n^2 \\
T(n/33554432) &= 4T(n/52428800) + n^2 \\
T(n/1346784406) &= 4T(n/209715200) + n^2 \\
T(n/5389057624) &= 4T(n/838860800) + n^2 \\
T(n/21556230496) &= 4T(n/3355443200) + n^2 \\
T(n/86225921968) &= 4T(n/134678440600) + n^2 \\
T(n/345003767856) &= 4T(n/538905762400) + n^2 \\
T(n/1380015071424) &= 4T(n/2155623049600) + n^2 \\
T(n/5520060285696) &= 4T(n/8622592196800) + n^2 \\
T(n/22080241142784) &= 4T(n/34500376785600) + n^2 \\
T(n/88290964561120) &= 4T(n/138001507142400) + n^2 \\
T(n/352963858244480) &= 4T(n/1380015071424000) + n^2 \\
T(n/1409855432977600) &= 4T(n/53890576240000) + n^2 \\
T(n/5639421731891200) &= 4T(n/215562304960000) + n^2 \\
T(n/22557687927524800) &= 4T(n/862259219680000) + n^2 \\
T(n/90230749710196800) &= 4T(n/3450037678560000) + n^2 \\
T(n/360922998840787200) &= 4T(n/138001507142400000) + n^2 \\
T(n/1443691995363150400) &= 4T(n/53890576240000000) + n^2 \\
T(n/5774767981452601600) &= 4T(n/215562304960000000) + n^2 \\
T(n/22999063925810406400) &= 4T(n/862259219680000000) + n^2 \\
T(n/91996255703241625600) &= 4T(n/3450037678560000000) + n^2 \\
T(n/367985022813066502400) &= 4T(n/138001507142400000000) + n^2 \\
T(n/1471940091252266009600) &= 4T(n/538905762400000000000) + n^2 \\
T(n/58877603650100640384000) &= 4T(n/2155623049600000000000) + n^2 \\
T(n/235509614600402561440000) &= 4T(n/8622592196800000000000) + n^2 \\
T(n/9420384584016092457600000) &= 4T(n/345003767856000000000000) + n^2 \\
T(n/376815383361843708288000000) &= 4T(n/13800150714240000000000000) + n^2 \\
T(n/15072615334473748331200000000) &= 4T(n/538905762400000000000000000) + n^2 \\
T(n/6

---

## page_05.jpg (`page_05.jpg`)
_Transcribed by `qwen2.5vl:3b` in 342.5s (privacy-scrubbed)_

```markdown
\section*{Design \& Analysis of Algorithms}

\section*{Farvah Ahmed}

\section*{Q.7}

Under what circumstances will it be faster to use Insertion Sort to sort an array than to use Quick Sort?

\begin{itemize}
    \item Quick Sort stops at a point where the array is already sorted.
    \item In this case, Insertion Sort will be faster.
\end{itemize}

\section*{CLO 1: Sorting Algorithms}

\section*{CLO 2: Analysis of Algorithms}

\section*{CLO 3: Time Complexity Analysis}

\section*{CLO 4: Space Complexity Analysis}

\section*{CLO 5: Comparison of Sorting Algorithms}

\section*{CLO 6: Applications of Sorting Algorithms}

\section*{CLO 7: Real-World Applications of Sorting Algorithms}

\section*{CLO 8: Performance Analysis of Sorting Algorithms}

\section*{CLO 9: Asymptotic Analysis of Sorting Algorithms}

\section*{CLO 10: Big O Notation}

\section*{CLO 11: Omega Notation}

\section*{CLO 12: Theta Notation}

\section*{CLO 13: Asymptotic Notations}

\section*{CLO 14: Big O Notation for Sorting Algorithms}

\section*{CLO 15: Omega Notation for Sorting Algorithms}

\section*{CLO 16: Theta Notation for Sorting Algorithms}

\section*{CLO 17: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 18: Big O Notation for Sorting Algorithms}

\section*{CLO 19: Omega Notation for Sorting Algorithms}

\section*{CLO 20: Theta Notation for Sorting Algorithms}

\section*{CLO 21: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 22: Big O Notation for Sorting Algorithms}

\section*{CLO 23: Omega Notation for Sorting Algorithms}

\section*{CLO 24: Theta Notation for Sorting Algorithms}

\section*{CLO 25: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 26: Big O Notation for Sorting Algorithms}

\section*{CLO 27: Omega Notation for Sorting Algorithms}

\section*{CLO 28: Theta Notation for Sorting Algorithms}

\section*{CLO 29: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 30: Big O Notation for Sorting Algorithms}

\section*{CLO 31: Omega Notation for Sorting Algorithms}

\section*{CLO 32: Theta Notation for Sorting Algorithms}

\section*{CLO 33: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 34: Big O Notation for Sorting Algorithms}

\section*{CLO 35: Omega Notation for Sorting Algorithms}

\section*{CLO 36: Theta Notation for Sorting Algorithms}

\section*{CLO 37: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 38: Big O Notation for Sorting Algorithms}

\section*{CLO 39: Omega Notation for Sorting Algorithms}

\section*{CLO 40: Theta Notation for Sorting Algorithms}

\section*{CLO 41: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 42: Big O Notation for Sorting Algorithms}

\section*{CLO 43: Omega Notation for Sorting Algorithms}

\section*{CLO 44: Theta Notation for Sorting Algorithms}

\section*{CLO 45: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 46: Big O Notation for Sorting Algorithms}

\section*{CLO 47: Omega Notation for Sorting Algorithms}

\section*{CLO 48: Theta Notation for Sorting Algorithms}

\section*{CLO 49: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 50: Big O Notation for Sorting Algorithms}

\section*{CLO 51: Omega Notation for Sorting Algorithms}

\section*{CLO 52: Theta Notation for Sorting Algorithms}

\section*{CLO 53: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 54: Big O Notation for Sorting Algorithms}

\section*{CLO 55: Omega Notation for Sorting Algorithms}

\section*{CLO 56: Theta Notation for Sorting Algorithms}

\section*{CLO 57: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 58: Big O Notation for Sorting Algorithms}

\section*{CLO 59: Omega Notation for Sorting Algorithms}

\section*{CLO 60: Theta Notation for Sorting Algorithms}

\section*{CLO 61: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 62: Big O Notation for Sorting Algorithms}

\section*{CLO 63: Omega Notation for Sorting Algorithms}

\section*{CLO 64: Theta Notation for Sorting Algorithms}

\section*{CLO 65: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 66: Big O Notation for Sorting Algorithms}

\section*{CLO 67: Omega Notation for Sorting Algorithms}

\section*{CLO 68: Theta Notation for Sorting Algorithms}

\section*{CLO 69: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 70: Big O Notation for Sorting Algorithms}

\section*{CLO 71: Omega Notation for Sorting Algorithms}

\section*{CLO 72: Theta Notation for Sorting Algorithms}

\section*{CLO 73: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 74: Big O Notation for Sorting Algorithms}

\section*{CLO 75: Omega Notation for Sorting Algorithms}

\section*{CLO 76: Theta Notation for Sorting Algorithms}

\section*{CLO 77: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 78: Big O Notation for Sorting Algorithms}

\section*{CLO 79: Omega Notation for Sorting Algorithms}

\section*{CLO 80: Theta Notation for Sorting Algorithms}

\section*{CLO 81: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 82: Big O Notation for Sorting Algorithms}

\section*{CLO 83: Omega Notation for Sorting Algorithms}

\section*{CLO 84: Theta Notation for Sorting Algorithms}

\section*{CLO 85: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 86: Big O Notation for Sorting Algorithms}

\section*{CLO 87: Omega Notation for Sorting Algorithms}

\section*{CLO 88: Theta Notation for Sorting Algorithms}

\section*{CLO 89: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 90: Big O Notation for Sorting Algorithms}

\section*{CLO 91: Omega Notation for Sorting Algorithms}

\section*{CLO 92: Theta Notation for Sorting Algorithms}

\section*{CLO 93: Asymptotic Notations for Sorting Algorithms}

\section*{CLO 94: Big O Notation for Sorting Algorithms}

\section*{CLO 95: Omega Notation for Sorting Algorithms}

\section*{CLO 96: Theta Notation

---

## page_06.jpg (`page_06.jpg`)
_Transcribed by `qwen2.5vl:3b` in 115.6s (privacy-scrubbed)_

(c) The binary search tree can be transformed into a red-black tree by performing a single rotation. Draw the red-black tree that results after rotation, labeling each node with "red" or "black." Include the keys from part (a). [2]

Q.10) NP Complete problems are hard to solve. How we can address them.

NP complete is when there is NP and NP hard problem in a class. ie Polynomial time verification (NP) and if we have calculated the Polynomial time then we can verify it also. This is the solution.

Farvah Ahmed
Design & Analysis of Algorithms

---

## page_07.jpg (`page_07.jpg`)
_Transcribed by `qwen2.5vl:3b` in 125.9s (privacy-scrubbed)_

# Farvah Ahmed

## Q.11
Prim's algorithm is a greedy algorithm just like Dijkstra's algorithm for shortest path. Prim's algorithm finds a minimum spanning tree for a connected weighted graph. What Data Structure could be used at the back end of Prim's algorithm and how to achieve its greediness in that? [4]

## Q.12
Use Kruskal's Algorithm for finding Minimum Spanning Tree (MST) of attached graph, starting from 'A'. Also show the order of edges you selected for finding MST. Generate and show the final MST out of that. [4]

## Q.13
Mention the following statements are True or False. Give brief reason of your choice. [11]
1. A sorted array is the best possible input for the QuickSort algorithm covered in class. [5]
2. The worst case running time of Quick Sort is asymptotically the same as its average case running time. [6]

---

## page_08.jpg (`page_08.jpg`)
_Transcribed by `qwen2.5vl:3b` in 342.6s (privacy-scrubbed)_

```markdown
# National University
## of Computer & Emerging Sciences Peshawar Campus
## CS14 A & B
## Spring - 2016
## Sessional - I
## Exam Date: 24th February, 2016
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Program: CS14 A & B
## Time Allowed: 1 hour
## Total Marks: 30
## Weightage: 15%
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 24th February, 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms

---

## page_09.jpg (`page_09.jpg`)
_Transcribed by `qwen2.5vl:3b` in 153.8s (privacy-scrubbed)_

# Design & Analysis of Algorithms

## Page 9 of 10

### Q.12
Kruskal's Algorithm can be used for finding Maximum Spanning Tree (MST) of attached graph or not. If yes, how? If no, why?

Kruskal's Algorithm is not used for finding maximum Spanning tree (MST) or minimum Spanning tree (MST). Usually, it is used for finding minimum Spanning tree (MST). As it joins the vertices which have shortest path, and every node has its unique path from root.

However, it can be used for maximum Spanning tree by making some changes in algorithm, that it may select longest path from one node to other. In this case, MST will be of maximum.

Hence, it can be used for both by changing the algorithm. But the algorithm must be changed for maximum Spanning tree (MST).

### Q.13
Mention the following statements are True or False. Give brief explanation of your choice.

1. Given a connected graph G = (V, E), if a vertex v ∈ V is visited during level k of a breadth-first search from source vertex s ∈ V, then every path from s to v has length at most k.

2. Depth-first search will take O(V^2) time on a graph G = (V, E) represented as an adjacency matrix.

3. Given an adjacency-list representation of a directed graph G = (V, E), it takes O(V) time to compute the in-degree of every vertex.

---

## page_10.jpg (`page_10.jpg`)
_Transcribed by `qwen2.5vl:3b` in 137.7s (privacy-scrubbed)_

# Q.2) Consider the code for BuildHeap, which operates on a heap stored in an array A[1...n]:

```text
BuildHeap(A)
1 heap-size[A] ← length[A]
2 for i ← length[A]/2 downto 1
3     do HEAPIFY(A, i)
```

a) Show how this procedure can be implemented as a recursive divide-and-conquer procedure BuildHeap(A, i), where A[i] is the root of the subheap to be built. To build the entire heap, we would call BuildHeap(A, 1).

b) Give a recurrence that describes the worst-case running time of your procedure.

c) Solve the recurrence using the Master Theorem.

# By Master Theorem

T(n) = T(n/2) + 1

Here
a = 1, b = 2, p = 0, k = 1
a < b, 1 < 2

By case ②
it will become
T(n) = O(n)

# Recurrence

$$T(n) =
  \begin{cases}
  T(n/2) + 1 & \text{otherwise} \\
  T(n/2) + 1 & \text{otherwise}
  \end{cases}$$

# Design & Analysis of Algorithms
Page 2 of 10

---

## page_11.jpg (`page_11.jpg`)
_Transcribed by `qwen2.5vl:3b` in 343.3s (privacy-scrubbed)_

```markdown
# University Exam Paper

## Question 3
Assume an array or tree-based representation of a Max-Heap filled with `n` integers. A real number `x` is input at runtime. Propose an algorithm in plain English or in the form of pseudo code to determine whether the `k`-th largest element in the heap is less than or equal to `x`. (Hint: Notice that you are not asked to find the `k`-th largest element in the heap itself). Running time of your algorithm should be at most O(k log k). Applying heap sort kind of algorithm in O(k log k) is not required.

### Pseudocode
```plaintext
1. Initialize a variable `max_heap` to store the heap.
2. Initialize a variable `k` to the value of the input `k`.
3. Initialize a variable `x` to the value of the input `x`.
4. Initialize a variable `current_max` to the maximum value in the heap.
5. While `k` is greater than 1:
    a. Remove the maximum element from the heap.
    b. If the removed element is less than or equal to `x`, return true.
    c. If the removed element is greater than `x`, decrement `k` by 1.
6. If `k` is 1, return true.
7. Return false.
```

---

## page_12.jpg (`page_12.jpg`)
_Transcribed by `qwen2.5vl:3b` in 126.5s (privacy-scrubbed)_

# Design & Analysis of Algorithms

## Q.10) Name at least three recursive algorithms whose recurrence can be expressed as attached. Compute the running time extracted from given recurrence.

The three recursive algorithms are:

1. Binary Search
2. Red black tree
3. Binary Search tree
4. CBT (Heap) representation

Running Time is:

By master theorem

$T(n) = T(\frac{n}{2}) + \Theta(1)$

Q.11) An array is filled with integers, representing priority values of processes in memory. In how much time, one can figure out that whether it is representing priority queue or not? Give complexity analysis of your solution.

It will take $O(\log n)$ time to check its representing priority queue or not. Moreover, it will check the root node at first index that it is smallest than its child node that are at index $(2i)$ and $(2i+1)$. Therefore it will check this till size/2 of an array.

---

## page_13.jpg (`page_13.jpg`)
_Transcribed by `qwen2.5vl:3b` in 130.6s (privacy-scrubbed)_

# Design & Analysis of Algorithms

## Page 10 of 10

### Question 4
4. For a dynamic programming algorithm, computing all values of sub-problems in a bottom-up fashion is asymptotically faster than using recursion and memoization.

### Question 5
5. A sorted array is the best case input for the Quicksort algorithm covered in class.

### Question 6
6. BFS is a linear time algorithm.

### Question 7
7. Every undirected connected graph on n vertices has exactly n-1 edges.

### Question 8
8. Given n numbers $a_1, \ldots, a_n$, the median of the smallest ten numbers and the largest ten numbers among them can be computed in O(n) time.

### Question 9
9. Given n numbers $a_1, \ldots, a_n$, where for every $1 \leq i \leq n$, $a_i \in \{-5, 9, 100\}$; their sorted order can be output in O(n) time.

---

## page_14.jpg (`page_14.jpg`)
_Transcribed by `qwen2.5vl:3b` in 128.9s (privacy-scrubbed)_

# National University of Computer & Emerging Sciences Peshawar
# Computer Science & Engineering
# Spring 2016
# Quiz No. 1
# Semester: Spring 2016
# Time Allowed: 1hr
# [1+4]

## Q.5
Given $n$ integers $a_1, \ldots, a_n$ (Not Sorted). Can the first four smallest numbers among $a_1, \ldots, a_n$ can be computed in $O(n)$ time without sorting the list. If yes how? If no why?


**Reason:** Because in this code, the value of some check (if-else) condition in the loop, and the final running time is not $O(n)$.

## Q.6
Use the substitution method to prove a tight asymptotic lower bound ($\Omega$-notation) on the solution to the recurrence:
$$T(n) = 4T\left(\frac{9n}{18}\right) + n^2$$

---

## page_15.jpg (`page_15.jpg`)
_Transcribed by `qwen2.5vl:3b` in 342.6s (privacy-scrubbed)_

```markdown
# University Exam Paper

## Course Name: [Course Name]
## Code: [Course Code]
## Date: [Date]
## Instructor: [Instructor(s)]
## Total Marks: [Total Marks]
## Total Questions: [Total Questions]

---

### Question 1
1. $S(n) = \frac{3}{2} \frac{3^{2n}}{2^n} + 2^n$
2. $M(n) = \frac{3}{2} \frac{3^{2n}}{2^n} + 2^n$
3. $S(n) = \frac{3}{2} \frac{3^{2n}}{2^n} + 2^n$
4. $S(n) = \frac{3}{2} \frac{3^{2n}}{2^n} + 2^n$
5. $S(n) = \frac{3}{2} \frac{3^{2n}}{2^n} + 2^n$

---

### Question 2
1. $O(n^2)$
2. $O(n^2)$

---

### Question 3
1. $O(n^2)$
2. $O(n^2)$

---

### Question 4
1. $O(n^2)$
2. $O(n^2)$

---

### Question 5
1. $O(n^2)$
2. $O(n^2)$

---

### Question 6
1. $O(n^2)$
2. $O(n^2)$

---

### Question 7
1. $O(n^2)$
2. $O(n^2)$

---

### Question 8
1. $O(n^2)$
2. $O(n^2)$

---

### Question 9
1. $O(n^2)$
2. $O(n^2)$

---

### Question 10
1. $O(n^2)$
2. $O(n^2)$

---

### Question 11
1. $O(n^2)$
2. $O(n^2)$

---

### Question 12
1. $O(n^2)$
2. $O(n^2)$

---

### Question 13
1. $O(n^2)$
2. $O(n^2)$

---

### Question 14
1. $O(n^2)$
2. $O(n^2)$

---

### Question 15
1. $O(n^2)$
2. $O(n^2)$

---

### Question 16
1. $O(n^2)$
2. $O(n^2)$

---

### Question 17
1. $O(n^2)$
2. $O(n^2)$

---

### Question 18
1. $O(n^2)$
2. $O(n^2)$

---

### Question 19
1. $O(n^2)$
2. $O(n^2)$

---

### Question 20
1. $O(n^2)$
2. $O(n^2)$

---

### Question 21
1. $O(n^2)$
2. $O(n^2)$

---

### Question 22
1. $O(n^2)$
2. $O(n^2)$

---

### Question 23
1. $O(n^2)$
2. $O(n^2)$

---

### Question 24
1. $O(n^2)$
2. $O(n^2)$

---

### Question 25
1. $O(n^2)$
2. $O(n^2)$

---

### Question 26
1. $O(n^2)$
2. $O(n^2)$

---

### Question 27
1. $O(n^2)$
2. $O(n^2)$

---

### Question 28
1. $O(n^2)$
2. $O(n^2)$

---

### Question 29
1. $O(n^2)$
2. $O(n^2)$

---

### Question 30
1. $O(n^2)$
2. $O(n^2)$

---

### Question 31
1. $O(n^2)$
2. $O(n^2)$

---

### Question 32
1. $O(n^2)$
2. $O(n^2)$

---

### Question 33
1. $O(n^2)$
2. $O(n^2)$

---

### Question 34
1. $O(n^2)$
2. $O(n^2)$

---

### Question 35
1. $O(n^2)$
2. $O(n^2)$

---

### Question 36
1. $O(n^2)$
2. $O(n^2)$

---

### Question 37
1. $O(n^2)$
2. $O(n^2)$

---

### Question 38
1. $O(n^2)$
2. $O(n^2)$

---

### Question 39
1. $O(n^2)$
2. $O(n^2)$

---

### Question 40
1. $O(n^2)$
2. $O(n^2)$

---

### Question 41
1. $O(n^2)$
2. $O(n^2)$

---

### Question 42
1. $O(n^2)$
2. $O(n^2)$

---

### Question 43
1. $O(n^2)$
2. $O(n^2)$

---

### Question 44
1. $O(n^2)$
2. $O(n^2)$

---

### Question 45
1. $O(n^2)$
2. $O(n^2)$

---

### Question 46
1. $O(n^2)$
2. $O(n^2)$

---

### Question 47
1. $O(n^2)$
2. $O(n^2)$

---

### Question 48
1. $O(n^2)$
2. $O(n^2)$

---

### Question 49
1. $O(n^2)$
2. $O(n^2)$

---

### Question 50
1. $O(n^2)$
2. $O(n^2)$

---

### Question 51
1. $O(n^2)$
2. $O(n^2)$

---

### Question 52
1. $O(n^2)$
2. $O(n^2)$

---

### Question 53
1. $O(n^2)$
2. $O(n^2)$

---

### Question 54
1. $O(n^2)$
2. $O(n^2)$

---

### Question 55
1. $O(n^2)$
2. $O(n^2)$

---

### Question 56
1. $O(n^2)$
2. $O(n^2)$

---

### Question 57
1. $O(n^2)$
2. $O(n^2)$

---

### Question 58
1. $O(n^2)$
2. $O(n^2)$

---

### Question 59
1. $O(n^2)$
2. $O(n^2)$

---

### Question 60
1. $O(n^2)$
2. $O(n^2)$

---

### Question 61
1. $O(n^2)$
2. $O(n^2)$

---

### Question 62
1. $O(n^2)$
2. $O(n^2)$

---

### Question 63
1. $O(n^2)$
2. $O(n^2)$

---

### Question 64
1. $O(n

---

## page_16.jpg (`page_16.jpg`)
_Transcribed by `qwen2.5vl:3b` in 146.7s (privacy-scrubbed)_

# National University of Computer & Emerging Sciences Peshawar Campus

## Student Information

## Examination Information
- **Program:** CS16 A & B
- **Exam Type:** Final Exam
- **Total Marks:** 85
- **Weightage:** 50%
- **Date:** 9th May, 2018
- **Time Allowed:** 3 hours
- **Course:** Design & Analysis of Algorithms
- **Instructor:** Mr. Fazl-e-Basit

## Question
**Q1:** You are asked to implement a Database for a new Telephone company. The database will contain the names and phone numbers of all its clients. For the following operations the company wants the average running time to be as small as possible:
- (i) Insert a new entry
- (ii) Search for a person's phone number
- (iii) Remove an entry from a database. What Algorithm/Data Structure will you use? Suggest an efficient solution with running time of the above mentioned three functions.

---

## page_17.jpg (`page_17.jpg`)
_Transcribed by `qwen2.5vl:3b` in 120.3s (privacy-scrubbed)_

# Question #03

T(n) = 4T(n/2) + n^3

Here
a = 4, b = 2, k = 3, p = 0

So
4 < 2^3
a < b^k

By case 3, we have
If a < b^k and p ≥ 0 then
T(n) = Θ(n^k log^p n)
T(n) = Θ(n^3 log^p n)
T(n) = Θ(n^3)

---

## page_18.jpg (`page_18.jpg`)
_Transcribed by `qwen2.5vl:3b` in 138.1s (privacy-scrubbed)_

# University Exam Paper

## Q.5 Differentiate between Divide & Conquer and Dynamic Programming: Algorithmic Strategies

### Divide & Conquer
1. **Avoid Overlapping Subproblems**
2. **Solution is Optimal**
3. **Problem is solved only with recursion**
4. **Similar structure (recursive code) is written to solve the problem**

### Dynamic Programming
1. **Handle overlapping subproblems**
2. **Optimal solution is available**
3. **Table is created to store and reuse the results**
4. **Table and recursion can be used**

## Q.6 When does the worst-case running time of Quick sort happen? Suppose that the partitioning algorithm in Quicksort always produces two subarrays, one with size n-2 and other with size 1. Write down the recurrence that represents this case and solve it using iterative/substitution method. Also draw a recursion tree for this case. Assume n is always even.

### Worst Case of Quick Sort
The worst case of Quick Sort happens when the pivot is a smallest or largest element of the array.

### Recurrence Equation
$$T(n) = T(n-2) + T(1) + O(n)$$

### Recursion Tree
```
        T(n)
       /   \
    T(n-2) T(1)
   /   \   /   \
T(n-4) T(2) T(1)
```
So on.

---

## page_19.jpg (`page_19.jpg`)
_Transcribed by `qwen2.5vl:3b` in 135.4s (privacy-scrubbed)_

# Design & Analysis of Algorithms

## Page 6 of 10

### Q.9) Write down an Algorithm (Pseudo code/C++ Syntax) for finding the k-th even number starting from 0.

Provide the following:

1. Iterative Solution
2. Recursive Solution
3. Exact number of operations required to reach the iterative solution.
4. Recurrence relation for recursive version of solution.
5. Exact running time of Iterative & Recursive solutions

### Iterative Solution

```text
for (int i = 0; i < size; i++)
    if (i % 2 == 0)
        result = i;
```

### Recursive Solution

```text
fun(int size)
    if (size == 0)
        return 0;
    else
        return 2 * fun(size - 1);
```

### Recurrence Relation for Recursive Version of Solution

$$T(n) = \begin{cases}
0 & \text{otherwise} \\
T(n-1) + 1 & \text{if } n \geq 1
\end{cases}$$

### Running Time of an Iterative Solution

$$\sum_{i=1}^{n} 1 = n$$

### Running Time of an Recursive Solution

$$T(n) = \Theta(n)$$

---

## page_20.jpg (`page_20.jpg`)
_Transcribed by `qwen2.5vl:3b` in 166.2s (privacy-scrubbed)_

# Course Name: Design & Analysis of Algorithms
# Code: [10 marks]
# Date: [UNCLEAR]
# Instructor(s): [UNCLEAR]
# Total Marks: [10 marks]
# Total Questions: 4

## Q.3
Insertion sort can be expressed as a recursive procedure as follows. In order to sort $A[1 \ldots n]$, we recursively sort $A[1 \ldots n-1]$ and then insert $A[n]$ into the sorted array $A[1 \ldots n-1]$.

Write a recurrence of this recursive version of insertion sort and solve that recurrence.


As
$$T(n) = \begin{cases} 
\Theta(1) & \text{otherwise} \\
T(n-1) + n & c \geq 1 
\end{cases}$$

is from above

$$T(n) = T(n-1) + n$$


where

$$T(n-1) = T(n-2) + n$$


$$T(n-2) = T(n-3) + n$$


Putting ① and ② in A, we get,

$$T(n) = \frac{n(n-1)}{2}$$


which is exactly,

$$T(n) = O(n^2)$$


Thus, $O(n^2)$ will be running time of Insertion Sort.

## Q.4
Use the definition of Big-Oh notation (O) to prove that: $0.01 \cdot n \cdot \lg(n) - 2000n + 6$ is $O(n \cdot \lg(n))$.

For Big-Oh notation

$$f(n) \leq cn \cdot \lg(n)$$


is

$$0.01 \cdot n \cdot \lg(n) - 2000n + 6 \leq cn \cdot \lg(n)$$


Dividing both sides by $n$

$$0.01 \cdot \lg(n) - 2000 + \frac{6}{n} \leq c \cdot \lg(n)$$


From this if $c \geq 1$ it
left hand side is always
less than right hand side
$\left(\lg(n)\right)$

where $n = 1$

So
Running time = $O(n \cdot \lg(n))$.

---

## page_21.jpg (`page_21.jpg`)
_Transcribed by `qwen2.5vl:3b` in 123.8s (privacy-scrubbed)_

# Question #01

$\overline{T(n)} = 4\sqrt{\left(\frac{n}{2}\right)} + n$

**Analysis:**
- $a = 4$, $b = 2$, $k = 1$, $p = 0$
- $a > b^k$
- $4 > 2$

**By Case 1 we have:**
- If $a > b^k$
  - $\overline{T(n)} = \Theta(n^{\log b})$
  - $\overline{T(n)} = \Theta(n^{2\log 2})$
  - $\Rightarrow \overline{T(n)} = \Theta(n^2)$

---

## page_22.jpg (`page_22.jpg`)
_Transcribed by `qwen2.5vl:3b` in 345.3s (privacy-scrubbed)_

```markdown
# Q.6) When does the worst-case running time of quick sort happen? Suppose that the partitioning algorithm in Quicksort always produces two subarrays, one with size n-2 and other with size 1. Write down the recurrence that represents this case and solve it using iterative/substitution method. Also draw a recursion tree for this case. Assume n is always even.

---

## page_23.jpg (`page_23.jpg`)
_Transcribed by `qwen2.5vl:3b` in 131.8s (privacy-scrubbed)_

# Question #02


$$T(n) = 4T\left(\frac{n}{2}\right) + n^2$$


Here
- $a = 4$
- $b = 2$
- $k = 2$
- $p = 0$

- $a = b^k$
- $b = 4$

So, by case ②, we have,
If $a = b^k$ and $p \geq -1$ then

$$T(n) = \Theta\left(n^{\frac{1}{2} \log b^a} \log^{p+1} n\right)$$


$$T(n) = \Theta\left(n^{\frac{1}{2} \log 4^2} \log^{p+1} n\right)$$


$$T(n) = \Theta\left(n^2 \log n\right)$$


---

## page_24.jpg (`page_24.jpg`)
_Transcribed by `qwen2.5vl:3b` in 341.9s (privacy-scrubbed)_

```markdown
# Design & Analysis of Algorithms

## Q.5
- **Given:** $T(n) = 2T(n-1) + \Theta(1)$
- **Assume:** $T(n)$ is constant for $n \leq 1$.
- **Objective:** Find asymptotic upper and lower bounds for $T(n)$.

---

## page_25.jpg (`page_25.jpg`)
_Transcribed by `qwen2.5vl:3b` in 133.5s (privacy-scrubbed)_

# National University
## Quiz No 2
## (10 Minutes)

**Q1.** Assume that you want to sort an array of n numbers, each of which is a member of the set {0, 1, 2, 3, 4}. A sample input for n = 6 is [3, 1, 0, 3, 4, 3]. Describe an optimal algorithm to solve this problem and prove that your solution is optimal in comparison with any other possible solution.

| Array of n = 6 | 3 | 1 | 0 | 3 | 4 | 3 |
|-----------------|---|---|---|---|---|---|
| max number is 4! | 4! | 4! | 4! | 4! | 4! | 4! |
| Assume 4! index size of array: | 0 | 0 | 0 | 0 | 0 | 0 |
| Combine Input array with Array and Array index set zero - | 1 | 1 | 1 | 1 | 1 | 1 |

---

## page_26.jpg (`page_26.jpg`)
_Transcribed by `qwen2.5vl:3b` in 343.5s (privacy-scrubbed)_

```markdown
# University Exam Paper

## Course Name: Algorithms
## Code: [Course Code]
## Instructor: [Instructor Name]
## Date: [Exam Date]
## Time: [Exam Time]
## Total Marks: [Total Marks]

---

### Question 3
In Tree representation of an 'n' element heap, the height is more precisely $O(\lg n)$ or $\Omega(\lg n)$.
Choose one of the mentioned bounds and justify your answer.

In Tree representation of heap with 'n' elements will have height of $O(\lg n)$ because if the 'n' is 6 then it will have height of 3 and if 'n' is 8 then height will be 3. This is why height is more precisely $O(\lg n)$.

There are cases that one level may not have elements except only 1. In third case only upper bound is suitable.

---

### Question 4
Keeping in mind the Array & Tree based representations of an 'n' element heap, the running time of Max-Heapify() on a node of height 'h' will be $O(\lg n)$ or $O(h)$. Can it be $\Omega(\lg n)$ or $O(n)$? If yes how? If no why? [3+3]

The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 5
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 6
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 7
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 8
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 9
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 10
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 11
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 12
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 13
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 14
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 15
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 16
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 17
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 18
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 19
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 20
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 21
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 22
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 23
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 24
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not heapify if its parent is already.

---

### Question 25
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all level to the root of Heap. It can't be $\Omega(\lg n)$ because element may not

---

## page_27.jpg (`page_27.jpg`)
_Transcribed by `qwen2.5vl:3b` in 160.0s (privacy-scrubbed)_

# National University
## Computer & Emerging Sciences Behawar Campus
## Program: CS54 & B
## Semester: Spring - 2016
## Time Allowed: 1 hour
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Exam: Sessional - 1
## Date: 24th February, 2016
## Total Marks: 30
## Weightage: 15%
## Question: Attempt all questions. NO ANSWER SHEET REQUIRED

### Question 1
**Given recurrence relation:** $T(n) = 2T(n-1) + \Theta(1)$

**Assume that $T(n)$ is constant for $n \leq 1$.**

**Upper Bound:**
- $T(n) = 2T(n-1) + \Theta(1)$
- Let $T(n) = \Theta(\lg n)$
- $T(n) \leq c \lg n$
- $T(n-1) = \lg (n-1)$

**Putting eq. ② in eq. ①:**
- $2 \lg (n-1) + 1 = \lg (n)$
- $\lg n \leq c \lg n$

**Lower Bound:**
- Let $T(n) = \Omega(\lg n)$
- $T(n) \geq c \lg n$
- $T(n-1) = \lg (n-1)$

**Putting eq. ② in eq. ①:**
- $c \lg n \geq 2 \lg (n-1) + 1$
- $c \lg n \geq 2 \lg (n-1) + 1$
- $c \lg n \geq 2 \lg (n-1)$

**Conclusion:**
- $1 \geq c$
- Hence proved.

- $\Theta(\lg n)$

---

## page_28.jpg (`page_28.jpg`)
_Transcribed by `qwen2.5vl:3b` in 344.1s (privacy-scrubbed)_

```markdown
# University Exam Paper

## Course Name: [Course Name]
## Code: [Code]
## Date: [Date]
## Instructor: [Instructor(s)]
## Total Marks: [Total Marks]
## Total Questions: [Total Questions]

---

### Question 5
Given an array $a_1, a_2, \ldots, a_n$ (not sorted). Can the first four smallest numbers among $a_1, a_2, \ldots, a_n$ be computed in $O(n)$ time without sorting the list? If yes, how? If not, why?

---

### Question 6
Use the substitution method to prove a tight asymptotic lower bound (Ω-notation) on the solution to the recurrence:

$$T(n) = 4T\left(\frac{n}{18}\right) + n^2$$


---

### Question 7
Let $T(n) = \Theta(n^2)$

---

### Question 8
Let $T(n) = \Omega(n^2)$

---

### Question 9
Let $T(n) = \Omega(n^2)$

---

### Question 10
Let $T(n) = \Omega(n^2)$

---

### Question 11
Let $T(n) = \Omega(n^2)$

---

### Question 12
Let $T(n) = \Omega(n^2)$

---

### Question 13
Let $T(n) = \Omega(n^2)$

---

### Question 14
Let $T(n) = \Omega(n^2)$

---

### Question 15
Let $T(n) = \Omega(n^2)$

---

### Question 16
Let $T(n) = \Omega(n^2)$

---

### Question 17
Let $T(n) = \Omega(n^2)$

---

### Question 18
Let $T(n) = \Omega(n^2)$

---

### Question 19
Let $T(n) = \Omega(n^2)$

---

### Question 20
Let $T(n) = \Omega(n^2)$

---

### Question 21
Let $T(n) = \Omega(n^2)$

---

### Question 22
Let $T(n) = \Omega(n^2)$

---

### Question 23
Let $T(n) = \Omega(n^2)$

---

### Question 24
Let $T(n) = \Omega(n^2)$

---

### Question 25
Let $T(n) = \Omega(n^2)$

---

### Question 26
Let $T(n) = \Omega(n^2)$

---

### Question 27
Let $T(n) = \Omega(n^2)$

---

### Question 28
Let $T(n) = \Omega(n^2)$

---

### Question 29
Let $T(n) = \Omega(n^2)$

---

### Question 30
Let $T(n) = \Omega(n^2)$

---

### Question 31
Let $T(n) = \Omega(n^2)$

---

### Question 32
Let $T(n) = \Omega(n^2)$

---

### Question 33
Let $T(n) = \Omega(n^2)$

---

### Question 34
Let $T(n) = \Omega(n^2)$

---

### Question 35
Let $T(n) = \Omega(n^2)$

---

### Question 36
Let $T(n) = \Omega(n^2)$

---

### Question 37
Let $T(n) = \Omega(n^2)$

---

### Question 38
Let $T(n) = \Omega(n^2)$

---

### Question 39
Let $T(n) = \Omega(n^2)$

---

### Question 40
Let $T(n) = \Omega(n^2)$

---

### Question 41
Let $T(n) = \Omega(n^2)$

---

### Question 42
Let $T(n) = \Omega(n^2)$

---

### Question 43
Let $T(n) = \Omega(n^2)$

---

### Question 44
Let $T(n) = \Omega(n^2)$

---

### Question 45
Let $T(n) = \Omega(n^2)$

---

### Question 46
Let $T(n) = \Omega(n^2)$

---

### Question 47
Let $T(n) = \Omega(n^2)$

---

### Question 48
Let $T(n) = \Omega(n^2)$

---

### Question 49
Let $T(n) = \Omega(n^2)$

---

### Question 50
Let $T(n) = \Omega(n^2)$

---

### Question 51
Let $T(n) = \Omega(n^2)$

---

### Question 52
Let $T(n) = \Omega(n^2)$

---

### Question 53
Let $T(n) = \Omega(n^2)$

---

### Question 54
Let $T(n) = \Omega(n^2)$

---

### Question 55
Let $T(n) = \Omega(n^2)$

---

### Question 56
Let $T(n) = \Omega(n^2)$

---

### Question 57
Let $T(n) = \Omega(n^2)$

---

### Question 58
Let $T(n) = \Omega(n^2)$

---

### Question 59
Let $T(n) = \Omega(n^2)$

---

### Question 60
Let $T(n) = \Omega(n^2)$

---

### Question 61
Let $T(n) = \Omega(n^2)$

---

### Question 62
Let $T(n) = \Omega(n^2)$

---

### Question 63
Let $T(n) = \Omega(n^2)$

---

### Question 64
Let $T(n) = \Omega(n^2)$

---

### Question 65
Let $T(n) = \Omega(n^2)$

---

### Question 66
Let $T(n) = \Omega(n^2)$

---

### Question 67
Let $T(n) = \Omega(n^2)$

---

### Question 68
Let $T(n) = \Omega(n^2)$

---

### Question 69
Let $T(n) = \Omega(n^2)$

---

### Question 70
Let $T(n) = \Omega(n^2)$

---

### Question 71
Let $T(n) = \Omega(n^2)$

---

### Question 72
Let $T(n) = \Omega(n^2)$

---

### Question 73
Let $T(n) = \Omega(n^2)$

---

### Question 74
Let $T(n) = \Omega(n^2)$

---

### Question 75
Let $T(n) = \Omega(n^2)$

---

### Question 76
Let $T(n) = \Omega(n^2)$

---

### Question 77
Let $T(n) = \Omega(n^2)$

---

### Question 78
Let $T(n) = \Omega(n^2)$

---

### Question 79
Let $T(n) = \Omega(n^2)$

---

### Question 80
Let $T(n) = \Omega(n^2)$

---

### Question 81
Let $T(n) = \Omega(n^2)$

---

### Question 82
Let $T(n) = \Omega(n^2)$

---

### Question 83
Let $T(n) = \Omega(n^2)$

---

### Question 84
Let $T(n) = \Omega(n^2)$

---

### Question 85
Let $T(n) = \Omega(n^2)$

---

### Question 86
Let $

---

## page_29.jpg (`page_29.jpg`)
_Transcribed by `qwen2.5vl:3b` in 343.3s (privacy-scrubbed)_

```markdown
# University Exam Paper

## Course Name: Algorithms
## Code: [Course Code]
## Instructor: [Instructor Name]
## Date: [Exam Date]
## Time: [Exam Time]
## Total Marks: [Total Marks]

---

### Question 1
In a tree representation of an `n`-element heap, the height of the heap will be $O(\lg n)$ because if the height is 3, then it will have height of 3 and if n is 8, then height will be 3. This is why height is more precisely $O(\lg n)$. There are chances that one level may not have elements except only 1, in that case only upper bound is suitable.

---

### Question 2
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 3
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 4
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 5
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 6
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 7
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 8
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 9
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 10
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 11
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 12
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 13
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 14
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 15
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 16
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 17
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 18
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 19
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 20
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 21
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 22
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 23
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 24
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go through all levels to the root of Heap. It can't be $O(\lg n)$ because element may not heapify if its parent is already.

---

### Question 25
The running time of Max-Heapify is $O(\lg n)$ because there is a possible that the element which is needed to heapify may go

---

## page_30.jpg (`page_30.jpg`)
_Transcribed by `qwen2.5vl:3b` in 165.8s (privacy-scrubbed)_

# Question #03
Marks: 5+8

A. Discuss Uniform Cost search and A* search algorithms in terms of completeness, optimality, time and space complexity.

B. Given the initial population states of 8-Queen problem and their fitness (28 being the goal). Discuss the steps involved using Genetic Algorithm (GA) in generating the first generation of states.

| Fitness | States |
|---------|---------|
| 24748552 | 24 |
| 32752411 | 23 |
| 24415124 | 20 |
| 32543213 | 11 |

# Question #04
Marks: 3+4+10+4

A. What is a perceptron? Also comment on the representational power as well as limitations of a single perceptron.

B. Give an example of a perceptron with two inputs and converged weights that implements a Boolean OR function.

C. Derive a gradient descent training rule for a single unit with inputs $x_1, x_2, ..., x_n$ and output $O$, where $O = w_1x_1 + w_2x_2^2 + ... + w_nx_n^2$.

D. What are the advantages of stochastic gradient descent? Suggest changes in the following algorithm to make it stochastic/incremental gradient descent.

| Gradient Descent (training examples) |
|----------------------------------------|
| Each training example is a pair of the form $(\vec{x}, t)$, where $\vec{x}$ is the vector of input values, and $t$ is the target output value. $\eta$ is the learning rate (e.g., 0.05). |
| 1. Initialize each $\Delta w_i$ to some small random value. |
| 2. Until the termination condition is met, do: |
| 3. For each $(i, t)$ in training examples, do: |
| 4. Input the instance $\vec{x}$ to the unit and compute the output $a$. |
| 5. For each linear unit weight $w_i$, do: |
| 6. $\Delta w_i = \Delta w_i + \eta (a - t) x_i$ |
| 7. For each linear unit weight $w_i$, do: |
| 8. $w_i = w_i + \Delta w_i$ |

---

## page_31.jpg (`page_31.jpg`)
_Transcribed by `qwen2.5vl:3b` in 149.9s (privacy-scrubbed)_

# 0.2

Assume that you want to sort an array of n numbers, each of which is a member of the set {0, 1, 2, 3}. Describe an optimal algorithm to solve this problem and prove that it is optimal in comparison with any other possible solution.

# 0.3

Assume that you want to find the maximum value in an array of n numbers, each of which is a member of the set {0, 1, 2, 3}. Describe an optimal algorithm to solve this problem and prove that it is optimal in comparison with any other possible solution.

# 0.4

Assume that you want to find the minimum value in an array of n numbers, each of which is a member of the set {0, 1, 2, 3}. Describe an optimal algorithm to solve this problem and prove that it is optimal in comparison with any other possible solution.

# 0.5

Assume that you want to find the average value in an array of n numbers, each of which is a member of the set {0, 1, 2, 3}. Describe an optimal algorithm to solve this problem and prove that it is optimal in comparison with any other possible solution.

# 0.6

Assume that you want to find the median value in an array of n numbers, each of which is a member of the set {0, 1, 2, 3}. Describe an optimal algorithm to solve this problem and prove that it is optimal in comparison with any other possible solution.

# 0.7

Assume that you want to find the mode value in an array of n numbers, each of which is a member of the set {0, 1, 2, 3}. Describe an optimal algorithm to solve this problem and prove that it is optimal in comparison with any other possible solution.

---

## page_32.jpg (`page_32.jpg`)
_Transcribed by `qwen2.5vl:3b` in 344.4s (privacy-scrubbed)_

```markdown
# Course Name: [Course Name]
# Code: [Code]
# Date: [Date]
# Instructor(s): [Instructor(s)]
# Total Marks: [Total Marks]
# Total Questions: [Total Questions]

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## CLO
- [10 marks]

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## Pseudocode
```text
function longestPath(node x):
    if node x is a leaf:
        return 1
    else:
        leftPath = longestPath(node x.left)
        rightPath = longestPath(node x.right)
        return max(leftPath, rightPath) + 1
```

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## Pseudocode
```text
function longestPath(node x):
    if node x is a leaf:
        return 1
    else:
        leftPath = longestPath(node x.left)
        rightPath = longestPath(node x.right)
        return max(leftPath, rightPath) + 1
```

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## Pseudocode
```text
function longestPath(node x):
    if node x is a leaf:
        return 1
    else:
        leftPath = longestPath(node x.left)
        rightPath = longestPath(node x.right)
        return max(leftPath, rightPath) + 1
```

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## Pseudocode
```text
function longestPath(node x):
    if node x is a leaf:
        return 1
    else:
        leftPath = longestPath(node x.left)
        rightPath = longestPath(node x.right)
        return max(leftPath, rightPath) + 1
```

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## Pseudocode
```text
function longestPath(node x):
    if node x is a leaf:
        return 1
    else:
        leftPath = longestPath(node x.left)
        rightPath = longestPath(node x.right)
        return max(leftPath, rightPath) + 1
```

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## Pseudocode
```text
function longestPath(node x):
    if node x is a leaf:
        return 1
    else:
        leftPath = longestPath(node x.left)
        rightPath = longestPath(node x.right)
        return max(leftPath, rightPath) + 1
```

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## Pseudocode
```text
function longestPath(node x):
    if node x is a leaf:
        return 1
    else:
        leftPath = longestPath(node x.left)
        rightPath = longestPath(node x.right)
        return max(leftPath, rightPath) + 1
```

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## Pseudocode
```text
function longestPath(node x):
    if node x is a leaf:
        return 1
    else:
        leftPath = longestPath(node x.left)
        rightPath = longestPath(node x.right)
        return max(leftPath, rightPath) + 1
```

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## Pseudocode
```text
function longestPath(node x):
    if node x is a leaf:
        return 1
    else:
        leftPath = longestPath(node x.left)
        rightPath = longestPath(node x.right)
        return max(leftPath, rightPath) + 1
```

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## Pseudocode
```text
function longestPath(node x):
    if node x is a leaf:
        return 1
    else:
        leftPath = longestPath(node x.left)
        rightPath = longestPath(node x.right)
        return max(leftPath, rightPath) + 1
```

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## Pseudocode
```text
function longestPath(node x):
    if node x is a leaf:
        return 1
    else:
        leftPath = longestPath(node x.left)
        rightPath = longestPath(node x.right)
        return max(leftPath, rightPath) + 1
```

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## Pseudocode
```text
function longestPath(node x):
    if node x is a leaf:
        return 1
    else:
        leftPath = longestPath(node x.left)
        rightPath = longestPath(node x.right)
        return max(leftPath, rightPath) + 1
```

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## Pseudocode
```text
function longestPath(node x):
    if node x is a leaf:
        return 1
    else:
        leftPath = longestPath(node x.left)
        rightPath = longestPath(node x.right)
        return max(leftPath, rightPath) + 1
```

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## Pseudocode
```text
function longestPath(node x):
    if node x is a leaf:
        return 1
    else:
        leftPath = longestPath(node x.left)
        rightPath = longestPath(node x.right)
        return max(leftPath, rightPath) + 1
```

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## Pseudocode
```text
function longestPath(node x):
    if node x is a leaf:
        return 1
    else:
        leftPath = longestPath(node x.left)
        rightPath = longestPath(node x.right)
        return max(leftPath, rightPath) + 1
```

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## Pseudocode
```text
function longestPath(node x):
    if node x is a leaf:
        return 1
    else:
        leftPath = longestPath(node x.left)
        rightPath = longestPath(node x.right)
        return max(leftPath, rightPath) + 1
```

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

## Pseudocode
```text
function longestPath(node x):
    if node x is a leaf:
        return 1
    else:
        leftPath = longestPath(node x.left)
        rightPath = longestPath(node x.right)
        return max(leftPath, rightPath) + 1
```

## Question 0.9
Show that the longest path from a node x to any other descendant leaf has length at most $O(\log n)$.

##

---

## page_33.jpg (`page_33.jpg`)
_Transcribed by `qwen2.5vl:3b` in 343.2s (privacy-scrubbed)_

```markdown
# Computer & Emerging Sciences Peelaw Campus

## Program: CS13A&B
## Course: Design & Analysis of Algorithms
## Instructor: Mr. Fazl-e-Basit
## Date: 17th April, 2015
## Time Allowed: 1 hour
## Total Marks: 30
## Weightage: 15%

### Question 1
Name at least three recursive algorithms whose recurrence can be expressed as attached. Compute the running time extracted from the given recurrence.

$$T(n) = \begin{cases} 
\Theta(1) & n \leq 2 \\
T\left(\frac{n}{2}\right) + \Theta(1) & n > 2 
\end{cases}$$

$T(n) = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} 2^i$

$T(n) = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i}$

$T(n) = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor \log_2 n \rfloor} \frac{\log_2 n}{2^i} = \Theta(n) + \sum_{i=0}^{\lfloor

---

## page_34.jpg (`page_34.jpg`)
_Transcribed by `qwen2.5vl:3b` in 118.6s (privacy-scrubbed)_

0.3) Assume an array or tree-based representation of Max-Heap filled with 'n' integers. A real number 'x' is input at runtime. Propose an algorithm in plain English or in the form of pseudocode to determine whether the 'k'th largest element in the heap is less than or equal to 'x'. Provide that you are not asked to find the 'k'th largest element in the heap itself. Running time of your algorithm should be at most O(k log n). Applying heap sort kind of algorithm in O(k log n) is not required.

(1) [Solution]

(2) [Solution]

(3) [Solution]

(4) [Solution]

(5) [Solution]

(6) [Solution]

---

## page_35.jpg (`page_35.jpg`)
_Transcribed by `qwen2.5vl:3b` in 342.6s (privacy-scrubbed)_

```markdown
Q.6) When does the worst-case running time of quick sort happen? Suppose that the partitioning algorithm in Quicksort always produces two subarrays, one with size n-2 and other with size 1. Write down the recurrence that represents this case and solve it using iterative/substitution method. Also draw a recursion tree for this case. Assume n is always even.

Answer:
The worst-case running time of quick sort happens when on each call it places one element at the correct position.

The recurrence will be:
$$T(n) = T(n-2) + T(1) + \Theta(n)$$

The solution using the substitution method:
Let $T(n) = T(n-2) + T(1) + \Theta(n)$

Substitute $T(n-2) = T(n-4) + T(1) + \Theta(n-2)$

Substitute $T(n-4) = T(n-6) + T(1) + \Theta(n-4)$

Continue this process until $T(1) = T(1) + \Theta(1)$

Summing up all the terms, we get:
$$T(n) = T(1) + \Theta(n) + \Theta(n-2) + \Theta(n-4) + \ldots + \Theta(1)$$

Since $T(1) = \Theta(1)$, the recurrence simplifies to:
$$T(n) = \Theta(n) + \Theta(n) + \Theta(n) + \ldots + \Theta(n)$$

There are $\frac{n}{2}$ terms, so:
$$T(n) = \Theta(n) \cdot \frac{n}{2} = \Theta(n^2)$$

The recursion tree for this case is:
```
      T(n)
     /   \
   T(n-2) T(1)
  /   \   /   \
T(n-4) T(1) T(n-4) T(1)
/ \  / \  / \  / \  / \
T(n-6) T(1) T(n-6) T(1) T(n-6) T(1) T(n-6) T(1)
/ \  / \  / \  / \  / \  / \  / \  / \  / \  / \  / \
T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8) T(1) T(n-8

---

## page_36.jpg (`page_36.jpg`)
_Transcribed by `qwen2.5vl:3b` in 174.9s (privacy-scrubbed)_

# University Exam Paper

## Course Name: Design & Analysis of Algorithms
## Code: 2023-2024-001
## Instructor: [Instructor Name]
## Date: [Date]
## Time: [Time]
## Total Marks: [Total Marks]

---

### Q.51: Difference between Divide & Conquer and Dynamic Programming

#### Divide & Conquer
1. **Solution is not optimal.**
2. **Paddle overloading.**
3. **Problem is solved only with recursion.**
4. **Table are stored and not applied.**
5. **Table is written to solve the problem.**

#### Dynamic Programming
1. **Solution is optimal.**
2. **Paddle overloading.**
3. **Problem is solved with recursion.**
4. **Table are stored and not applied.**
5. **Table is written to solve the problem.**

---

### Q.52: When does the worst-case running time of Quick sort happen? Suppose the sentinel algorithm represents this case and solve it using insertion sort method. Also draw a recursion tree for this case. Assume n is always even.

#### Worst Case of Quick Sort
1. **Worst case of Quick Sort can happen when the pivot is a smallest or largest element of array.**
2. **Recurrence Equation:**
   
$$T(n) = T(n-2) + T(1) + O(n)$$


---

### Recursion Tree

```
        T(n)
       /   \
    T(n-2)  T(1)
   /   \   /   \
T(n-4) T(n-2) T(1)
```

---

### Pseudocode / Code

```text
// Pseudocode for Quick Sort
function quicksort(arr, low, high) {
    if (low < high) {
        // Partition the array
        let pivotIndex = partition(arr, low, high);
        // Recursively sort the elements before and after partition
        quicksort(arr, low, pivotIndex - 1);
        quicksort(arr, pivotIndex + 1, high);
    }
}

function partition(arr, low, high) {
    // Choose the pivot element
    let pivot = arr[high];
    let i = low - 1;
    for (let j = low; j < high; j++) {
        if (arr[j] < pivot) {
            i++;
            swap(arr, i, j);
        }
    }
    swap(arr, i + 1, high);
    return i + 1;
}

function swap(arr, i, j) {
    let temp = arr[i];
    arr[i] = arr[j];
    arr[j] = temp;
}

---

## page_37.jpg (`page_37.jpg`)
_Transcribed by `qwen2.5vl:3b` in 346.1s (privacy-scrubbed)_

```markdown
# University Exam Paper

## Course Name: [Course Name]
## Code: [Course Code]
## Date: [Exam Date]
## Instructor: [Instructor Name]
## Time: [Exam Time]
## Total Marks: [Total Marks]

---

### Question 1
[Question 1]

---

### Question 2
[Question 2]

---

### Question 3
[Question 3]

---

### Question 4
[Question 4]

---

### Question 5
[Question 5]

---

### Question 6
[Question 6]

---

### Question 7
[Question 7]

---

### Question 8
[Question 8]

---

### Question 9
[Question 9]

---

### Question 10
[Question 10]

---

### Question 11
[Question 11]

---

### Question 12
[Question 12]

---

### Question 13
[Question 13]

---

### Question 14
[Question 14]

---

### Question 15
[Question 15]

---

### Question 16
[Question 16]

---

### Question 17
[Question 17]

---

### Question 18
[Question 18]

---

### Question 19
[Question 19]

---

### Question 20
[Question 20]

---

### Question 21
[Question 21]

---

### Question 22
[Question 22]

---

### Question 23
[Question 23]

---

### Question 24
[Question 24]

---

### Question 25
[Question 25]

---

### Question 26
[Question 26]

---

### Question 27
[Question 27]

---

### Question 28
[Question 28]

---

### Question 29
[Question 29]

---

### Question 30
[Question 30]

---

### Question 31
[Question 31]

---

### Question 32
[Question 32]

---

### Question 33
[Question 33]

---

### Question 34
[Question 34]

---

### Question 35
[Question 35]

---

### Question 36
[Question 36]

---

### Question 37
[Question 37]

---

### Question 38
[Question 38]

---

### Question 39
[Question 39]

---

### Question 40
[Question 40]

---

### Question 41
[Question 41]

---

### Question 42
[Question 42]

---

### Question 43
[Question 43]

---

### Question 44
[Question 44]

---

### Question 45
[Question 45]

---

### Question 46
[Question 46]

---

### Question 47
[Question 47]

---

### Question 48
[Question 48]

---

### Question 49
[Question 49]

---

### Question 50
[Question 50]

---

### Question 51
[Question 51]

---

### Question 52
[Question 52]

---

### Question 53
[Question 53]

---

### Question 54
[Question 54]

---

### Question 55
[Question 55]

---

### Question 56
[Question 56]

---

### Question 57
[Question 57]

---

### Question 58
[Question 58]

---

### Question 59
[Question 59]

---

### Question 60
[Question 60]

---

### Question 61
[Question 61]

---

### Question 62
[Question 62]

---

### Question 63
[Question 63]

---

### Question 64
[Question 64]

---

### Question 65
[Question 65]

---

### Question 66
[Question 66]

---

### Question 67
[Question 67]

---

### Question 68
[Question 68]

---

### Question 69
[Question 69]

---

### Question 70
[Question 70]

---

### Question 71
[Question 71]

---

### Question 72
[Question 72]

---

### Question 73
[Question 73]

---

### Question 74
[Question 74]

---

### Question 75
[Question 75]

---

### Question 76
[Question 76]

---

### Question 77
[Question 77]

---

### Question 78
[Question 78]

---

### Question 79
[Question 79]

---

### Question 80
[Question 80]

---

### Question 81
[Question 81]

---

### Question 82
[Question 82]

---

### Question 83
[Question 83]

---

### Question 84
[Question 84]

---

### Question 85
[Question 85]

---

### Question 86
[Question 86]

---

### Question 87
[Question 87]

---

### Question 88
[Question 88]

---

### Question 89
[Question 89]

---

### Question 90
[Question 90]

---

### Question 91
[Question 91]

---

### Question 92
[Question 92]

---

### Question 93
[Question 93]

---

### Question 94
[Question 94]

---

### Question 95
[Question 95]

---

### Question 96
[Question 96]

---

### Question 97
[Question 97]

---

### Question 98
[Question 98]

---

### Question 99
[Question 99]

---

### Question 100
[Question 100]

---

### Question 101
[Question 101]

---

### Question 102
[Question 102]

---

### Question 103
[Question 103]

---

### Question 104
[Question 104]

---

### Question 105
[Question 105]

---

### Question 106
[Question 106]

---

### Question 107
[Question 107]

---

### Question 108
[Question 108]

---

### Question 109
[Question 109]

---

### Question 110
[Question 110]

---

### Question 111
[Question 111]

---

### Question 112
[Question 112]

---

### Question 113
[Question 113]

---

### Question 114
[Question 114]

---

### Question 115
[Question 115]

---

### Question 116
[Question 116]

---

### Question 117
[Question 117]

---

### Question 118
[Question 118]

---

### Question 119
[Question 119]

---

### Question 120
[Question 120]

---

### Question 121
[Question 121]

---

### Question 122
[Question 122]

---

### Question 123
[Question 123]

---

### Question 124
[Question 124]

---

### Question 125
[Question 125]

---

### Question 126
[Question 126]

---

### Question 127
[Question 127]

---

### Question 128
[Question 128]

---

### Question 129
[Question

---

## page_38.jpg (`page_38.jpg`)
_Transcribed by `qwen2.5vl:3b` in 342.6s (privacy-scrubbed)_

```markdown
# National University
## Computer Engineering (BSc) Programme
## CSE 6011
## Course Design & Analysis of Algorithms
## Exam Paper
## Sessional - 1
## Total Marks: 30
## Date: 24th February 2016
## Instructor: Mr. Fadzil.class
## Time: 2.50 + 2.50

### Question 1
Q1. Give asymptotic upper and lower bounds for the recurrence $T(n) = 2T(n-1) + O(1)$. Assume that $T(1) = 2T(0) + 1 = O(1)$. Let $T(n) = \alpha T(n-1) + O(1)$.

### Upper Bound
$T(n) = \alpha T(n-1) + O(1)$

### Lower Bound
$T(n) = \Omega(1)$

### Proof
Let $T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Upper Bound
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Lower Bound
$T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n) = \Omega(1)$

### Proof of Asymptotic Analysis
$T(n) = \alpha T(n-1) + O(1)$

1. $T(n) = \alpha T(n-1) + O(1)$
2. $T(n

---

## page_39.jpg (`page_39.jpg`)
_Transcribed by `qwen2.5vl:3b` in 139.3s (privacy-scrubbed)_

# National University
## Computer Science & Engineering Department
## Computer Architecture & Design of Algorithms
## Exam Session: Summer 2022
## Date: 12th June 2022
## Time: 10:00 AM to 12:00 PM
## Instructor: Mr. Faridh
## Total Marks: 10

---

### Question 1
What is the largest possible number of internal nodes in a Red-Black Tree with height $h$? In case of a black height $k$, it will be [10 marks]

---

### Question 2
What are the drawbacks/problems of Counting Sort? [10 marks]

---

### Question 3
If the largest number in an array is greater than the size of array, then performance of counting sort will be worse and it can be equal to $n^2$ or greater than that. [10 marks]

---

### Question 4
What is the largest possible number of internal nodes in a Red-Black Tree with height $h$? In case of a black height $k$, it will be [10 marks]

---

### Question 5
What are the drawbacks/problems of Counting Sort? [10 marks]

---

### Question 6
If the largest number in an array is greater than the size of array, then performance of counting sort will be worse and it can be equal to $n^2$ or greater than that. [10 marks]

---

## page_40.jpg (`page_40.jpg`)
_Transcribed by `qwen2.5vl:3b` in 342.1s (privacy-scrubbed)_

```markdown
# University Exam Paper

## Course Name: Computer Programming
## Code: CS101
## Date: [Date]
## Instructor: [Instructor]
## Total Marks: [Total Marks]

---

### Question 1
[Question 1]

---

### Question 2
[Question 2]

---

### Question 3
[Question 3]

---

### Question 4
[Question 4]

---

### Question 5
[Question 5]

---

### Question 6
[Question 6]

---

### Question 7
[Question 7]

---

### Question 8
[Question 8]

---

### Question 9
[Question 9]

---

### Question 10
[Question 10]

---

### Question 11
[Question 11]

---

### Question 12
[Question 12]

---

### Question 13
[Question 13]

---

### Question 14
[Question 14]

---

### Question 15
[Question 15]

---

### Question 16
[Question 16]

---

### Question 17
[Question 17]

---

### Question 18
[Question 18]

---

### Question 19
[Question 19]

---

### Question 20
[Question 20]

---

### Question 21
[Question 21]

---

### Question 22
[Question 22]

---

### Question 23
[Question 23]

---

### Question 24
[Question 24]

---

### Question 25
[Question 25]

---

### Question 26
[Question 26]

---

### Question 27
[Question 27]

---

### Question 28
[Question 28]

---

### Question 29
[Question 29]

---

### Question 30
[Question 30]

---

### Question 31
[Question 31]

---

### Question 32
[Question 32]

---

### Question 33
[Question 33]

---

### Question 34
[Question 34]

---

### Question 35
[Question 35]

---

### Question 36
[Question 36]

---

### Question 37
[Question 37]

---

### Question 38
[Question 38]

---

### Question 39
[Question 39]

---

### Question 40
[Question 40]

---

### Question 41
[Question 41]

---

### Question 42
[Question 42]

---

### Question 43
[Question 43]

---

### Question 44
[Question 44]

---

### Question 45
[Question 45]

---

### Question 46
[Question 46]

---

### Question 47
[Question 47]

---

### Question 48
[Question 48]

---

### Question 49
[Question 49]

---

### Question 50
[Question 50]

---

### Question 51
[Question 51]

---

### Question 52
[Question 52]

---

### Question 53
[Question 53]

---

### Question 54
[Question 54]

---

### Question 55
[Question 55]

---

### Question 56
[Question 56]

---

### Question 57
[Question 57]

---

### Question 58
[Question 58]

---

### Question 59
[Question 59]

---

### Question 60
[Question 60]

---

### Question 61
[Question 61]

---

### Question 62
[Question 62]

---

### Question 63
[Question 63]

---

### Question 64
[Question 64]

---

### Question 65
[Question 65]

---

### Question 66
[Question 66]

---

### Question 67
[Question 67]

---

### Question 68
[Question 68]

---

### Question 69
[Question 69]

---

### Question 70
[Question 70]

---

### Question 71
[Question 71]

---

### Question 72
[Question 72]

---

### Question 73
[Question 73]

---

### Question 74
[Question 74]

---

### Question 75
[Question 75]

---

### Question 76
[Question 76]

---

### Question 77
[Question 77]

---

### Question 78
[Question 78]

---

### Question 79
[Question 79]

---

### Question 80
[Question 80]

---

### Question 81
[Question 81]

---

### Question 82
[Question 82]

---

### Question 83
[Question 83]

---

### Question 84
[Question 84]

---

### Question 85
[Question 85]

---

### Question 86
[Question 86]

---

### Question 87
[Question 87]

---

### Question 88
[Question 88]

---

### Question 89
[Question 89]

---

### Question 90
[Question 90]

---

### Question 91
[Question 91]

---

### Question 92
[Question 92]

---

### Question 93
[Question 93]

---

### Question 94
[Question 94]

---

### Question 95
[Question 95]

---

### Question 96
[Question 96]

---

### Question 97
[Question 97]

---

### Question 98
[Question 98]

---

### Question 99
[Question 99]

---

### Question 100
[Question 100]

---

### Question 101
[Question 101]

---

### Question 102
[Question 102]

---

### Question 103
[Question 103]

---

### Question 104
[Question 104]

---

### Question 105
[Question 105]

---

### Question 106
[Question 106]

---

### Question 107
[Question 107]

---

### Question 108
[Question 108]

---

### Question 109
[Question 109]

---

### Question 110
[Question 110]

---

### Question 111
[Question 111]

---

### Question 112
[Question 112]

---

### Question 113
[Question 113]

---

### Question 114
[Question 114]

---

### Question 115
[Question 115]

---

### Question 116
[Question 116]

---

### Question 117
[Question 117]

---

### Question 118
[Question 118]

---

### Question 119
[Question 119]

---

### Question 120
[Question 120]

---

### Question 121
[Question 121]

---

### Question 122
[Question 122]

---

### Question 123
[Question 123]

---

### Question 124
[Question 124]

---

### Question 125
[Question 125]

---

### Question 126
[Question 126]

---

### Question 127
[Question 127]

---

### Question 128
[Question 128]

---

### Question 129
[Question 129]

---

### Question 1

---

## page_41.jpg (`page_41.jpg`)
_Transcribed by `qwen2.5vl:3b` in 142.6s (privacy-scrubbed)_

# Divide & Conquer vs Dynamic Programming

## Divide & Conquer
1. **Don't handle overlap**
2. **Solution isn't optimal**
3. **Problem is solved only with recursion**
4. **Similar structure (recursive code) is written to solve the problem**

## Dynamic Programming
1. **Handle overlapping**
2. **Optimal Solution are available**
3. **Table are created to avoid duplicates**
4. **Table and recursion can be used**
5. **Problem is divided into modules**

---

## Q.6 When does the worst-case running time of Quick sort happen? Suppose that the partitioning algorithm in Quicksort always produces two subarrays, one with size n-2 and other with size 1. Write down the recurrence that represents this case and solve it using iterative/substitution method. Also draw a recursion tree for this case. Assume n is always even.

### Worst-case of Quick Sort happens when the pivot is a smallest or largest element of array.

#### Recurrence Equation:

$$T(n) = T(n-2) + T(1) + \Theta(n)$$


#### Recursion Tree:
```
        n
       / \
      n-2  1
     /     / \
    n-4   n-3  1
   / \   / \   / \
  n-8  n-7 n-6 n-5  1
 / \ / \ / \ / \ / \
n-16 n-15 n-14 n-13 n-12  1
```

---

## page_42.jpg (`page_42.jpg`)
_Transcribed by `qwen2.5vl:3b` in 344.0s (privacy-scrubbed)_

```markdown
# University Exam Paper

## Course Name: Algorithms
## Code: CS201
## Date: [UNCLEAR]
## Instructor: [UNCLEAR]
## Total Marks: [UNCLEAR]

---

### Question 1 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 2 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 3 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 4 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 5 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 6 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 7 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 8 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 9 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 10 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 11 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 12 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 13 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 14 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 15 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 16 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 17 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 18 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 19 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 20 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 21 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 22 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 23 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 24 (10 marks)

The running time of Max-Heapify is $\Omega(n)$ because there is a possible that the element which is needed to unheapify may go through all of the heap. It can't be $\Theta(\lg n)$ because element may not unheapify if its parent is already heapified.

---

### Question 2

---

## page_43.jpg (`page_43.jpg`)
_Transcribed by `qwen2.5vl:3b` in 343.4s (privacy-scrubbed)_

```markdown
# Course Name: [Course Name]
# Code: [Course Code]
# Date: [Exam Date]
# Instructor: [Instructor Name]
# Time: [Exam Time]
# Total Marks: [Total Marks]

## Question 1
Let $T(n) = c \cdot n^2$.

## Question 2
Let $T(n) = c \cdot n^2$.

## Question 3
Let $T(n) = c \cdot n^2$.

## Question 4
Let $T(n) = c \cdot n^2$.

## Question 5
Let $T(n) = c \cdot n^2$.

## Question 6
Let $T(n) = c \cdot n^2$.

## Question 7
Let $T(n) = c \cdot n^2$.

## Question 8
Let $T(n) = c \cdot n^2$.

## Question 9
Let $T(n) = c \cdot n^2$.

## Question 10
Let $T(n) = c \cdot n^2$.

## Question 11
Let $T(n) = c \cdot n^2$.

## Question 12
Let $T(n) = c \cdot n^2$.

## Question 13
Let $T(n) = c \cdot n^2$.

## Question 14
Let $T(n) = c \cdot n^2$.

## Question 15
Let $T(n) = c \cdot n^2$.

## Question 16
Let $T(n) = c \cdot n^2$.

## Question 17
Let $T(n) = c \cdot n^2$.

## Question 18
Let $T(n) = c \cdot n^2$.

## Question 19
Let $T(n) = c \cdot n^2$.

## Question 20
Let $T(n) = c \cdot n^2$.

## Question 21
Let $T(n) = c \cdot n^2$.

## Question 22
Let $T(n) = c \cdot n^2$.

## Question 23
Let $T(n) = c \cdot n^2$.

## Question 24
Let $T(n) = c \cdot n^2$.

## Question 25
Let $T(n) = c \cdot n^2$.

## Question 26
Let $T(n) = c \cdot n^2$.

## Question 27
Let $T(n) = c \cdot n^2$.

## Question 28
Let $T(n) = c \cdot n^2$.

## Question 29
Let $T(n) = c \cdot n^2$.

## Question 30
Let $T(n) = c \cdot n^2$.

## Question 31
Let $T(n) = c \cdot n^2$.

## Question 32
Let $T(n) = c \cdot n^2$.

## Question 33
Let $T(n) = c \cdot n^2$.

## Question 34
Let $T(n) = c \cdot n^2$.

## Question 35
Let $T(n) = c \cdot n^2$.

## Question 36
Let $T(n) = c \cdot n^2$.

## Question 37
Let $T(n) = c \cdot n^2$.

## Question 38
Let $T(n) = c \cdot n^2$.

## Question 39
Let $T(n) = c \cdot n^2$.

## Question 40
Let $T(n) = c \cdot n^2$.

## Question 41
Let $T(n) = c \cdot n^2$.

## Question 42
Let $T(n) = c \cdot n^2$.

## Question 43
Let $T(n) = c \cdot n^2$.

## Question 44
Let $T(n) = c \cdot n^2$.

## Question 45
Let $T(n) = c \cdot n^2$.

## Question 46
Let $T(n) = c \cdot n^2$.

## Question 47
Let $T(n) = c \cdot n^2$.

## Question 48
Let $T(n) = c \cdot n^2$.

## Question 49
Let $T(n) = c \cdot n^2$.

## Question 50
Let $T(n) = c \cdot n^2$.

## Question 51
Let $T(n) = c \cdot n^2$.

## Question 52
Let $T(n) = c \cdot n^2$.

## Question 53
Let $T(n) = c \cdot n^2$.

## Question 54
Let $T(n) = c \cdot n^2$.

## Question 55
Let $T(n) = c \cdot n^2$.

## Question 56
Let $T(n) = c \cdot n^2$.

## Question 57
Let $T(n) = c \cdot n^2$.

## Question 58
Let $T(n) = c \cdot n^2$.

## Question 59
Let $T(n) = c \cdot n^2$.

## Question 60
Let $T(n) = c \cdot n^2$.

## Question 61
Let $T(n) = c \cdot n^2$.

## Question 62
Let $T(n) = c \cdot n^2$.

## Question 63
Let $T(n) = c \cdot n^2$.

## Question 64
Let $T(n) = c \cdot n^2$.

## Question 65
Let $T(n) = c \cdot n^2$.

## Question 66
Let $T(n) = c \cdot n^2$.

## Question 67
Let $T(n) = c \cdot n^2$.

## Question 68
Let $T(n) = c \cdot n^2$.

## Question 69
Let $T(n) = c \cdot n^2$.

## Question 70
Let $T(n) = c \cdot n^2$.

## Question 71
Let $T(n) = c \cdot n^2$.

## Question 72
Let $T(n) = c \cdot n^2$.

## Question 73
Let $T(n) = c \cdot n^2$.

## Question 74
Let $T(n) = c \cdot n^2$.

## Question 75
Let $T(n) = c \cdot n^2$.

## Question 76
Let $T(n) = c \cdot n^2$.

## Question 77
Let $T(n) = c \cdot n^2$.

## Question 78
Let $T(n) = c \cdot n^2$.

## Question 79
Let $T(n) = c \cdot n^2$.

## Question 80
Let $T(n) = c \cdot n^2$.

## Question 81
Let $T(n) = c \cdot n^2$.

## Question 82
Let $T(n) = c \cdot n^2$.

## Question 83
Let $T(n) = c \cdot n^2$.

## Question 84
Let $T(n) = c \cdot n^2$.

## Question 85
Let $T(n) = c \cdot n^2$.

## Question 86
Let $T(n) = c \cdot n^2$.

## Question 87
Let $T

---

## page_44.jpg (`page_44.jpg`)
_Transcribed by `qwen2.5vl:3b` in 343.7s (privacy-scrubbed)_

```markdown
# Course Name: [Course Name]
# Code: [Code]
# Date: [Date]
# Instructor(s): [Instructor(s)]
# Total Marks: [Total Marks]
# Total Questions: [Total Questions]

## Question 6

---

## page_45.jpg (`page_45.jpg`)
_Transcribed by `qwen2.5vl:3b` in 343.9s (privacy-scrubbed)_

```markdown
In Tree representation, this is why the height of an element will have height of $O(\log n)$ because if the height of an element is $O(\log n)$, then there are elements that are $O(\log n)$ and not have height of $O(\log n)$. If the height of an element is $O(\log n)$, then it will have height of $O(\log n)$.

The running time of a child is $O(\log n)$ because there is a possible that the element which is rooted to may go through the root of the heap. It can't be $O(\log n)$ because the element may not be in the heap if its parent is already in the heap.

Q4: In a heap, if the height of an element is $O(\log n)$, then the height of the element is $O(\log n)$ because the height of the element is $O(\log n)$.

The running time of a child is $O(\log n)$ because there is a possible that the element which is rooted to may go through the root of the heap. It can't be $O(\log n)$ because the element may not be in the heap if its parent is already in the heap.

Q4: In a heap, if the height of an element is $O(\log n)$, then the height of the element is $O(\log n)$ because the height of the element is $O(\log n)$.

The running time of a child is $O(\log n)$ because there is a possible that the element which is rooted to may go through the root of the heap. It can't be $O(\log n)$ because the element may not be in the heap if its parent is already in the heap.

Q4: In a heap, if the height of an element is $O(\log n)$, then the height of the element is $O(\log n)$ because the height of the element is $O(\log n)$.

The running time of a child is $O(\log n)$ because there is a possible that the element which is rooted to may go through the root of the heap. It can't be $O(\log n)$ because the element may not be in the heap if its parent is already in the heap.

Q4: In a heap, if the height of an element is $O(\log n)$, then the height of the element is $O(\log n)$ because the height of the element is $O(\log n)$.

The running time of a child is $O(\log n)$ because there is a possible that the element which is rooted to may go through the root of the heap. It can't be $O(\log n)$ because the element may not be in the heap if its parent is already in the heap.

Q4: In a heap, if the height of an element is $O(\log n)$, then the height of the element is $O(\log n)$ because the height of the element is $O(\log n)$.

The running time of a child is $O(\log n)$ because there is a possible that the element which is rooted to may go through the root of the heap. It can't be $O(\log n)$ because the element may not be in the heap if its parent is already in the heap.

Q4: In a heap, if the height of an element is $O(\log n)$, then the height of the element is $O(\log n)$ because the height of the element is $O(\log n)$.

The running time of a child is $O(\log n)$ because there is a possible that the element which is rooted to may go through the root of the heap. It can't be $O(\log n)$ because the element may not be in the heap if its parent is already in the heap.

Q4: In a heap, if the height of an element is $O(\log n)$, then the height of the element is $O(\log n)$ because the height of the element is $O(\log n)$.

The running time of a child is $O(\log n)$ because there is a possible that the element which is rooted to may go through the root of the heap. It can't be $O(\log n)$ because the element may not be in the heap if its parent is already in the heap.

Q4: In a heap, if the height of an element is $O(\log n)$, then the height of the element is $O(\log n)$ because the height of the element is $O(\log n)$.

The running time of a child is $O(\log n)$ because there is a possible that the element which is rooted to may go through the root of the heap. It can't be $O(\log n)$ because the element may not be in the heap if its parent is already in the heap.

Q4: In a heap, if the height of an element is $O(\log n)$, then the height of the element is $O(\log n)$ because the height of the element is $O(\log n)$.

The running time of a child is $O(\log n)$ because there is a possible that the element which is rooted to may go through the root of the heap. It can't be $O(\log n)$ because the element may not be in the heap if its parent is already in the heap.

Q4: In a heap, if the height of an element is $O(\log n)$, then the height of the element is $O(\log n)$ because the height of the element is $O(\log n)$.

The running time of a child is $O(\log n)$ because there is a possible that the element which is rooted to may go through the root of the heap. It can't be $O(\log n)$ because the element may not be in the heap if its parent is already in the heap.

Q4: In a heap, if the height of an element is $O(\log n)$, then the height of the element is $O(\log n)$ because the height of the element is $O(\log n)$.

The running time of a child is $O(\log n)$ because there is a possible that the element which is rooted to may go through the root of the heap. It can't be $O(\log n)$ because the element may not be in the heap if its parent is already in the heap.

Q4: In a heap, if the height of an element is $O(\log n)$, then the height of the element is $O(\log n)$ because the height of the element is $O(\log n)$.

The running time of a child is $O(\log n)$ because there is a possible that the element which is rooted to may go through the root of the heap. It can't be $O(\log n)$ because the element may not be in the heap if its parent is already in the heap.

Q4: In a heap, if the height of an element is $O(\log n)$, then the height of the element is $O(\log n)$ because the height of the element is $O(\log n)$.

The running time of a child is $O(\log n)$ because there is a possible that the element which is rooted to may go through the root of the heap. It can't be $O(\log n)$ because the element may not be in the heap if its parent is already in the heap.

Q4: In a heap, if the height of an element is $O(\log n)$, then the height of the element is $O(\log n)$ because the height of the element is $O(\log n)$.

The running time of a child is $O(\log n)$ because there is a possible that the element which is rooted to may go through the root of the heap. It can't be $O(\log n)$ because the element may not be in the heap if its parent is already in the heap.

Q4: In a heap, if the height of an element is $O(\log n)$, then the height of the element is $O(\log n)$ because the height of the element is $O(\log n)$.

The running time of a child is $O(\log n)$ because there is a possible that the element which is rooted to may go

---

## page_46.jpg (`page_46.jpg`)
_Transcribed by `qwen2.5vl:3b` in 121.8s (privacy-scrubbed)_

# National University
## Quiz No 1
### Course: Design & Analysis of Algorithms
### Date: 19th February, 2016
### Total Marks: 10

Assume an array of any size, filled with integers. We want to write an algorithm for finding the fifth minimum number from that array. What would be the running time of such algorithm? Give Reasons.

```python
int a[];
int size;
for (int i = 0; i < N; i++) {
    if (a[i] < a[i + 1]) {
        count++;
        if (count == 5) {
            cout << a[i];
            break;
        }
    }
}

---

## page_47.jpg (`page_47.jpg`)
_Transcribed by `qwen2.5vl:3b` in 118.3s (privacy-scrubbed)_

# National University of Computer & Emerging Sciences

## Semester: Spring - 2023
## Time Allowed: 2 hours
## [10 marks]

### Q.4) Give an analysis of the following program segment in Big-O notation (O).

sum = 0;
for (i = 1; i < n; i++) {
    for (j = 1; j < i * i; j++) {
        for (k = 1; k < j; k++) {
            if (j % i == 0) {
                sum++;
            }
        }
    }
}

---

## page_48.jpg (`page_48.jpg`)
_Transcribed by `qwen2.5vl:3b` in 123.2s (privacy-scrubbed)_

# Web Programming

## Question 2
Complete the code snippet to insert an item into the array container and sort it. Make sure that the item has a valid value and convert it to lowercase before insertion. [10 Marks]

```javascript
<script type="text/javascript">
var container = new Array("table", "cup", "glass");
function insertInArray(item) {
    // Write your code here
    container.push(toLowerCase(item));
    var v = container.sort();
    document.write(v);
}
</script>

## Question 3
Find all occurrences of "department" and replace it with "dept" in the following array. Alert the difference in array sizes before and after replacements. [10 Marks]

```javascript
<script type="text/javascript">
var campus = "computer science department, electrical engineering department, management sciences department, humanities department";
// Write your code here
</script>
