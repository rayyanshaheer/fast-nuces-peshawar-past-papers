# Finals/2026_Spring_SirQasimJan

## page_01.jpg (`Finals/2026_Spring_SirQasimJan/page_01.jpg`)
_Transcribed by `qwen2.5vl:3b` in 202.5s_

# Design and Analysis of Algorithm (CS2009)

## Final Exam

- **Date:** 13th May, 2026
- **Course Instructor(s):** Qasim Jan
- **Total Time (Hrs):** 3
- **Total Marks:** 60
- **Total Questions:** 7

---

## Course Objectives (CLOs)

1. Analyze the time complexity and space complexity of different algorithms.
2. Explain Big O, Big Omega, and Theta notations.
3. What are the features of an efficient algorithm? Explain with an example.
4. Evaluate the correctness of algorithms by using theorem proving and executing test cases.
5. Apply fundamental algorithms knowledge to solve practical problems.

---

## Questions

### Question 1
- **Q1:** Explain Big O, Big Omega, and Theta notations.
- **Marks:** 3

### Question 2
- **Q2:** What are the features of an efficient algorithm? Explain with an example.
- **Marks:** 3

### Question 3
- **Q3:** Evaluate the correctness of algorithms by using theorem proving and executing test cases.
- **Marks:** 4

### Question 4
- **Q4:** Solve the following recurrence using the Master Theorem:
  - **a)** $T(n) = 3T\left(\frac{n}{3}\right) + 5$
  - **Marks:** 4

### Question 5
- **Q5:** Derive the recurrence relation for the running time of Quick Sort and solve it for the worst case.
- **Marks:** 5

### Question 6
- **Q6:** Consider $A_1 = 5 \times 4$, $A_2 = 4 \times 6$, $A_3 = 6 \times 2$, $A_4 = 2 \times 7$. Use the Matrix Chain Order Algorithm to:
  1. Fill the DP table $m[i][j]$ (minimum number of scalar multiplications).
  2. Print the optimal parenthesization using the $s[i][j]$ table.
  3. Draw the tree structure for the optimal parenthesization.
- **Marks:** 10

### Question 7
- **Q7:** There are 40 students in a course, and the teacher wants them to set alphabetical order of their names in Exam Hall. Write an algorithm that takes minimum time to sort them. Also, give justification for why your algorithm is efficient.
- **Marks:** 10

### Question 8
- **Q8:** Design algorithms using different algorithm techniques.
  - **a)** An organization has 6 different tasks to complete. Each task $i$ requires $t_i$ hours to finish, has a deadline $d_i$ hours from now, and yields a profit $p_i$ if completed before or on its deadline. You can only work on one task at a time. Either start a task or leave. No other option.
  - **Marks:** 10

| Task | 1   | 2   | 3   | 4   | 5   | 6   |
|------|------|------|------|------|------|------|
| Hour ($t_i$) | 2   | 1   | 3   | 2   | 1   | 2   |
| Deadline ($d_i$) | 4   | 1   | 2   | 5   | 3   | 6   |
| Profit ($p_i$) | 50  | 20  | 100 | 70  | 30  | 40  |

---

## page_02.jpg (`Finals/2026_Spring_SirQasimJan/page_02.jpg`)
_Transcribed by `qwen2.5vl:3b` in 176.4s_

# University Exam Paper

## Question 1
Identify suitable algorithmic strategies, solve this problem, and find the optimal task schedule. Clearly list, selected tasks, their start/ end time, total hours, total profit.

## Question 2
A telecommunications company is tasked with laying fiber-optic cables to connect 8 rural towns. The towns are connected by a set of potential roads with the following costs:
Vertices (Towns): {1, 2, 3, 4, 5, 6, 7, 8}

|  | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 |  | 11 | 13 |  |  |  |  |  |
| 2 | 11 |  | 15 | 8 | 12 |  | 6 |  |
| 3 | 13 | 15 |  | 2 |  |  |  |  |
| 4 |  | 8 | 12 |  | 14 | 10 | 11 |  |
| 5 |  | 12 | 14 |  |  | 11 |  |  |
| 6 |  | 6 | 10 | 11 | 11 |  | 21 |  |
| 7 |  |  | 11 |  |  | 21 |  | 7 |  |
| 8 |  |  |  | 7 |  |  |  |  |

Identify and justify the most suitable greedy strategy for solving this problem. Find a minimum spanning tree that connects all the towns.

Highlight edges that are included.

---
