# sessional-1

National University  
of Computer & Emerging Sciences Peshawar Campus  

---

5. The learning rate parameter dictates the step size in our minimization algorithm. Describe what happens if we set it to too large or too small a value.

6. What changes need to be made to the linear regression algorithm in order to convert it into a logistic regression one?

7. The cost function for logistic regression is given by the following equation:  
$$  
J(\theta) = -\frac{1}{m} \left[ \sum_{i=1}^{m} y^{(i)} \log h_\theta(x^{(i)}) + (1 - y^{(i)}) \log(1 - h_\theta(x^{(i)})) \right]
$$  
Explain how this computes the correct costs for all possible values of $y$.

---

CS531 Machine Learning (Fall 2015 - Sessional - I)

<!-- page 2 -->

**Name:** Rahila  
**Program:** CS  
**Semester:** Fall 2015  
**Time allowed:** 60 mins  
**Course:** CS531 Machine Learning  
**Examination:** Sessional - I  
**Total marks:** 16  
**Weight:** 10  
**Date:** September, 2015  
**Instructor:** Dr. Nauman  

| Q. No.: | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | Sum | Sign |
|---------|---|---|---|---|---|---|---|---|---|-----|------|
| Scored: | 1.5 | 3 | 0 | 2 | 1.5 | 1 | 1 | 2 | .75 | 12.75 | ✓ |
| Total:  | 2 | 3 | 1 | 2 | 2 | 2 | 2 | 2 | 1 |     |      |

---

- Attempt all questions on the question sheet.
- Answer the questions as concisely as possible. Please keep your text within the provided space.
- Think about the question before answering. You have a lot of time to solve the paper but every question would require time to see what the examiner wants. Do not rush.
- Have fun and enjoy the paper!

---

1. Explain the relationship between training samples, test samples and the hypothesis of a machine learning problem with the help of a block diagram.


![Block diagram showing "Training Sample" → "Algorithm" → "h" → "y", with handwritten labels "h: θ₀ + θ₁x" and "test" below, and "h: hypothesis" above the output box](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Training Sample] --> B[Algorithm]
    B --> C[h]
    C --> D[y]
    E[h: θ₀ + θ₁x] 
    F[test]
    G[h: hypothesis]
```

- The diagram shows a flow from "Training Sample" through an "Algorithm" to produce a hypothesis `h`, which maps input `x` to output `y`.
- The hypothesis `h` is explicitly defined as `h: θ₀ + θ₁x`, indicating a linear model.
- The term "test" is placed near the output, suggesting evaluation on a test set.
- The label "h: hypothesis" is written above the output box, clarifying the role of `h`.

</details>


---

CS531 Machine Learning (Fall 2015 - Sessional - I)

<!-- page 3 -->

National University  
Science Peshawar Campus  

---

2. In the gradient descent algorithm, we say that we reach the 'best value for the model parameter' by following the gradient. Explain how this is achieved with the help of a plot for a cost function with a single feature.


![Plot of a cost function with a single feature, showing a U-shaped curve with labeled points A and B, and annotations "slope" and "slope(ve)" indicating negative and positive slopes respectively. Below the plot, a box contains the expression "h_θ(x) = θ₀ + θ₁x"](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Cost Function Plot] --> B[Parabola-shaped curve]
    B --> C[Point A: Left side, labeled "slope -ve"]
    B --> D[Point B: Right side, labeled "slope(ve)"]
    B --> E[Minimum point at bottom center]
    B --> F[Horizontal axis labeled with tick marks]
    B --> G[Vertical axis labeled with tick marks, "50" visible]
    B --> H[Box below: h_θ(x) = θ₀ + θ₁x]
```

- The plot shows a U-shaped (parabolic) cost function with a minimum point.
- Point A is on the left ascending side with negative slope; Point B is on the right ascending side with positive slope.
- The x-axis and y-axis are marked with ticks, and the y-axis has a visible label "50".
- Below the plot, a boxed expression reads: `h_θ(x) = θ₀ + θ₁x`.

</details>


---

3. How do we know that the mean-squared error loss function will always lead to a global optimum for model parameters and not a local one?

