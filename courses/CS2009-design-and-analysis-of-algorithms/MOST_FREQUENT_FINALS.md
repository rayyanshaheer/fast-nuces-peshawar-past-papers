---
title: "CS2009 — Most Frequently Repeated FINAL Exam Questions"
subtitle: "Design and Analysis of Algorithms · FAST-NUCES Peshawar · FINAL EXAMS ONLY (Verified Against Scans)"
geometry: margin=0.62in
fontsize: 9.5pt
colorlinks: true
---

# Scope & Verification Audit (Finals Only)

This guide includes **ONLY Final Exams** — all Sessional 1, Sessional 2, and Quiz papers are strictly excluded. Every question, mark value, and recurrence below was **audited directly against the cleaned scanned exam images** (not raw OCR alone).

| Label | Printed Exam Header (Verified) | Instructor | Marks | Pages |
|:-----:|:--------------------------------------|:------------------|------:|------:|
| **F1** | Spring 2020 Online (22 Jun 2020) | Mr. Fazl-e-Basit | 80 | 2 |
| **F2** | **Spring 2022 (13 Jun 2022)**\* | Mr. Fazl-e-Basit | 95 | 9 |
| **F3** | Spring 2026 (13 May 2026) | Sir Qasim Jan | 60 | 2 |
| **F4** | Legacy Final (`Finals_Old`, cropped) | Fazl-e-Basit style | ~90+ | 9 |

