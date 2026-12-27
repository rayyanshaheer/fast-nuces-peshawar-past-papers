# 2025-spring-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

Artificial Intelligence (AI2002) / App. Artificial Intelligence (AI4007)  
Final Exam  
Date: 26th May 2025  
Course Instructor(s): Dr. Waqas Ali / Shahzeb Khan  
Total Time (Hrs): 3  
Total Marks: 70  
Total Questions: 7  


Attempt all the questions.  

---

**CLO 2: Express appreciation of the goals, subareas, achievements and difficulties of AI.**

**Q1:** Explain the main features of Genetic Algorithms (GA) by applying them to the N-Queens problem (32×32 board with 32 queens). You do not need to solve the problem. Just describe how the Genetic Algorithm would be used to approach and solve it. Focus on explaining key Genetic Algorithm components. Marks will be awarded based on how clearly you describe each component and how well you relate it to the N-Queens problem.  
[10]

---

**CLO 2: Express appreciation of the goals, subareas, achievements and difficulties of AI.**

**Q2:** Consider that you are asked to build a neural network to classify grayscale images of clothing items into 10 categories (e.g., T-shirt, trousers, shoes, etc.), i.e., it is a multiclass classification problem. Each image is 28×28 pixels, resulting in a 784-dimensional input vector.  

a) Propose an appropriate Multi-Layer Perceptron (MLP) architecture for this classification task. Your answer should include: Number of input and output neurons, A suggested number of hidden layers and neurons per layer and Activation functions used at each layer and why they are suitable. (3)  

b) Briefly describe how this MLP would be trained. In your answer, explain the role of: The loss function, the optimization technique and the process of backpropagation. (4)  

c) Suppose your model performs very well on the training data but poorly on test data. What could be the possible reasons for this issue? Suggest ways to address this problem. (3)  

---

**CLO 3: Apply methods of blind as well as informed search on problems related to programs.**

**Q3:** You are playing a game called Kingdom Quest. You are a young ruler making choices to protect your kingdom. After each of your moves, an enemy advisor tries to make things harder for you by choosing the worst outcome.  

You realize that you can model this game using a simple Game Tree as shown in Figure 1. Solve it using Alpha Beta Pruning. Show your work in detail.  
[10]

---

Spring 2025  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  


![Game tree with nodes A, B, C, D, E, F, G, H, J, L, N, P, R, and values 10, 2, 20, 5, 1, 10, 4, 6, 7, 8, 6, 7, 9, labeled with Min/Max at each level](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Max A] --> B[Min B]
    A --> C[C]
    A --> D[D]
    B --> E[Max E]
    B --> F[F]
    C --> G[G]
    C --> H[H]
    D --> I[6]
    D --> J[J]
    E --> K[10]
    E --> L[L]
    F --> M[5]
    G --> N[N]
    G --> O[4]
    H --> P[P]
    H --> Q[8]
    J --> R[R]
    L --> S[2]
    L --> T[20]
    N --> U[1]
    N --> V[10]
    P --> W[6]
    P --> X[7]
    R --> Y[7]
    R --> Z[9]
