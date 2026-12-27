# 2026-spring-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

You have designed a custom, hybrid search agent strictly limited by memory. The agent operates under the following rules:  

**Phase 1 (Uninformed):** It executes standard Breadth-First Search (BFS) strictly up to depth d=1 (where [S] is at depth 0). It evaluates all nodes at depth 1.  

**Phase 2 (Local Search):** From the fringe nodes generated at depth 1, the agent selects the single node with the lowest heuristic value to act as the new initial state for the next phase called the Hill Climbing search.  

**Phase 3:** The Hill Climbing algorithm explores downwards. It can only move to a child node if h(child) < h(parent). If it hits a local optimum before reaching [G], the algorithm fails.  

a. Trace the exact execution of this hybrid algorithm. Which node is selected at the end of Phase 1? What is the final path generated, and does the agent successfully find [G]? [8]  

b. Identify the specific type of algorithmic failure that occurs in this tree. If we replace the strategy used in phase 2 with Simulated Annealing, explain theoretically how the 'temperature' parameter could allow the agent to eventually reach [G]. [7]  

CLO 2: Express appreciation of the goals, subareas, achievements and difficulties of AI.  

Q3: A university wants to group students based on their study hours per week and assignment scores. The following dataset is available: [10]  

| Student | Study Hours (per week) | Assignment Score |  
|---------|------------------------|------------------|  
| S1      | 2                      | 9                |  
| S2      | 3                      | 8                |  
| S3      | 3                      | 3                |  
| S4      | 8                      | 8                |  
| S5      | 9                      | 5                |  
| S6      | 8                      | 2                |  

Apply K-Means Clustering with k = 2 using the following initial centroids: Cluster A (C₁): Student S1 = (2, 9) and Cluster B (C₂): Student S6 = (8, 2). You are required to:  

a. Run the K-Means algorithm for one iteration. In this iteration: [7]  

   - Assign each student to the nearest cluster based on current centroids.  
   - Recalculate the centroid of each cluster.  
   After this iteration, list the final clusters and their centroids.  

b. How does the algorithm evaluate its stopping criteria at this stage to decide whether to stop or perform another iteration? Provide proper arguments. [3]  

Note: Use Euclidean distance for calculations. Show every calculation.  

CLO 3: Apply methods of blind as well as informed search on the problem related to the programs.  

Q4: A delivery robot needs to find the shortest path to a package drop-off point while avoiding obstacles. The robot’s navigation system uses a cost function to determine the best move at each step. The robot can only move up, down, left, or right on a 5x5 grid (given below) satisfying the following rules: [10]  

- The robot must always move to the adjacent node with the lowest cost value.  
- If no adjacent node has a lower cost value, the robot cannot move.  
- Obstacles (denoted as X) cannot be passed.  

Spring 2026  
Department of Computer Science

<!-- page 2 -->

CLO # 3: Solve problems involving line integral and surface integral.

---

Q5: If possible, find a function $ f $, such that $ \vec{F} = \nabla f $ where

$$
\vec{F}(x, y, z) = \left( yz e^{x y},\ xz e^{x y},\ xy e^{x y} + z \right).
$$

---

Q6: Evaluate the line integral

$$
\int_C \vec{F} \cdot d\vec{r}
$$

where $ \vec{F}(x, y) = \left( xy,\ x^2 \right) $,

and the curve $ C $ consists of the line segment from $ (0, 0) $ to $ (2, 1) $ and the curve $ y = \sqrt{x} $ from $ (2, 1) $ to $ (4, 2) $.

---

Q7: Determine whether the vector field is conservative.

$$
\vec{F}(x, y, z) = \left( 2xy + z^2,\ x^2 + 2yz,\ 2xz + y^2 \right)
$$

If it is, find a potential function $ f(x, y, z) $, and evaluate the line integral

$$
\int_C \vec{F} \cdot d\vec{r}
$$

from $ (0, 0, 0) $ to $ (1, 1, 1) $.

---

Good Luck