> **\*Verification notes:**
>
> 1. **F1** = `Finals/2020_Spring_MrFazleBasit_Online`; **F2** = `Finals/2022_Fall_MrFazleBasit` (mislabeled folder — the actual printed exam header on page 1 reads **Semester: Spring – 2022, Date: 13th June, 2022**); **F3** = `Finals/2026_Spring_SirQasimJan`; **F4** = `Unknowns_Legacy/Finals_Old`.
> 2. **F4 (`Finals_Old`)** is a *distinct* Final exam (it contains questions not in F2, e.g., Coin Change, Prim's MST, sort `7/9`, Optimization vs Decision, $T(\lceil n/2 \rceil)+1$), **but shares 9 verbatim questions with F2**. To avoid inflating frequency, the table below lists **both** the *Confirmed (out of 3)* count and the *All Finals (out of 4)* count.

---

# Master Frequency Table (Final Exams Only)

| # | Question / Topic Pattern | Confirmed (3) | All Finals (4) | Source Questions |
|---:|:----------------------------------------------|:-------------:|:--------------:|:-----------------|
| **1** | **Quick Sort Recurrence / Worst Case vs Insertion Sort** | **3/3** | **4/4** | F1 Q.2 · F2 Q.7 · F3 Q.3 · F4 Q.10 |
| **2** | **Asymptotic Proofs, Big-$O/\Omega/\Theta$ & Summations** | **2/3** | **3/4** | F2 Q.2, Q.11 · F3 Q.1a · F4 Q.2, Q.14 |
| **3** | **Recursive Algorithm (no loops) $\to$ Recurrence $\to$ Solve** | **2/3** | **3/4** | F1 Q.4 · F2 Q.1 · F4 Q.1 |
| **4** | **Substitution / Master Theorem Recurrence Solving** | **2/3** | **3/4** | F2 Q.13 · F3 Q.2a · F4 Q.4 |
| **5** | **Sorting / Selection Under Special Constraints** | **2/3** | **3/4** | F2 Q.5, Q.8 · F3 Q.5 · F4 Q.5, Q.6, Q.11 |
| **6** | **Coin Change (Pakistani Currency Denominations)** | 1/3 | **2/4** | F1 Q.3 · F4 Q.8 *(verbatim)* |
| **7** | **MST — Prim's / Kruskal's Algorithm (Greedy)** | 1/3 | **2/4** | F3 Q.7 `[15]` · F4 Q.9 `[7]` |
| **8** | **Two Arrays $A[m], B[n]$ Subset Check in $O(n\log m)$** | 1/3 | **2/4** | F2 Q.5 · F4 Q.6 *(verbatim)* |
| **9** | **Two-Sum ($A[i]+A[j]=T$) in $\Theta(n\lg n)$** | 1/3 | **2/4** | F2 Q.8 · F4 Q.11 *(verbatim)* |
| **10** | **Red-Black Tree True/False (Subtree & Null Sibling)** | 1/3 | **2/4** | F2 Q.6 · F4 Q.7 *(verbatim)* |
| **11** | **Topological Sort — Why Graph Must Be Acyclic** | 1/3 | **2/4** | F2 Q.9 · F4 Q.12 *(verbatim)* |
| **12** | **Undirected Graph Cycle Detection in $O(V+E)$** | 1/3 | **2/4** | F2 Q.10 · F4 Q.13 *(verbatim)* |
| **13** | **3 True/False (BFS on CBT, Max-Heap vs RB-Tree, DP)** | 1/3 | **2/4** | F2 Q.14 · F4 p.9 *(verbatim)* |

---

# Part 1 — Appeared in 3–4 Finals (Highest Priority)

## 1. Quick Sort Recurrence & Worst Case vs Insertion Sort — **4/4 Finals!**

- **F1 (Spring 2020) Q.2 `[10]`:** Unbalanced split of size $1$ and $n-2$ (assume $n$ is even). Write recurrence, solve by iterative/substitution method, draw recursion tree: $T(n) = T(n-2) + T(1) + \Theta(n)$.
- **F2 (Spring 2022) Q.7 `[5]` & F4 (`Finals_Old`) Q.10 `[5]` *(Verbatim)*:** *"Worst case of Insertion Sort & Quick Sort is same. Under what situations it will be faster to use Insertion Sort to sort an array over Quick Sort?"*
- **F3 (Spring 2026) Q.3 `[5]`:** *"Derive the recurrence relation for the running time of Quick Sort and solve it for the worst case."*

---

## 2. Asymptotic Proofs, Big-$O/\Omega/\Theta$ & Summations — **3/4 Finals**

- **F2 (Spring 2022) Q.2 `[6]` & F4 (`Finals_Old`) Q.2 `[5]` *(Verbatim)*:** *"If $f(n) = \sum_{k=1}^{n}(2k-1)$ is found from any algorithm, what would be its running time? Conclude in step by step fashion."* ($\implies n^2 = \Theta(n^2)$)
- **F2 (Spring 2022) Q.11 & F4 (`Finals_Old`) Q.14 `[4]` *(Verbatim)*:** *"Prove mathematically that $f(n) = n \log n - 12n + 13 = \Omega(n \log n)$."*
- **F3 (Spring 2026) Q.1a `[3]`:** *"Explain Big $O$, Big Omega and Theta notations."*

---

## 3. Recursive Algorithm (No Loops) $\to$ Extract Recurrence $\to$ Solve — **3/4 Finals**

- **F2 (Spring 2022) Q.1 `[3+2+3]`:** Design a recursive algorithm to print a given multiplication table (e.g., $X=3, N=10$, no loops allowed). Extract $T(n)$ and solve.
- **F4 (`Finals_Old`) Q.1 `[3+2+3]`:** Design a recursive algorithm to print a given array with $n$ elements in reverse order (e.g., `[3, 5, 1, 7, 9]` $\to$ `9 7 1 5 3`, no loops allowed). Extract $T(n)$ and solve.
- **F1 (Spring 2020) Q.4 `[8]`:** Determine the worst-case running time of `F(n)` and total running time of `G(n)` as $\Theta$-functions of $n$:

```text
F(n):                              G(n):
  if (n mod 2 == 1) return n;        for k <- 1 to n do
  else return F(n/2);                    print F(k);
```

---

## 4. Recurrence Solving (Substitution Method & Master Theorem) — **3/4 Finals**

- **F2 (Spring 2022) Q.13 `[5]`:** Use the substitution method to prove a tight bound on $T(n) = 4T(n/2) + n^2$.
- **F4 (`Finals_Old`) Q.4 `[5]`:** If $T(n) = T(\lceil n/2 \rceil) + 1$, find its running time using the Substitution Method.
- **F3 (Spring 2026) Q.2a `[4]`:** Solve $T(n) = 3T(n/3) + 5$ using the Master Theorem.

---

# Part 2 — Exact & Cross-Year Repeats (2/4 Finals Each)

## 5. Coin Change Problem (Pakistani Currency) — **F1 Q.3 `[10]` & F4 Q.8 `[9]` *(Verbatim)***

> How can a given amount of money $n$ be made with the least number of coins/notes using $C = \{1, 2, 5, 10, 20, 50, 100, 500, 1000, 5000\}$? Example: $n = 4, C = \{1, 2, 3\}$. Propose a solution using Divide & Conquer, Dynamic Programming, or Greedy Algorithm and analyze its complexity.

## 6. Minimum Spanning Tree (Prim's & Kruskal's) — **F3 Q.7 `[15]` & F4 Q.9 `[7]`**

- **F3 (Spring 2026) Q.7 `[15]`:** Connect 8 rural towns with fiber-optic cables (weighted undirected graph). Identify and justify the greedy strategy, find an MST, and highlight included edges.
- **F4 (`Finals_Old`) Q.9 `[7]`:** State and justify what strategy Prim's Algorithm uses (Greedy vs DP). Run Prim's starting from vertex `A` step-by-step on the given graph.

## 7. Two Input Arrays $A[m], B[n]$ ($m \le n$) Subset Check — **F2 Q.5 `[9]` & F4 Q.6 `[9]` *(Verbatim)***

> Given array $A$ ($m$ elements) and array $B$ ($n$ elements) with $m \le n$ (duplicates allowed), decide whether every element of $B$ is an element of $A$ in $O(n \log m)$ worst-case time.

## 8. Two-Sum ($A[i] + A[j] = T$) — **F2 Q.8 `[9]` & F4 Q.11 `[9]` *(Verbatim)***

> Given array $A$ of $n$ integers and target $T$, determine whether any two elements satisfy $A[i] + A[j] = T$. Design an algorithm whose time does not exceed $\Theta(n \lg n)$.

## 9. Red-Black Tree True/False — **F2 Q.6 `[3+3]` & F4 Q.7 `[3+3]` *(Verbatim)***

- (a) The subtree of the root of a Red-Black tree is always itself a Red-Black tree. *(False — if its root is red.)*
- (b) The sibling of a null child reference in a Red-Black tree is either another null child reference or a red node. *(True.)*

## 10. Topological Sort Acyclicity Proof — **F2 Q.9 `[5]` & F4 Q.12 `[5]` *(Verbatim)***

> For Topological Sort, why must the graph be Acyclic? Prove your argument.

## 11. Undirected Graph Cycle Detection — **F2 Q.10 `[9]` & F4 Q.13 `[9]` *(Verbatim)***

> In how much time can one determine whether an undirected graph $G = (V, E)$ contains a cycle? Give an efficient solution in plain English or pseudocode. *(DFS / Union-Find — $O(V + E)$.)*

## 12. Concept True/False Trio — **F2 Q.14 `[4+4+3]` & F4 p.9 `[4+4+3]` *(Verbatim)***

- (i) BFS on a complete binary tree finds a path from root to $v$ in $O(\lg n)$ time. *(False — $O(n)$.)*
- (ii) Building a max-heap from an unsorted array $A[1..n]$ is asymptotically faster than building a Red-Black tree. *(True — $O(n)$ vs $O(n \lg n)$.)*
- (iii) If a DP problem satisfies optimal substructure, then a locally optimal solution is globally optimal. *(False — that describes the greedy-choice property, not DP.)*

---

# Appendix — Verified Single-Final Questions (Seen in 1 of 4 Finals)

Included so every single Final-exam question is accounted for with zero omissions:

- **F1 (Spring 2020) Q.1 `[20]`:** Huffman Code Tree of your name (frequency table, step-by-step tree, how receiver knows codes, greedy justification, most/sub/least optimal trees).
- **F2 (Spring 2022) Q.3 `[4]`:** NP-Complete problems are hard to solve — how can we handle them?
- **F2 (Spring 2022) Q.4 `[9]`:** Triple-nested `for` loop (`i < n`, `j < i * i`, `k < j`, `cin >> a; if (a % 2 == 0) break;`) — verified `j < i * i` directly on scan!
- **F2 (Spring 2022) Q.12:** Prove *mathematically* (not theoretically) the height of a heap in asymptotic notation.
- **F3 (Spring 2026) Q.1b `[3]`:** Features of an efficient algorithm with an example.
- **F3 (Spring 2026) Q.4 `[10]`:** Matrix Chain Order ($A_1=5\times4, A_2=4\times6, A_3=6\times2, A_4=2\times7$): fill $m[i][j]$, print optimal parenthesization via $s[i][j]$, draw tree.
- **F3 (Spring 2026) Q.5 `[10]`:** Sort 40 student names alphabetically in minimum time; write algorithm & justify efficiency.
- **F3 (Spring 2026) Q.6 `[10]`:** Task/Job Scheduling with duration $t_i$, deadline $d_i$, profit $p_i$ (6 tasks table).
- **F4 (`Finals_Old`) Q.3 `[4]`:** Differentiate Optimization vs Decision problems; map an Optimization problem into a Decision problem.
- **F4 (`Finals_Old`) Q.5 `[4]`:** Sort $n$ numbers containing only `7` or `9` — name two asymptotically efficient algorithms with running time.
