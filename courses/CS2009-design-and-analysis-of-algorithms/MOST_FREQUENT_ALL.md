---
title: "CS2009 — Most Frequently Repeated Past-Paper Questions"
subtitle: "Design and Analysis of Algorithms · FAST-NUCES Peshawar (Compiled from 15 folders / 96 scanned pages)"
geometry: margin=0.65in
fontsize: 10pt
colorlinks: true
---

# Overview & Dataset Scope

This guide ranks the **most frequently repeated exam questions and topic patterns** found across all **96 OCR-processed exam pages** (`11` confirmed paper sets + `4` legacy scan folders):

- **Finals (3 confirmed + 1 legacy):** Spring 2020 Online (Fazl-e-Basit), Fall/Spring 2022 (Fazl-e-Basit), Spring 2026 (Qasim Jan), Legacy Final (`Finals_Old`, 9 pages)
- **Sessional 1 (4 confirmed):** 2019 (Fazl-e-Basit), Spring 2024 (Awais Adnan), Fall 2025 (**Dr. Bilal Khan**), Fall 2026 (Qasim Jan & Bilal Khan)
- **Sessional 2 (4 confirmed + 1 legacy):** Batch 14 / Spring 2015, 2022 (Fazl-e-Basit), Spring 2024 (Awais Adnan), 2026 (Qasim Jan & Bilal Khan), Legacy S2 (`S2_Old`, 2017/2019, 4 pages)
- **Additional Legacy Scans:** `Quizzes_Old` (1 page), `Other_Scans` (48 older WhatsApp/Facebook exam pages)

> **Key takeaway:** Several exact questions reappear **verbatim across 2–3 different years and instructors** — including *your current instructors* (Qasim Jan & Bilal Khan) reusing classic Fazl-e-Basit questions.

---

# Topic Frequency Summary (Across All 15 Folders)

| Rank | Topic Pattern | Confirmed | All | Mentions | Priority |
|---:|:----------------------------------------|:----------:|:-------:|:--------:|:----------:|
| 1 | Loop / Pseudocode Complexity Analysis | **11/11** | 15/15 | 167 | CRITICAL |
| 2 | Asymptotic Analysis ($O, \Omega, \Theta$ Proofs) | **10/11** | 14/15 | 140 | CRITICAL |
| 3 | Recurrences, Master Theorem & Substitution | **7/11** | 10/15 | 100 | CRITICAL |
| 4 | Sorting, Lower Bounds & Quick Sort Analysis | **7/11** | 10/15 | 53 | HIGH |
| 5 | Divide & Conquer (Merge/Quick/Binary Search) | **6/11** | 9/15 | 42 | HIGH |
| 6 | Dynamic Programming & Coin Change / MCM | **5/11** | 8/15 | 19 | HIGH |
| 7 | Greedy Algorithms (Huffman, Job Scheduling, MST) | **5/11** | 7/15 | 37 | HIGH |
| 8 | Trees (Red-Black Trees, BST, Binary Tree Build) | **4/11** | 7/15 | 39 | HIGH |
| 9 | Graph Representations & MST (Prim / Kruskal) | **2/11** | 4/15 | 41 | MEDIUM |
| 10 | Heaps & Priority Queues (`Max-Heapify`, Height) | **2/11** | 4/15 | 17 | MEDIUM |
| 11 | NP-Completeness, Optimization vs Decision | **2/11** | 4/15 | 9 | MEDIUM |

---

# Tier 1 — Exact / Near-Verbatim Repeats (Must Practice First)

## 1. Triple-Nested Loop with Conditional `break` — **3 Papers (Verbatim!)**

**Appeared in:**

- Sessional 1, 2019 — Mr. Fazl-e-Basit (Q.2)
- Finals, 2022 — Mr. Fazl-e-Basit (page 3, `[6 marks]`)
- Sessional 1, Fall 2026 — Qasim Jan & Bilal Khan (Q.3, `[6 marks]`)

**Question:**

> Give an analysis of the following program segment in Asymptotic Notation.

```text
a = 0;
for (i = 1; i < n; i++)
    for (j = 1; j < i * i; j++)
        for (k = 1; k < j; k++)
        {
            cin >> a;
            if (a % 2 == 0)
                break;
        }
```

**Why it repeats:** Tests whether you distinguish *worst-case* (never breaks: $\sum_{i=1}^{n-1}\sum_{j=1}^{i^2-1}(j-1) = \Theta(n^5)$) from *best-case* (breaks on first iteration: $\Theta(n^3)$).

---

## 2. Quick Sort Recurrence (Unbalanced Split, Worst/Best Case) — **6 Papers!**

**Appeared in:**

