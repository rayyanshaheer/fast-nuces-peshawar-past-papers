# legacy-unsorted

NATIONAL UNIVERSITY  
OF COMPUTER & EMERGING SCIENCES  
PESHAWAR CAMPUS  

---

**Name:** Sherish Iqbal  
**Program:** Machine Learning (CS)  
**Semester:** Fall 2016  
**Time allowed:** 60 mins  
**Course:** CS531 Machine Learning  

**Examination:** Sessional - I  
**Total marks:** 20  
**Weight:** 10  
**Date:** September, 2016  
**Instructor:** Dr. Nauman  

---

| Q. No. | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Sum | Sign |
|--------|---|---|---|---|---|---|---|-----|------|
| Scored | 0 | 1 | 0 | 2 | 0 | 0 | 0 | 04  |      |
| Total: | 3 | 4 | 3 | 4 | 4 | 2 | 1 |     |      |

---

- Attempt all questions on the question sheet.
- Answer the questions as concisely as possible. Please keep your text within the provided space.
- Think about the question before answering. You have a lot of time to solve the paper but every question would require time to see what the examiner wants. Do not rush.
- Have fun and enjoy the paper!

---

1. Explain the relationship between fitting a model’s parameters and arriving at the best hypothesis.

[[FIGURE: 120,405,850,575 | Handwritten diagram showing linear function y = a + bx, hypothesis h_θ(x) = θ₀ + θ₁x, vector θ = [θ₀, θ₁, ..., θₙ], vector X = [x₀, x₁, ..., xₙ], and explanation of θ₀ and x₀]]

- θ₀ is introduced because in θ we have θ₀, so x₀ is introduced to make the equation balance (x₀ = 1).
- In hypothesis equation θ₀ + θ₁x₁, the θ₀ is introduced basically if we don't have any feature so θ₀ value will be the answer.

---

CS531 Machine Learning (Fall 2016 - Sessional - I)

<!-- page 2 -->

2. How does the energy landscape of a model let us measure how well we are doing on a particular problem?


![Contour plot diagram with concentric circles, labeled axes x and y, and annotations including "slope=0 where min Error", "θ₁ needs to go down or decrease and θ₀ increase to move left towards right direction to reach the point where slope=0/OR near to it/hit target", and "θ₀ = Δθ₀ - η |slope|"](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Contour plot] --> B[Concentric circles centered at origin]
    A --> C[Labelled axes: x (horizontal), y (vertical)]
    A --> D[Point marked with star near outer contour]
    A --> E[Arrow from star pointing down and right]
    A --> F[Text: "slope=0 where min Error"]
    A --> G[Text: "θ₁ needs to go down or decrease and θ₀ increase to move left towards right direction to reach the point where slope=0/OR near to it/hit target."]
    A --> H[Text: "θ₀ = Δθ₀ - η |slope|"]
```

- The diagram shows a contour plot with concentric circles representing levels of error, with the center being the minimum error point.
- An arrow indicates the direction of movement from a current point (star) toward the minimum, decreasing θ₁ and increasing θ₀.
- The update rule for θ₀ is written as θ₀ = Δθ₀ - η |slope|, suggesting gradient descent with a learning rate η.

</details>


The energy landscape, often visualized as a contour plot, represents the loss function's value across different parameter combinations (e.g., θ₀ and θ₁). The goal of optimization is to reach the point where the loss is minimized (typically at the center of the concentric circles, where slope = 0). The contour plot helps visualize the direction and magnitude of gradient descent steps. The learning rate η controls the step size: if η is too large, the function may diverge; if too small, convergence is slow. Since the machine cannot autonomously adjust η, human intervention is required to set an appropriate value.

3. Give three reasons why Mean Squared Error is a good first choice for a loss function in linear regression.

- The MSE loss function is convex, ensuring a single global minimum.
- The gradient (slope) of the loss function with respect to parameters is always well-defined and smooth, facilitating efficient optimization via gradient descent.
- The MSE penalizes larger errors more heavily, which helps in achieving better fit for most data points.

C5531 Machine Learning (Fall 2016 - Sessional - I)

<!-- page 3 -->

4. Linear regression does not necessarily have to model a linear relationship between the inputs and outputs. Explain why this is the case.

5. Consider the following situation: you are training a model for fitting a linear regression problem. The gradient at each updation step of gradient descent is a very large value. However, on each iteration, the loss value is only decreasing at a very small rate. What can you do to fix this issue?

6. In an image recognition problem (where all images are in gray scale), is it necessary to apply feature scaling? Why (or why not)?

7. Bonus question: List the names of two advanced optimization algorithms commonly in use today.

CS531 Machine Learning (Fall 2016 - Sessional - I)
