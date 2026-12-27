# final

| | | |
|---|---|---|
| 4 | Suppose you want to cluster the eight points shown below using k-means. | 10 marks |
| | | |
| | | $A_1$ | $A_2$ |
| | | --- | --- |
| | | $x_1$ | 2 | 10 |
| | | $x_2$ | 2 | 5 |
| | | $x_3$ | 8 | 4 |
| | | $x_4$ | 5 | 8 |
| | | $x_5$ | 7 | 5 |
| | | $x_6$ | 6 | 4 |
| | | $x_7$ | 1 | 2 |
| | | $x_8$ | 4 | 9 |
| | | | |
| | Assume that $k = 3$ and that initially the points are assigned to clusters as follows: $C_1 = \{x_1, x_2, x_3\}$, $C_2 = \{x_4, x_5, x_6\}$, $C_3 = \{x_7, x_8\}$. Apply the k-means algorithm until convergence (i.e., until the clusters do not change), using the Manhattan distance. | |

| 5 | Consider the set of points given in Figure 1. Assume that $eps = \sqrt{2}$ and $minpts = 3$ (including the center point). Using Euclidean Distance find all the density-based clusters in the figure using the DBSCAN algorithm. List the final clusters (with the points in lexicographic order, i.e., from A to J) and outliers. | 10 |
| --- | --- | --- |
| | | |
| | 