- Finals, Spring 2020 Online — Mr. Fazl-e-Basit (Q.2 — split $1$ and $n-2$)
- Sessional 2, Batch 14 — Unspecified (Q.6 — split $1$ and $n-2$, `[11 marks]`)
- Legacy Sessional 2 (`S2_Old`, page 4 — split $1$ and $n-2$, `[8 marks]`)
- Finals, 2022 — Mr. Fazl-e-Basit (Q.7 — Insertion Sort vs Quick Sort worst case, `[5 marks]`)
- Finals, Spring 2026 — Sir Qasim Jan (Q.3 — derive & solve worst-case recurrence, `[5 marks]`)
- Sessional 2, 2026 — Qasim Jan & Bilal Khan (Q.2 — general, worst-case, best-case, `[1+3+2+2 marks]`)

**Representative Verbatim Question (3× Exact Repeat):**

> Suppose that the partitioning algorithm in Quicksort always produces two sub-arrays, one with size $1$ and the other with size $n-2$. Write down the recurrence that represents this case and solve it using the iterative/substitution method. Also draw a recursion tree for this case. Assume $n$ is always even.

$$T(n) = T(n-2) + T(1) + \Theta(n)$$

**Also asked:** General form $T(n) = T(q) + T(n - q - 1) + \Theta(n)$, Best case $T(n) = 2T(n/2) + \Theta(n)$, Worst case $T(n) = T(n-1) + \Theta(n) \implies \Theta(n^2)$, and when Insertion Sort beats Quick Sort (small/nearly-sorted arrays).

---

## 3. Sort an Array Containing Only 2 Distinct Values — **3 Papers (Near-Verbatim!)**

**Appeared in:**

- Sessional 2, 2022 — Mr. Fazl-e-Basit (Q.2 — values `0` or `1`, `[6 marks]`)
- Sessional 2, 2026 — Qasim Jan & Bilal Khan (Q.5 — values `9` or `87`, `[4 marks]`)
- Legacy Final (`Finals_Old`, Q.5 — values `7` or `9`, `[4 marks]`)

**Representative Question:**

> Suppose an array having $n$ locations is filled with only two distinct integers (e.g., `0` and `1`, or `9` and `87`, or `7` and `9`). Write names of two asymptotically efficient algorithms/techniques for this problem with running time.

*(Hint: Counting Sort / two-pointer partitioning / bucket sort — $\Theta(n)$ time!)*

---

## 4. Red-Black Tree Properties, Height & Bounds — **5 Papers!**

**Appeared in:**

- Sessional 2, Batch 14 — Unspecified (Q.1 — largest/smallest internal nodes with black-height $K$)
- Legacy Sessional 2 (`S2_Old`, Q.3 — largest/smallest internal nodes with black-height $K$, `[3+2 marks]`)
- Finals, 2022 — Mr. Fazl-e-Basit (Q.6 — True/False: subtree of root & sibling of null child, `[3+3 marks]`)
- Legacy Final (`Finals_Old`, Q.7 — identical True/False question, `[3+3 marks]`)
- Sessional 2, 2022 — Mr. Fazl-e-Basit (Q.1 — black-height $X$ of node vs children `[3 marks]`, + page 3 path-length ratio $\le 2\times$ `[4 marks]`)
- Sessional 2, 2026 — Qasim Jan & Bilal Khan (Q.4 — maximum height of RB-tree with $15$ nodes + draw example, `[5 marks]`)

**Must-know facts tested verbatim:**

1. Largest internal nodes with black-height $k$: $2^{2k} - 1$; Smallest: $2^k - 1$.
2. Maximum height with $n$ internal nodes: $2 \log_2(n + 1)$.
3. Longest simple path from node $x$ to a descendant leaf is at most **twice** the shortest path.
4. Subtree of the root is a valid RB-tree **only if** its root is colored **black** (False in general).
5. Sibling of a null child is either another null child or a red node (True — by equal black-height property).

---

## 5. Substitution / Recursion Tree for $T(n) = 7T(3n/22.5) + n^2$ — **2 Papers (Verbatim!)**

**Appeared in:**

- Sessional 1, 2019 — Mr. Fazl-e-Basit (page 3)
- Sessional 1, Fall 2026 — Qasim Jan & Bilal Khan (Q.4, `[6 marks]`)

**Question:**

> Use the substitution or recursion tree method to prove a tight asymptotic bound ($O$-notation / $\Omega$-notation) on the solution to the recurrence:
> $$T(n) = 7T(3n/22.5) + n^2$$

