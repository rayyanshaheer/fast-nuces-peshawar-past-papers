# 2025-spring-final

## page_01.jpg (`page_01.jpg`)
_Transcribed by `qwen2.5vl:7b` in 15.0s_

# National University of Computer and Emerging Sciences
# Peshawar Campus

## Artificial Intelligence (AI2002) / Final Exam
## App. Artificial Intelligence (AI4007)
**Date:** 26<sup>th</sup> May 2025
**Course Instructor(s):** Dr. Waqas Ali / Shahzeb Khan
**Total Time (Hrs):** 3
**Total Marks:** 70
**Total Questions:** 7

| Roll No | Section | Student Signature |
|---------|---------|-------------------|
|         |         |                   |

**Do not write below this line**

**Attempt all the questions.**

### CLO 2: Express appreciation of the goals, subareas, achievements and difficulties of AI.

**Q1:** Explain the main features of Genetic Algorithms (GA) by applying them to the N-Queens problem (32x32 board with 32 queens). You do not need to solve the problem. Just describe how the Genetic Algorithm would be used to approach and solve it. Focus on explaining key Genetic Algorithm components. Marks will be awarded based on how clearly you describe each component and how well you relate it to the N-Queens problem.

### CLO 2: Express appreciation of the goals, subareas, achievements and difficulties of AI.

**Q2:** Consider that you are asked to build a neural network to classify grayscale images of clothing items into 10 categories (e.g., T-shirt, trousers, shoes, etc.), i.e., it is a multiclass classification problem. Each image is 28x28 pixels, resulting in a 784-dimensional input vector.

a) Propose an appropriate Multi-Layer Perceptron (MLP) architecture for this classification task. Your answer should include: Number of input and output neurons, A suggested number of hidden layers and neurons per layer and Activation functions used at each layer and why they are suitable. (3)

b) Briefly describe how this MLP would be trained. In your answer, explain the role of: The loss function, the optimization technique and the process of backpropagation. (4)

c) Suppose your model performs very well on the training data but poorly on test data. What could be the possible reasons for this issue? Suggest ways to address this problem. (3)

### CLO 3: Apply methods of blind as well as informed search on problems related to programs.

**Q3:** You are playing a game called Kingdom Quest. You are a young ruler making choices to protect your kingdom. After each of your moves, an enemy advisor tries to make things harder for you by choosing the worst outcome.

You realize that you can model this game using a simple Game Tree as shown in Figure 1. Solve it using Alpha Beta Pruning. Show your work in detail.

