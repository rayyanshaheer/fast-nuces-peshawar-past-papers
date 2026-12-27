# 2015-spring

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** CS-11 & CS 12  
**Semester:** SPRING – 2015  
**Time Allowed:** 1:00 hour  
**Course:** Artificial Intelligence  

**Examination:** Sessional - II  
**Total Marks:** 55 Weightage: 15  
**Date:** 16/04/2015  
**Instructor:** Dr. Hafeez  

---

**NOTE:** Attempt all questions. Distribute your time according to question’s overall weightage.

---

## Question # 01:  
[Marks: 4+5+6]

**A.** What are the two conditions for A* search to be optimal for graphs as well as for trees?

**B.** Explain with example how Stochastic Beam Search algorithm will choose k successors from a pool of successor states? In your example use arbitrary numbers for fitness of a state, as well as for randomness.

**C.** Given the initial population states of 8-Queen problem and their fitness (28 being the goal). List the steps involved using Genetic Algorithm (GA) in generating the first generation of states?

| State       | Fitness |
|-------------|---------|
| 2 4 7 4 8 5 5 2 | 24      |
| 3 2 7 5 2 4 1 1 | 23      |
| 2 4 4 1 5 1 2 4 | 20      |
| 3 2 5 4 3 2 1 3 | 11      |

---

## Question # 02:  
Consider the following graph with nodes $n$, $n'$ and goal node $G$. Given cost and heuristic functions as well as assuming consistency property, mathematically prove that the total cost function $f(n)$ is non-decreasing i.e. $f(n') \ge f(n)$, $h(n)$ is a lower bound on the actual minimum cost of the lowest-cost path from $n$ to a goal node.

[Marks: 5]


![Graph with nodes n, n', G, edges labeled c(n,n'), h(n), h(n')](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    n -->|c(n,a,n')| n'
    n -->|h(n)| G
    n' -->|h(n')| G
```

- Nodes: `n`, `n'`, and `G` represent states or nodes in a search graph.
- Edges: The edge from `n` to `n'` is labeled with cost `c(n,a,n')`, while edges from `n` and `n'` to goal `G` are labeled with heuristics `h(n)` and `h(n')`, respectively.
- This diagram illustrates a typical structure in heuristic search (e.g., A*), where `h(n)` estimates the cost from node `n` to goal `G`.

</details>


---

## Question # 03:  
[Marks: 5+6+4]

**A.** What are the three reasons for Hill Climbing algorithm to be incomplete?

**B.** Shortly explain (in 2 to 3 lines each) between Stochastic Hill Climbing, First choice Hill Climbing, Random Restart Hill Climbing?

**C.** Consider a very large state space with a search success probability $p=0.32$. Considering a Random Restart Hill Climbing; what is the expected number of restarts (number of success? number of failures?) And Average number of steps (if avg. of success is 22 and avg. of failure is 50)?

---

Scanned by CamScanner
