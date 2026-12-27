# 2020-sessional-1

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** CS-17A & CS 17B  
**Semester:** SPRING – 2020  
**Time Allowed:** 1:00 hour  
**Course:** Artificial Intelligence  
**Examination:** Sessional - 1  
**Total Marks:** 40  
**Weightage:** 15  
**Date:** 25/02/2020  
**Instructor:** Dr. Hafeez Ur Rehman  

---

**NOTE:** Attempt all questions.

---

## Question # 01:  
[Marks: 5 x 04]

Answer the following questions in 2-3 lines:

1. Explain with example the following statement in the context of rational agents: “A lot of rational behavior has nothing to do with logic”.

2. Define the following environment types: Discrete, Stochastic, Sequential and Continuous.

3. What are the problems associated with AI’s Turing test?

4. What are the two properties of Model based Reflex Agents? How they differ from reflex agents?

5. For which type of search problems BFS (Breadth First Search) is better than UCS (Uniform Cost Search)? Give an example.

---

## Question # 02:  
[Marks: 10]

Consider an artificially intelligent agent that plays the 15-puzzle game with one of the following goal states G1 or G2:


![Grid for G1: 4x4 grid with numbers 1 to 15 arranged as: row1: 1,2,3; row2: 4,5,6,7; row3: 8,9,10,11; row4: 12,13,14,15](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
|     | 1   | 2   | 3   |
|-----|-----|-----|-----|
| 4   | 5   | 6   | 7   |
| 8   | 9   | 10  | 11  |
| 12  | 13  | 14  | 15  |
```

Note: The top-left cell is empty (no number), while the rest are filled with numbers 1 to 15 in row-major order starting from the second cell of the first row. The grid is 4x4, with the first row having an empty cell at (1,1), followed by 1, 2, 3.

</details>



![Grid for G2: 4x4 grid with numbers 1 to 15 arranged as: row1: 1,2,3,4; row2: 5,6,7,8; row3: 9,10,11,12; row4: 13,14,15, blank](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
| 1  | 2  | 3  | 4  |
|----|----|----|----|
| 5  | 6  | 7  | 8  |
| 9  | 10 | 11 | 12 |
| 13 | 14 | 15 |    |
```

- Grid is 4x4 with numbers 1 to 15 in row-major order.
- Bottom-right cell is empty (blank).
- All other cells contain consecutive integers from 1 to 15.

</details>


Which of the following initial states S1 and S2 are reachable to goal G1 and which one is reachable to goal G2? Also, give reason to support your answer?


![Grid for S1: 4x4 grid with numbers: row1: 5,1,4,3; row2: 2, blank, 6,7; row3: 8,9,10,11; row4: 12,14,13,15](assets/fig_p01_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
| 5  | 1  | 4  | 3  |
|----|----|----|----|
| 2  |    | 6  | 7  |
| 8  | 9  | 10 | 11 |
| 12 | 14 | 13 | 15 |
```

- The grid is 4x4 with one blank cell at position (2,2).
- All other cells contain integers from 1 to 15, with 13 and 14 swapped in the last row.
- The blank cell is explicitly empty, not marked as [SHADED].

</details>



![Grid for S2: 4x4 grid with numbers: row1: 11,12,7,14; row2: 13,5,6,15; row3: 8,9,10, blank; row4: 4,1,2,3](assets/fig_p01_04.png)

<details>
<summary>Diagram data (AI-readable)</summary>

|     |     |     |     |
|-----|-----|-----|-----|
| 11  | 12  | 7   | 14  |
| 13  | 5   | 6   | 15  |
| 8   | 9   | 10  |     |
| 4   | 1   | 2   | 3   |

</details>


---

## Question # 03:  
[Marks: 10]

Consider an unbounded search tree with branching factor of 500 and depth of the shallowest goal state at 50th level (assuming the worst case). What is Time and Space complexity (in terms of number of nodes) of BFS, DFS and Iterative deepening search strategies for this tree (don’t write asymptotic notation but actual number of nodes)?

---

Artificial Intelligence (CS 401)