```markdown
Spring 2025
Department of Computer Science
Page 1 of 4

---

## page_02.jpg (`page_02.jpg`)
_Transcribed by `qwen2.5vl:7b` in 12.4s_

# National University of Computer and Emerging Sciences
**Peshawar Campus**

| **CLO 3:** Apply methods of blind as well as informed search on problems related to programs. |

**Q4:** You are helping a new student schedule four courses for the semester. The student has some unavailable time slots (grayed out in Table 2), and each course offers several options for lectures and/or recitations as shown in Table 1.

Lecture times use the following format: MWF = Monday, Wednesday, Friday and TR = Tuesday, Thursday.

| Table 1: Available Class Times |
| --- |
| | Lecture Times | Recitation Times |
| English | 11, 12 (MWF) | 10, 11, 12, 1 (TR) |
| Physics | 12, 1 (MWF) | 11, 1, 2 (TR) |
| Chemistry | 10, 11, 12, 1, 2, 3 (MWF) | None |
| Math | 10, 11 (MWF & TR) | None |

| Table 2: Available Time Slots |
| --- |
| Time | MWF | TR |
| 10 |  |  |
| 11 |  |  |
| 12 |  |  |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |

**Naming Convention**
- L-English = English Lecture
- R-English = English Recitation
- L-Physics = Physics Lecture
- R-Physics = Physics Recitation
- L-Chem = Chemistry Lecture
- L-Math = Math Lecture
- 10M = 10 AM on MWF, 11T = 11 AM on TR, etc.

**Constraints**
- Each class must be assigned to exactly one timeslot.
- Each timeslot can be assigned to a maximum of one class.
- Do not schedule any class during unavailable time slots.
- For Math, lecture time must be the same on both MWF and TR.

**Spring 2025**
**Department of Computer Science**
**Page 2 of 4**

**CS Scanned with CamScanner**

---

## page_03.jpg (`page_03.jpg`)
_Transcribed by `qwen2.5vl:7b` in 14.6s_

# National University of Computer and Emerging Sciences
**Peshawar Campus**

Model and solve this problem using the Constraint Satisfaction Problem (CSP) framework. Clearly define variables, domains, and constraints. Also, write the name of the Airforce hero who led operation recently against India for bonus. Then, find a valid schedule that satisfies all conditions. Show your work in detail.

**CLO 4:** Summarize concepts and approaches in knowledge representation, planning, learning, robotics, and other AI areas.

**Q5:** Before swimming in an unknown river, you want to determine which animals are dangerous. [10]
The following rules and facts are provided:

| Rules | Facts (Assertions) |
| --- | --- |
| P0: If (?x) is a mammal → then (?x) is not a crocodile | A0: Spike is a mammal |
| P1: If (?x) is not a crocodile and (?x) lives underwater → then (?x) is a manatee | A1: Fido is a mammal |
| P2: If (?x) is a mammal and (?x) lives underwater → then (?x) is a hippo | A2: Fido lives underwater |
| P3: If (?x) is a crocodile or (?x) is a hippo → then (?x) is dangerous | A3: Rover is a crocodile |

You may make the following assumptions about forward chaining:
- Apply rule-ordering to resolve conflicts.
- Add new facts to the bottom of the list.
- If a rule matches multiple assertions, process matches top to bottom (e.g., A1 before A2).

Run forward chaining on the rules and assertions provided. Answer the following by showing your work.
1. Which animals (Fido, Spike, Rover) are determined to be dangerous?
2. Which animals (Fido, Spike, Rover) are determined to be safe?

**CLO 4:** Summarize concepts and approaches in knowledge representation, planning, learning, robotics, and other AI areas.

**Q6:** You are provided with customer data from an online store. Each customer is described by two features: Annual Income (in $1000s) and Spending Score (on a scale from 0 to 100). The data for 6 customers is shown below:

| Customer ID | Annual Income | Spending Score |
| --- | --- | --- |
| 1 | 15 | 39 |
| 2 | 16 | 81 |
| 3 | 17 | 6 |
| 4 | 22 | 94 |
| 5 | 23 | 3 |
| 6 | 24 | 72 |

Spring 2025
Department of Computer Science
Page 3 of 4

---

## page_04.jpg (`page_04.jpg`)
_Transcribed by `qwen2.5vl:7b` in 11.9s_

# National University of Computer and Emerging Sciences
**Peshawar Campus**

Apply K-Means Clustering with k = 2 using the following initial centroids: Cluster A (C1): Customer 1 = (15, 39) and Cluster B (C2): Customer 2 = (16, 81)

You are required to:

**a)** Run the K-Means algorithm for three full iterations. In each iteration: (8)
- Assign each customer to the nearest cluster based on current centroids.
- Recalculate the centroid of each cluster.

After the third iteration, list the final clusters and their centroids.

**b)** Briefly state whether further iterations would change the cluster assignments or not. (2)

Note: Use Euclidean distance (d = √((x2 - x1)² + (y2 - y1)²)) for calculations. Show every calculation.

**CLO5:** Program AI applications by implementing the concepts learned in the course.

**Q7:** Consider the following feedforward neural network:

| Input Layer | Hidden Layer | Output Layer |
|-------------|--------------|--------------|
| X1          | a1           | y'           |
| X2          | a2           |              |

Given the following data, determine the updated weights (w1, w2, w3, w4, w5, and w6) after performing one backpropagation step using gradient descent.

**Inputs:** X1 = 0.5 and X2 = 2

**Initial Weights:** w1 = 0.2, w2 = 0.5, w3 = 0.1, w4 = 0.6, w5 = 0.3 and w6 = 0.4

**Hidden Layer Neurons:** a1 = w1 X1 + w2 X2 and a2 = w3 X1 + w4 X2

**Output Layer Neuron:** y' = w5 a1 + w6 a2

**Learning Rate:** α = 0.03

Note: Show every calculation.

The End

Spring 2025
Department of Computer Science
Page 4 of 4