![Figure 1 showing 10 labeled points A-J on a 10x10 grid with some hand-drawn ellipses around groups of points](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[5,8] --> B[6,7]
    B --> C[6,5]
    C --> G[7,4]
    G --> H[9,4]
    H --> J[8,2]
    F[5,4] --> C
    F --> E[3,4]
    E --> D[2,4]
    D --> I[3,3]
    I --> E
    C --> F
    G --> H
    H --> J
    J --> G
    F --> E
    E --> D
    D --> I
    I --> E
```

- Points A, B, C, F, G, H, J form a connected chain with overlapping ellipses around C, F, G, H.
- Points D, E, I are grouped in a separate ellipse on the left.
- All points are placed on a 10x10 grid with coordinates (x,y) where x is horizontal (0-10) and y is vertical (0-10).
- Hand-drawn ellipses enclose: {D, E, I} and {C, F, G, H} — no ellipse connects A, B, or J to others directly.

</details>

 | |
| --- |
| | Figure 1 | |

| 6 | a. Construct Decision Tree for the dataset of Question 2. <br> b. Use Bayesian Classifier to classify the record (Diploma=MBA, Experience=Low, French=Yes, and reference=Good). | 15 |

<!-- page 2 -->

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** Fall 2017  
**Time Allowed:** 3:00 hour  
**Course:** Data Mining  

**Examination:** Final  
**Total Marks:** 60  
**Date:** 13 December, 2017  
**Instructor:** Shoaib M. Khan  

---

**NOTE:** Attempt all questions.

---

## Question 1 (10 Marks)

Describe the principles and ideas regarding Agglomerative Hierarchical Clustering. Show the different steps of the algorithm using the dissimilarity matrix below and single link clustering. Give partial results after each step.

$$
\begin{array}{c|ccccc}
 & 1 & 2 & 3 & 4 & 5 \\
\hline
1 & 0 & 2 & 4 & 10 & 8 \\
2 & 2 & 0 & 3 & 7 & 5 \\
3 & 4 & 3 & 0 & 9 & 6 \\
4 & 10 & 7 & 9 & 0 & 1 \\
5 & 8 & 5 & 6 & 1 & 0 \\
\end{array}
$$

---

## Question 2 (10 Marks)

Clearly show the steps from chromosome encoding to best solution for classification of decision attribute in the given table after three generations. Population size should be 3, use only crossover.

|         | Diploma | Experience | French | Reference | Decision |
|---------|---------|------------|--------|-----------|----------|
| $x_1$   | MBA     | Medium     | Yes    | Excellent | Accept   |
| $x_2$   | MBA     | Low        | Yes    | Neutral   | Reject   |
| $x_3$   | MCE     | Low        | Yes    | Good      | Reject   |
| $x_4$   | MSc     | High       | Yes    | Neutral   | Accept   |
| $x_5$   | MSc     | Medium     | Yes    | Neutral   | Reject   |
| $x_6$   | MSc     | High       | Yes    | Excellent | Accept   |
| $x_7$   | MBA     | High       | No     | Good      | Accept   |
| $x_8$   | MCE     | Low        | No     | Excellent | Reject   |

---

## Question 3 (5 Marks)

Construct FP-Tree for the following transactions, consider support count = 2.

| tid | items         |
|-----|---------------|
| 1   | {A, B}        |
| 2   | {A, B, D}     |
| 3   | {B, D, E}     |
| 4   | {B, C, D, E}  |
| 5   | {A, B, C}     |

---

PTO

<!-- page 3 -->

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:** M. Waman J. Khas  
**Program:** BS (CS)  
**Semester:** Fall 2018  
**Time Allowed:** 3:00 hour  
**Course:** Data Mining  

**Examination:** Final  
**Total Marks:** 95  
**Date:** Jan 1, 2019  
**Instructor:** Shoaib M. Khan  

---

**NOTE:** Attempt all questions.

---

## Bayesian Classifier (10+10 Marks)

**4.** How many probabilities will be required for a Bayesian Classifier to be calculated for the following dataset, with and without class conditional independence property?

**5.** Classify the following unseen sample with and without class conditional independence property.  
(F=sunny, T=cool, H=normal, Windy= true).

| Forecast | Temp | Humid | Windy | Play? |
|----------|------|-------|-------|-------|
| sunny    | hot  | high  | false | no    |
| sunny    | hot  | high  | true  | no    |
| overcast | hot  | high  | false | yes   |
| rainy    | mild | high  | false | yes   |
| rainy    | cool | normal| false | yes   |
| rainy    | cool | normal| true  | no    |
| overcast | cool | normal| true  | yes   |
| sunny    | mild | high  | false | no    |
| sunny    | cool | normal| false | yes   |
| rainy    | mild | normal| false | yes   |
| sunny    | mild | normal| true  | yes   |
| overcast | mild | high  | true  | yes   |
| overcast | hot  | normal| false | yes   |
| rainy    | mild | high  | true  | no    |

---

## Decision Tree Classifier (5+10+10 Marks)

Your task is to construct a decision tree that allows the patient to predict if a certain combination of foods will be fine, or will make him sick. The patient knows that three types of food are involved, but cannot determine which combinations of the three cause problems. The patient has collected the following information:

| Apple | Bean | Carrot | Outcome |
|-------|------|--------|---------|
| Yes   | Yes  | Yes    | Sick    |
| No    | Yes  | Yes    | Sick    |
| No    | Yes  | No     | Sick    |
| Yes   | Yes  | No     | Sick    |
| Yes   | No   | Yes    | Fine    |
| No    | No   | Yes    | Fine    |
| Yes   | No   | No     | Fine    |
| No    | No   | No     | Fine    |

**6.** Which of the attributes is the best choice to start? Why?

**7.** Use the attribute identified as the best starting selection, and constructs the decision tree based on the above sample set. Please order the tree by putting the positive branches ("Yes" cases) on the left, and the negative ones on the right.

**8.** Using a different attribute, construct an alternative decision tree from the same sample set. Select the first attribute in alphabetical order that is different from the one you chose in the previous question. So, if you selected “Apple” above, use “Bean” now, and if you selected “Bean” or “Carrot”, use “Apple” now. Please order the tree again by putting the positive branches (“Yes” cases) on the left, and the negative ones on the right.

---

Data Mining

<!-- page 4 -->

# Data Mining

## Genetic Algorithms [15+5]

a. Clearly show the steps from chromosome encoding to best solution for classification of Decision attribute in the given table after three generation. Population size should be 3, use only crossover.

|   | Diploma | Experience | Permit | Reference | Decision |
|---|---------|------------|--------|-----------|----------|
| x1 | MBA     | Medium     | Yes    | Excellent | Accept   |
| x2 | MBA     | Low        | Yes    | Neutral   | Reject   |
| x3 | MCE     | Low        | Yes    | Good      | Reject   |
| x4 | MSc     | High       | Yes    | Neutral   | Accept   |
| x5 | MSc     | Medium     | Yes    | Neutral   | Accept   |
| x6 | MSc     | High       | Yes    | Excellent | Accept   |
| x7 | MBA     | High       | No     | Good      | Accept   |
| x8 | MCE     | Low        | No     | Excellent | Reject   |

b. Definitely only crossover is not enough for generating new generation. Why?

## Clustering [10+10+10]

a. What are the characteristics of clusters K-Medoids/K-means are trying to find? What can be said about the optimality of the clusters they find? Both algorithms are sensitive to initialization; explain why this is the case.

b. Assume the following dataset is given: (2,2), (4,4), (5,5), (6,6), (8,8), (9,9), (0,4), (4,0). K-Means is used with k=4 to cluster the dataset. Moreover, Manhattan distance is used as the distance function to compute distances between centroids and objects in the dataset. Moreover, K-Means's initial clusters C1, C2, C3, and C4 are as follows:

- C1: {(2,2), (4,4), (6,6)}
- C2: {(0,4), (4,0)}
- C3: {(5,5), (9,9)}
- C4: {(8,8)}

Now K-means is run for a single iteration; what are the new clusters and what are their centroids?

c. Cluster the following data points using DBSCAN Algorithm with radius=1, and min_points=2, also show the clusters formation graphically.

|   |   |   | A |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
|   |   |   |   |   |   |   |   |   |
| 1 |   |   | A |   |   |   |   |   |
| 2 |   | B | C |   |   |   | D |   |
| 3 |   |   | E | F |   | G |   |   |
| 4 |   |   | H | I |   |   |   |   |
| 5 |   |   |   |   |   |   |   |   |
| 6 | J |   |   |   |   |   |   |   |
| 7 |   | K | L | M | N |   |   |   |
| 8 |   |   |   |   |   |   |   |   |
| 9 |   |   | O |   |   |   |   |   |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |


![Grid of data points labeled A to O with coordinates from 1-9 on both axes](assets/fig_p04_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
| Row \ Col | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|-----------|---|---|---|---|---|---|---|---|---|
| 1         |   |   |   |   | A |   |   |   |   |
| 2         |   | B |   |   | C |   |   |   | D |
| 3         |   |   |   |   | E | F |   | G |   |
| 4         |   |   |   |   | H | I |   |   |   |
| 5         |   |   |   |   |   |   |   |   |   |
| 6         | J |   |   |   |   |   |   |   |   |
| 7         |   | K | L |   | M | N |   |   |   |
| 8         |   |   |   |   |   |   |   |   |   |
| 9         |   |   | O |   |   |   |   |   |   |
```

- Coordinates are 1-indexed (row, column).
- Each letter corresponds to its position in the grid (e.g., A is at (1,5), B is at (2,2), etc.).
- All cells are empty except those labeled with letters A to O.

</details>
