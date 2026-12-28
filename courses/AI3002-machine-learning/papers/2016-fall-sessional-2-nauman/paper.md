# sessional-2

**Name:**  
**Program:**  
**Semester:** Fall 2016  
**Time allowed:** 60 mins  
**Course:** CS531 Machine Learning  
**Examination:** Sessional - II  
**Total marks:** 15  
**Weight:** 10  
**Date:** October, 2016  
**Instructor:** Dr. Nauman  

| Q. No.: | 1 | 2 | 3 | 4 | 5 | 6 | Sum | Sign |
|---------|---|---|---|---|---|---|-----|------|
| Scored: | 2 | 0 | 3 | 2 | 4 | 1 | 11.5 | NC |
| Total:  | 2 | 4 | 3 | 2 | 4 | 1 |     |      |

---

- Attempt all questions on the question sheet.
- Answer the questions as concisely as possible. Please keep your text within the provided space.
- Think about the question before answering. You have a lot of time to solve the paper but every question would require time to see what the examiner wants. Do not rush.
- Have fun and enjoy the paper!

---

**1.** Explain how the softmax function enables us to easily convert a regular classification problem to the multi-class classification problem.



---

CS531 Machine Learning (Fall 2016 - Sessional - II)

<!-- page 2 -->

2. In a linear regression scenario, the value of the regularization hyperparameter is set to 200. This leads to a test error of 29%. As we decrease the value to 100, the test error decreases to 14%. Do you think that, at the value of 200, the resulting hypothesis is overfitting or underfitting the data? Give a brief reason for your answer.

- Overfitting / underfitting
- As value increases, so does overfit
- A increase → complexity decrease (overfit)
- A decrease → complexity increase (underfit)
- So, test error decreases (underfitting)


![Graph showing training and test error curves for underfitting, overfitting, and just right scenarios with labels: underfitting (high bias), overfitting (high variance), test error, training error, and x-axis labeled 'λ'](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    subgraph Underfitting [Underfitting (High Bias)]
        A[Training Error] -->|High| B[Test Error]
        A -->|High| C[High Bias]
    end

    subgraph Overfitting [Overfitting (High Variance)]
        D[Training Error] -->|Low| E[Test Error]
        E -->|High| F[High Variance]
    end

    subgraph Just Right [Just Right]
        G[Training Error] -->|Low| H[Test Error]
        H -->|Low| I[Optimal Generalization]
    end

    A --> J[λ (Regularization Parameter)]
    D --> J
    G --> J

    style J fill:#f9f,stroke:#333,stroke-width:2px
```

- The diagram illustrates three scenarios: underfitting (high bias), overfitting (high variance), and optimal fit ("just right") as a function of λ (regularization parameter).
- Training error is shown to decrease with increasing model complexity (decreasing λ), while test error initially decreases then increases due to overfitting.
- The "just right" point represents the minimum test error, balancing bias and variance.
- The x-axis is labeled 'λ', and the y-axis is labeled 'y' (representing error).

</details>


3. Explain the difference between overfitting and underfitting in terms of training and test error rates.

- Easy to remove training error, hard to remove test error.
- Basically test error shows the learning.
- If difference between test error and training error is high, so high variance occurs which is (overfitting).

CS531 Machine Learning (Fall 2016 - Sessional - II)

<!-- page 3 -->

4. Write a tensor $x \in \mathbb{R}^{2 \times 3 \times 2}$. Then write down the result of unrolling it. Afterwards, reshape it to $y \in \mathbb{R}^{2 \times 2 \times 2}$.

[[FIGURE: 130,235,850,455 | Handwritten tensor x with 2x3x2 dimensions: first 2x3 matrix is [[1,2,3],[4,5,6]], second 2x3 matrix is [[7,8,9],[10,11,12]]. Unrolled as 1D vector: [1,2,3,4,5,6,7,8,9,10,11,12]. Reshaped to 2x2x2: first 2x2 matrix [[1,2],[3,4]], second 2x2 matrix [[5,6],[7,8]]. Handwritten note: "Clock end 2nd. this is correct here."]]

5. In the modular architecture for neural networks, each layer can be thought of as a single component that has a backward pass and a forward pass. Explain each of these briefly.


![Handwritten diagram of a neural network with 3 layers: 3 input nodes, 4 hidden nodes, 3 output nodes. Arrows show forward pass from left to right. Backward pass arrows show error propagation from right to left. Handwritten text: "Forward pass: output of layer 1 nodes are input to layer 2 nodes. Backward pass: update while error occurs. Update nodes."](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    subgraph Layer1 [Layer 1]
        A1
        A2
        A3
        A4
    end

    subgraph Layer2 [Layer 2]
        B1
        B2
        B3
        B4
    end

    subgraph Layer3 [Layer 3]
        C1
        C2
        C3
    end

    A1 --> B1
    A1 --> B2
    A1 --> B3
    A1 --> B4
    A2 --> B1
    A2 --> B2
    A2 --> B3
    A2 --> B4
    A3 --> B1
    A3 --> B2
    A3 --> B3
    A3 --> B4
    A4 --> B1
    A4 --> B2
    A4 --> B3
    A4 --> B4

    B1 --> C1
    B1 --> C2
    B1 --> C3
    B2 --> C1
    B2 --> C2
    B2 --> C3
    B3 --> C1
    B3 --> C2
    B3 --> C3
    B4 --> C1
    B4 --> C2
    B4 --> C3

    style Layer1 fill:#f9f,stroke:#333,stroke-width:2px
    style Layer2 fill:#f9f,stroke:#333,stroke-width:2px
    style Layer3 fill:#f9f,stroke:#333,stroke-width:2px

    %% Forward pass arrows (left to right)
    A1 -->|Forward Pass| B1
    B1 -->|Forward Pass| C1

    %% Backward pass arrows (right to left)
    C1 -->|Backward Pass| B1
    B1 -->|Backward Pass| A1

    %% Annotations
    note right of Layer3: Forward pass: output of layer 1 nodes are input to layer 2 nodes
    note left of Layer1: Backward pass: update while error occurs
    note right of Layer3: Update nodes
```

- The diagram shows a 3-layer feedforward neural network with 4 nodes in layer 1, 4 in layer 2, and 3 in layer 3.
- All nodes in each layer are fully connected to the next layer.
- Forward pass is indicated by arrows from left to right; backward pass (error propagation) is shown with arrows from right to left.
- Handwritten annotations are preserved as notes in the diagram for context.

</details>


Forward Pass: output of previous layer are input to current layer nodes.

Backward: if Error occurs as result, so Back Propagation occurs. So each layer nodes update its own $\Theta$ (Theta) and pass back to other layer.

CS531 Machine Learning (Fall 2016 - Sessional - II)

<!-- page 4 -->

6. Bonus question: List three state-of-the-art tools for implementing neural networks in a modern general purpose language using modular architecture.