Because the mean-squared error loss function is convex. A convex function has only one minimum, which is the global minimum, and no local minima. Therefore, gradient descent will converge to the global optimum.

---

4. Briefly explain one method using which we can use the linear regression algorithm to fit a non-linear hypothesis (such as a quadratic one).

We can use feature engineering by transforming the input features. For example, to fit a quadratic hypothesis, we can create a new feature z = x² and then apply linear regression on the transformed features. The model becomes h_θ(x) = θ₀ + θ₁x + θ₂x², which is linear in the parameters θ₀, θ₁, θ₂, even though it is non-linear in the input x.


![A table with columns labeled x, x², and y, containing sample data points: x=1, x²=1, y=1; x=2, x²=4, y=2; x=3, x²=9, y=3; x=4, x²=16, y=4. Below the table, an equation is written: θ₀ + θ₁z₁ + θ₂z₂, with a note indicating z = x².](assets/fig_p03_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

| x | x² | y |
|---|----|---|
| 1 | 1  | 1 |
| 2 | 4  | 2 |
| 3 | 9  | 3 |
| 4 | 16 | 4 |

Note: Below the table, the equation `θ₀ + θ₁x + θ₂z` is written, with a note `z = x²`.

</details>


---

CS531 Machine Learning (Fall 2015 - Sessional - I)

<!-- page 4 -->

**Name:** [REDACTED]  
**Semester:** Spring 2018  
**Time allowed:** 60 mins  
**Course:** CS531 Machine Learning  
**Examination:** Sessional - I  
**Total marks:** 20  
**Weight:** 10  
**Date:** February, 2018  
**Instructor:** Dr. Nauman  

| Q. No.: | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Sum | Sign |
|---------|---|---|---|---|---|---|---|---|-----|------|
| Scored: | 2 | 1 | 3 | 2 | 3 | 2 | 2 | 3 | 18  | N    |
| Total:  | 2 | 3 | 3 | 2 | 3 | 2 | 2 | 3 |     |      |

---

- Attempt all questions on the question sheet.
- Answer the questions as concisely as possible. Please keep your text within the provided space.
- Think about the question before answering. You have a lot of time to solve the paper but every question would require time to see what the examiner wants. Do not rush.
- Have fun and enjoy the paper!

---

1. What is the difference between a tensor, matrix and vector?  
   An aspect of computer science simply a vector is 1 dimensional array, Matrix is 2D, and tensor is 3D or more. Vector shape is like either its column will be one or row. They both can't be more than 1 at a time. More than 1 vector combine to form matrix and more than 1 matrix form the tensor.  
   

2. Deploying machine learning systems that make predictions for the end users requires extremely powerful, high performance computing machines. Do you agree? Justify your answer based on the machine learning pipeline.  
   Actually it depends on the size of dataset. But if we are talking about the real world ML problems then yes I agree, But the way of doing/solving also matters. Still a GPU will compute a dataset of let say (200 million) points a lot faster than normal machine.

CS531 Machine Learning (Spring 2018 - Sessional - I)

<!-- page 5 -->

6. Why is the learning rate $\alpha$ called a hyper-parameter and not simply a parameter of the model?

7. If vectorized code also uses the age-old concepts of iterations and branching, why is it recommended that we use it instead of rolling out our own implementations of, say, matrix multiplication?

8. Consider the following toy dataset:

| Company portfolio | Branches | Net Revenue (millions) |
|-------------------|----------|------------------------|
| $1.09 \times 10^6$ | 5        | 800                    |
| $2.41 \times 10^6$ | 1        | 90                     |
| $1.87 \times 10^5$ | 7        | 900                    |

Explain what issue we might have if we try to perform linear regression on this dataset (due to the difference in ranges of the features). How would we solve this issue?

CS531 Machine Learning (Spring 2018 - Sessional - I)

<!-- page 6 -->

3. Why does following the gradient of the loss function to modify the model parameters improve the hypothesis function?

4. What is the rationale behind using the mean squared error function instead of the more simplistic absolute value function?

5. Explain how we can remove the assumption of 'linear relationship between inputs and outputs' from our Linear Regression algorithm?

S531 Machine Learning (Spring 2018 - Sessional - I)