*(Also watch for recurrences that **cannot** be solved by the Master Theorem — e.g., Sessional 1 Fall 2025, Dr. Bilal Khan, Q.5: $T(n) = 4T(n/4) + \sqrt{n}$ and $T(n) = T(n/4) + T(n/2) + \sqrt{n}$.)*

---

## 6. Recursive Pseudocode $\to$ Derive Recurrence $\to$ Solve Complexity — **6 Papers!**

**Appeared in:**

- Sessional 1, 2019 — Mr. Fazl-e-Basit (Q.6 — Factorial of a positive integer)
- Finals, Spring 2020 Online — Mr. Fazl-e-Basit (Q.4 — `F(n)` and `G(n)`, `[8 marks]`)
- Finals, 2022 — Mr. Fazl-e-Basit (page 1 — recursive Table of 3, `[3+2+3 marks]`)
- Legacy Final (`Finals_Old`, page 1 — recursive array print, `[3+2+3 marks]`)
- Sessional 1, Fall 2026 — Qasim Jan & Bilal Khan (Q.4b — recursive $X^N$, `[6 marks]`)
- Sessional 2, 2026 — Qasim Jan & Bilal Khan (Q.1 — `Function(N,P,Q,R)` Tower of Hanoi `[2+3 marks]`, Q.3 — recursive Binary Search `[4+2+2 marks]`)

**Standard 3-part format:**

1. Write recursive pseudocode (no loops allowed).
2. Extract the recurrence relation $T(n)$.
3. Solve $T(n)$ step-by-step and state tight asymptotic complexity.

---

## 7. Asymptotic Complexity Proofs & Growth-Rate Ranking — **10/11 Confirmed Papers!**

**Appeared in:**

- Sessional 1, 2019 — Mr. Fazl-e-Basit (Q.5)
- Finals, 2022 — Mr. Fazl-e-Basit (page 2 — $\sum_{k=1}^{n}(2k-1)$, `[6 marks]`)
- Legacy Final (`Finals_Old`, Q.2 — $\sum_{k=1}^{n}(2k-1)$, `[5 marks]`)
- Sessional 1, Spring 2024 — Dr. Awais Adnan (Q.1 & Q.2 — definitions + loop Big-O)
- Sessional 1, Fall 2025 — Dr. Bilal Khan (Q.1 primitive ops + Q.2 prove $O$, $\Omega$, $\Theta$)
- Sessional 1, Fall 2026 — Qasim Jan & Bilal Khan (Q.1 prove $2^{n+1} = O(2^n)$, disprove $2^{2n} = O(2^n)$; Q.2 complexity of $f(n)$)
- Finals, Spring 2026 — Sir Qasim Jan (Q.1 — Explain Big $O$, Big $\Omega$, and $\Theta$ notations `[3 marks]`)

**Classic Repeated Functions & Proofs:**

- Prove $2^{n+1} = O(2^n)$ and disprove $2^{2n} = O(2^n)$
- Complexity of $f(n) = 1000n^2 + 30(3^n) + 30n(2^n)$, $f(n) = 2^{10} + 3^5$, and $f(n) = n^2 + \dots + 9 + 4 + 1$
- Show $f(n) = 4n^3 + 4n^2\log n + 100$ is $\Omega(n^3 \log n)$ (or exact statement check)
- Evaluate $f(n) = \sum_{k=1}^{n}(2k - 1) = n^2 \implies \Theta(n^2)$ step-by-step
- Count primitive operations line-by-line (e.g., `CountPairs(A, n)` with `j = j * 2`)

---

## 8. Coin Change Problem (Pakistani Currency) — **2 Papers (Verbatim!)**

**Appeared in:**

- Finals, Spring 2020 Online — Mr. Fazl-e-Basit (Q.3, `[10 marks]`)
- Legacy Final (`Finals_Old`, Q.8, `[9 marks]`)

**Verbatim Excerpt:**

> How can a given amount of money $n$ be made with the least number of coins/notes using $C = \{1, 2, 5, 10, 20, 50, 100, 500, 1000, 5000\}$? Example: $n = 4, C = \{1, 2, 3\}$. Propose a solution using Divide & Conquer, Dynamic Programming, or Greedy Algorithm and analyze its time complexity.

---

# Tier 2 — High-Frequency Core Topics (2–4 Papers Each)

