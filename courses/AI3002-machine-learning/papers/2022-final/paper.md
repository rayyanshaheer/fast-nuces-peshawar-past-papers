# 2022-final

# Density Based Clustering

[CLO 4] [Marks =15]

Given the following dataset D in the 2-d feature space:


![2D grid with labeled points A, B, C, D, E, F, G, H, I, J, K, L, M, N, O, P, Q, R, S, T, U, V](assets/fig_p01_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```markdown
The 2D grid has x-axis from 1 to 12 (bottom to top) and y-axis from 1 to 12 (left to right). Each point is labeled with a capital letter and located at integer coordinates (x, y).

Points and their coordinates:
- A: (1, 1)
- B: (2, 1)
- C: (1, 2)
- D: (2, 2)
- E: (3, 5)
- F: (11, 4)
- G: (3, 10)
- H: (4, 10)
- I: (4, 11)
- J: (5, 10)
- K: (7, 10)
- L: (10, 9)
- M: (10, 5)
- N: (9, 4)
- O: (10, 4)
- P: (11, 4)
- Q: (3, 9)
- R: (10, 3)
- S: (11, 3)
- T: (10, 2)
- U: (9, 3)
- V: (10, 5)  [Note: V and M are at the same coordinate (10,5)]
```

Note: Point V is at the same location as point M. The grid is 12x12 with integer coordinates.

</details>


Use the Manhattan distance (L₁ norm)

Apply DBSCAN and indicate which points are core points, border points and noise points. Use the following parameter settings:

- Radius = 1 and minPts = 2
- Radius = 1 and minPts = 4
- Radius = 2 and minPts = 4

!!!! For the eps-Neighborhood of point p, point p itself counts as well, for example if p finds just one other point in its eps-Neighborhood, the eps-Neighborhood(p) = 2. !!!

# Decision Tree Classifier

[CLO 3] [Marks =10+10]

In this problem, you will investigate building a decision tree for a binary classification problem. The training data is given in the following table with 16 instances that will be used to learn a decision tree for predicting whether a mushroom is edible or not based on its attributes (Color, Size and Shape).

| Instance | Color  | Size   | Shape     | Edible? |
|----------|--------|--------|-----------|---------|
| D1       | Yellow | Small  | Round     | Yes     |
| D2       | Yellow | Small  | Round     | No      |
| D3       | Green  | Small  | Irregular | Yes     |
| D4       | Green  | Large  | Irregular | No      |
| D5       | Yellow | Large  | Round     | Yes     |
| D6       | Yellow | Small  | Round     | Yes     |
| D7       | Yellow | Small  | Round     | Yes     |
| D8       | Yellow | Small  | Round     | Yes     |
| D9       | Green  | Small  | Round     | No      |
| D10      | Yellow | Large  | Round     | No      |
| D11      | Yellow | Large  | Round     | Yes     |
| D12      | Yellow | Large  | Round     | No      |
| D13      | Yellow | Large  | Round     | No      |
| D14      | Yellow | Large  | Round     | No      |
| D15      | Yellow | Small  | Irregular | Yes     |
| D16      | Yellow | Large  | Irregular | Yes     |

Page 2 | 3

<!-- page 2 -->

a. Which attribute would the algorithm choose to use for the root of the tree. Show the details of your calculations.

b. Draw the full decision tree that would be learned for this data (assume no pruning and you stop splitting a leaf node when all samples in the node belong to the same class, i.e., there is no information gain in splitting the node).

---

**K-means Clustering**  
[CLO 4] [Marks =5+10]

We want to perform $K$-means clustering manually with $K=2$ on a small example of six observations with two features.

| Obs. | 1 | 2 | 3 | 4 | 5 | 6 |
|------|---|---|---|---|---|---|
| $X_1$ | 1 | 1 | 6 | 5 | 0 | 4 |
| $X_2$ | 4 | 3 | 2 | 1 | 4 | 0 |

We use the Euclidean distance. Suppose that we initially assign the observations #1, #2, #3 as cluster 1 and the observations #4, #5, #6 as cluster 2.

(a) What are cluster centroids and cluster assignments after the first iteration of $K$-means clustering?

(b) Continue the algorithm of $K$-means clustering until it converges. Report the cluster centroids and cluster assignments after each iteration.

---

THE END

Page 3 | 3
