# 2023-summer

# National University
Of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BSCS  
**Semester:** Summer-2023  
**Time Allowed:** 2 Hours 30 minutes  
**Course:** AI - Lab  

**Examination:** Final  
**Total Marks:** 60 (Weightage 50%)  
**Date:** Tuesday, August 08, 2023  
**Instructor:** Muhammad Ahsan  

---

## Note:
- Attempt all questions.
- Don’t rush, carefully understand the problem and then go for solution.
- Understanding the question is part of the Exam.
- An individual may be assigned with straight ZERO if the submitted assessed task is copied/cheated from another individual/internet/found using the internet.
- Create a folder named as Roll number, name and section i.e (20P-1234_Name), copy all the files in the folder and submit that folder.

---

## Question #1 [Marks 15]

Searching problems in the modern era are efficiently tackled using various advanced algorithms like A* BFS, DFS and many others. These algorithms leverage heuristics and intelligent search techniques to optimize the process and find solutions quickly and accurately. In this question, you are given a two-dimensional array of integers, and your task is to perform search operations on it.

1. Develop module to initialize the array with random numbers.
2. Develop module to search for a specific number 'X' given by user in the array using the A* algorithm.
3. Develop module to execute the stochastic hill-climbing algorithm on the array.

---

## Question #2 [Marks 20]

Given an adjacency matrix representing a graph, create a Python function called IDS that performs Iterative Deepening Search (IDS) on the graph to find a specified node. The function should take the graph and the target node as input and return the list of visited nodes during the search.

**Actors:** Graph Search System  
**Goal:** To find the path from a starting node (S) to a target node (F) using Iterative Deepening Search (IDS) algorithm.

---

CL2002 - Artificial Intelligence Lab

<!-- page 2 -->

Graph:


![Directed weighted graph with nodes S, A, B, C, D, E, F, G and edge weights](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    S -->|5| A
    S -->|2| B
    S -->|4| C
    A -->|10| D
    A -->|6| E
    B -->|7| E
    B -->|2| A
    C -->|5| E
    C -->|9| G
    D -->|8| F
    E -->|6| F
    E -->|3| G
    G -->|2| F
```

- Nodes S and F are shaded, indicating start and end points.
- All edges are directed with explicit weights.
- The graph is a directed weighted graph with 8 nodes and 13 edges.

</details>


Preconditions:

- A graph represented as an adjacency matrix.
- The starting node (S) and the target node (F) are specified.

Exceptions:

- If the graph is empty or invalid, the system reports an error.
- If the target node (F) is not present in the graph, the system reports that the node could not be found.

Question # 3 [Marks 10]

A telecommunications company wants to predict whether a customer will churn (leave) their service based on two features: the total amount spent by the customer and the number of customer service calls made. They have collected data on existing customers, including whether they churned or not. For implementation for this you have to implement the Perceptron algorithm from scratch for binary classification. You are given a dataset with two features and corresponding class labels (0 or 1). Your task is to create a Python implementation of the Perceptron algorithm to classify the data points.


![Diagram of a perceptron with inputs x1, x2, ..., xn, weights w1, w2, ..., wn, linear function z, activation function f, and output y](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    subgraph Inputs
        x1[x1]
        x2[x2]
        xn[xn]
    end

    z[z]:::linear
    f[f]:::activation

    x1 -->|w1| z
    x2 -->|w2| z
    xn -->|wn| z

    z --> f
    f -->|y| Output[Output]

    classDef linear fill:#cccccc,stroke:#333,stroke-width:2px;
    classDef activation fill:#999999,stroke:#333,stroke-width:2px;
```

- The large circle is split vertically into two halves: left labeled `z` (linear function), right labeled `f` (activation function).
- Arrows from inputs `x1`, `x2`, ..., `xn` to `z` are labeled with weights `w1`, `w2`, ..., `wn`.
- The output `y` is shown as an arrow exiting from `f` to the "Output" node.
- The diagram visually represents a single artificial neuron (perceptron) with weighted inputs, a linear combination, and an activation function.

</details>


Your implementation should include:

CL2002 - Artificial Intelligence Lab

<!-- page 3 -->

- Initializing the weights and bias.
- Implementing the activation function (step function).
- Updating the weights and bias based on misclassified points.
- Iterating over the dataset for a specified number of epochs.

Following is the sample data which contains the total_spending, service_call_count features followed by the label churned.ss

```text
customer_data = [
    [100, 2, 0], [300, 1, 0],  [50, 5, 1],  [200, 3, 0],
    [75, 2, 1],  [150, 1, 0],  [250, 4, 1],
    [180, 2, 0],  [120, 3, 0],  [90, 1, 1]
]
```

## Question # 4 [Marks 15]

Suppose you have a dataset containing information about various houses, including features like area, number of bedrooms, distance from the city center, and the corresponding house prices. The goal is to use the Weighted KNN algorithm to predict the price of a new house based on its features. Make sure you understand the problem as it's not vanilla KNN, there is weights concept included. Sample data is as follows.

```text
# Sample data
data = {
    'area': [1200, 1500, 1800, 1000, 2000],
    'bedrooms': [2, 3, 3, 1, 4],
    'distance_from_center': [5, 8, 10, 3, 15],
    'price': [20000, 25000, 28000, 18000, 32000],
    'weights': [0.7, 0.9, 0.6, 0.8, 0.5]  # Weights for Weighted KNN
}
```

NOTE: There is Zero tolerance to plagiarism. If any solution to any question is caught in any sort of plagiarism, ZERO marks will be assigned to that question straight forward.

GOOD LUCK 😊

CL2002 - Artificial Intelligence Lab