## 9. Minimum Spanning Tree (Prim's & Kruskal's Algorithm) — **3+ Papers**
- `Sessional_2/2024_Spring_DrAwaisAdnan` (Q.2 — core principles, differences, Big-O in $n$ vertices / $m$ edges, limitations of Prim's, `[15 marks]`)
- `Finals/2026_Spring_SirQasimJan` (Q.7 — fiber-optic cables connecting 8 rural towns, justify greedy strategy, find MST, `[15 marks]`)
- `Unknowns_Legacy/Finals_Old` (Q.9 — Kruskal's vs Prim's step-by-step MST diagram, `[12 min]`)

## 10. Huffman Coding & Greedy Justification — **2+ Papers**
- `Finals/2020_Spring_MrFazleBasit_Online` (Q.1 — frequency table, step-by-step tree, codes, receiver decoding, most/sub/least optimal trees, `[20 marks]`)
- `Sessional_2/2022_MrFazleBasit` (page 5 — justify greedy choice property & optimal substructure of Huffman encoding, `[6 marks]`)

## 11. Heap Height ($\Theta(\lg n)$ vs $O(\lg n)$) & `Max-Heapify` — **3 Papers**
- `Sessional_2/Batch14_Unspecified` (page 2 — heap height bound + `Max-Heapify` running time $O(\lg n)$ vs $O(h)$, `[1+3 marks]`)
- `Unknowns_Legacy/S2_Old` (Q.2 — heap height $\Theta(\lg n)$ vs $O(\lg n)$ `[1+3 marks]`; Q.5 — verify if integer array is a priority queue / heap `[4 marks]`)

## 12. Graph Representation (Adjacency Matrix vs Adjacency List) — **2 Papers**
- `Sessional_2/2022_MrFazleBasit` (page 2 — compare Time & Space complexity, `[6 marks]`)
- `Sessional_2/2024_Spring_DrAwaisAdnan` (Q.1 — differences, complexity in $V, E$, when each is preferred, `[15 marks]`)

## 13. Divide & Conquer vs Dynamic Programming — **Multiple Papers**
- `Sessional_2/Batch14_Unspecified` (Q.5 — differentiate D&C vs DP, `[2+2 marks]`)
- `Unknowns_Legacy/S2_Old` (page 3 — which real-life problems fit DP, memoization, `[4 marks]`)
- `Finals/2026_Spring_SirQasimJan` (Q.4 — Matrix Chain Order $m[i][j], s[i][j]$, parenthesization & tree `[10 marks]`; Q.6 — Job/Task Scheduling with deadlines & profit `[10 marks]`)

## 14. NP-Completeness, Optimization vs Decision Problems — **2+ Papers**
- `Finals/2022_Fall_MrFazleBasit` (Q.3 — "NP-Complete problems are hard to solve? How can we handle them?", `[4 marks]`)
- `Unknowns_Legacy/Finals_Old` (Q.3 — differentiate Optimization vs Decision problem + mapping example, `[4 marks]`)

## 15. Other Recurring Classic Problems
- **Master Theorem solving:** e.g. $T(n) = 3T(n/3) + 5$ (`Finals/2026_Spring_SirQasimJan`), $T(n) = T(n/2) + \Theta(1)$ (`S2_Old`), $T(n) = T(\lfloor n/2 \rfloor) + 1$ (`Finals_Old`).
- **Sorting choice with constraints:** 40 student names alphabetically (`Finals/2026_Spring_SirQasimJan`), drawbacks of Counting Sort (`Batch14`), Bubble/Selection Sort pseudocode (`Sessional_1/2024_Spring_DrAwaisAdnan`), two-sum in $O(n \lg n)$ (`Finals/2022_Fall_MrFazleBasit`).
- **Binary Tree building from array:** `BuildBinaryTree(arr)` (`Sessional_1/2024_Spring_DrAwaisAdnan`, page 2).
- **Two arrays $A[m], B[n]$ with $m \le n$:** (`Finals/2022_Fall_MrFazleBasit` Q.5 & `Finals_Old` page 4).

---

# Recommended Exam Study Checklist

1. **Master the 3 exact verbatim repeats first:**
   - Triple nested `for` loop with `if (a % 2 == 0) break;`
   - Quicksort unbalanced split ($1$ and $n-2$) + recursion tree + worst/best case
   - $T(n) = 7T(3n/22.5) + n^2$ substitution/recursion-tree proof
2. **Drill asymptotic proofs & recurrences:** $O, \Omega, \Theta$ proofs/disproofs, primitive operation counting, Master Theorem (and cases where Master Theorem *does not* apply).
3. **Practice the 2-value sorting trick** (`0/1`, `9/87`, `7/9`) and **Red-Black Tree bounds** ($2^{2k}-1$, $2^k-1$, $2\log_2(n+1)$).
4. **Work one full hand-trace each of:** Matrix Chain Multiplication, Huffman Coding, Job Scheduling with Deadlines, Coin Change (DP vs Greedy), Prim's & Kruskal's MST.
5. **Write recursive pseudocode without loops** and derive/solve its recurrence ($X^N$, Factorial, Binary Search, Tower of Hanoi).