```

- Min/Max labels are assigned to nodes: A (Max), B (Min), E (Max), L (Min), C (Max), G (Max), H (Max), D (Max), J (Max), R (Max).
- Leaf nodes contain numerical values: 10, 2, 20, 5, 1, 10, 4, 6, 7, 8, 6, 7, 9.
- The diagram represents a minimax game tree with alternating Max and Min levels.

</details>


Figure 1: Game tree

---

CLO 3: Apply methods of blind as well as informed search on problems related to programs.

Q4: You are helping a new student schedule four courses for the semester. The student has some unavailable time slots (grayed out in Table 2), and each course offers several options for lectures and/or recitations as shown in Table 1.

Lecture times use the following format: MWF = Monday, Wednesday, Friday and TR = Tuesday, Thursday.

Table 1: Available Class Times  

| Course     | Lecture Times                  | Recitation Times             |
|------------|--------------------------------|------------------------------|
| English    | 11, 12 (MWF)                   | 10, 11, 12, 1 (TR)          |
| Physics    | 12, 1 (MWF)                    | 11, 1, 2 (TR)               |
| Chemistry  | 10, 11, 12, 1, 2, 3 (MWF)     | None                        |
| Math       | 10, 11 (MWF & TR)              | None                        |

Table 2: Available Time Slots  

| Time | MWF      | TR       |
|------|----------|----------|
| 10   |          |          |
| 11   |          | [SHADED] |
| 12   |          |          |
| 1    | [SHADED] | [SHADED] |
| 2    | [SHADED] |          |
| 3    |          |          |

Naming Convention  

- L-English = English Lecture  
- R-English = English Recitation  
- L-Physics = Physics Lecture  
- R-Physics = Physics Recitation  
- L-Chem = Chemistry Lecture  
- L-Math = Math Lecture  
- 10M = 10 AM on MWF, 11T = 11 AM on TR, etc.

Constraints  

- Each class must be assigned to exactly one timeslot.  
- Each timeslot can be assigned to a maximum of one class.  
- Do not schedule any class during unavailable time slots.  
- For Math, lecture time must be the same on both MWF and TR.

Spring 2025  
Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

Model and solve this problem using the Constraint Satisfaction Problem (CSP) framework. Clearly define variables, domains, and constraints. Also, write the name of the Airforce hero who led operation recently against India for bonus. Then, find a valid schedule that satisfies all conditions. Show your work in detail.  

CLO 4: Summarize concepts and approaches in knowledge representation, planning, learning, robotics, and other AI areas.  

Q5: Before swimming in an unknown river, you want to determine which animals are dangerous. [10]  
The following rules and facts are provided:  

| Rules | Facts (Assertions) |  
|-------|--------------------|  
| • P0: If (?x) is a mammal → then (?x) is not a crocodile<br>• P1: If (?x) is not a crocodile and (?x) lives underwater → then (?x) is a manatee<br>• P2: If (?x) is a mammal and (?x) lives underwater → then (?x) is a hippo<br>• P3: If (?x) is a crocodile or (?x) is a hippo → then (?x) is dangerous | • A0: Spike is a mammal<br>• A1: Fido is a mammal<br>• A2: Fido lives underwater<br>• A3: Rover is a crocodile |  

You may make the following assumptions about forward chaining:  

- Apply rule-ordering to resolve conflicts.  
- Add new facts to the bottom of the list.  
- If a rule matches multiple assertions, process matches top to bottom (e.g., A1 before A2).  

Run forward chaining on the rules and assertions provided. Answer the following by showing your work.  

1. Which animals (Fido, Spike, Rover) are determined to be dangerous?  
2. Which animals (Fido, Spike, Rover) are determined to be safe?  

CLO 4: Summarize concepts and approaches in knowledge representation, planning, learning, robotics, and other AI areas.  

Q6: You are provided with customer data from an online store. Each customer is described by two features: Annual Income (in $1000s) and Spending Score (on a scale from 0 to 100). The data for 6 customers is shown below: [10]  

| Customer ID | Annual Income | Spending Score |  
|-------------|---------------|----------------|  
| 1           | 15            | 39             |  
| 2           | 16            | 81             |  
| 3           | 17            | 6              |  
| 4           | 22            | 94             |  
| 5           | 23            | 3              |  
| 6           | 24            | 72             |  

Spring 2025  
Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

Apply K-Means Clustering with k = 2 using the following initial centroids: Cluster A (C₁): Customer 1 = (15, 39) and Cluster B (C₂): Customer 2 = (16, 81)

You are required to:

a) Run the K-Means algorithm for three full iterations. In each iteration: (8)  

- Assign each customer to the nearest cluster based on current centroids.  
- Recalculate the centroid of each cluster.  

After the third iteration, list the final clusters and their centroids.  

b) Briefly state whether further iterations would change the cluster assignments or not. (2)  

Note: Use Euclidean distance ($d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$) for calculations. Show every calculation.  

CLO 5: Program AI applications by implementing the concepts learned in the course.  

Q7: Consider the following feedforward neural network:  
[10]  


![Feedforward neural network diagram with Input Layer (X₁, X₂), Hidden Layer (a₁, a₂), Output Layer (y'), and weights w₁ to w₆](assets/fig_p04_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    subgraph Input Layer
        X1[X₁]
        X2[X₂]
    end

    subgraph Hidden Layer
        a1[a₁]
        a2[a₂]
    end

    subgraph Output Layer
        y'[y']
    end

    X1 -->|w₁| a1
    X2 -->|w₂| a1
    X1 -->|w₃| a2
    X2 -->|w₄| a2
    a1 -->|w₅| y'
    a2 -->|w₆| y'
```

- The diagram shows a feedforward neural network with 2 input nodes, 2 hidden nodes, and 1 output node.
- All connections are directed from input to hidden to output layer.
- Weights w₁ through w₆ are explicitly labeled on each connection.

</details>
  

Given the following data, determine the updated weights (w₁, w₂, w₃, w₄, w₅, and w₆) after performing one backpropagation step using gradient descent.  

Inputs: X₁ = 0.5 and X₂ = 2  
Initial Weights: w₁ = 0.2, w₂ = 0.5, w₃ = 0.1, w₄ = 0.6, w₅ = 0.3 and w₆ = 0.4  
Hidden Layer Neurons: a₁ = w₁ X₁ + w₂ X₂ and a₂ = w₃ X₁ + w₄ X₂  
Output Layer Neuron: y' = w₅ a₁ + w₆ a₂  
Learning Rate: α = 0.03  

Note: Show every calculation.  

-------------------------- The End --------------------------  

Spring 2025  
Department of Computer Science
