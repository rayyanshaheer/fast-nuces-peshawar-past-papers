# quiz

# NATIONAL UNIVERSITY
## OF COMPUTER & EMERGING SCIENCES
### PESHAWAR CAMPUS

---

**Course:** CS531 Machine Learning  
**Semester:** Spring 2018  
**Time allowed:** 10 mins  
**Examination:** Quiz 01  
**Total marks:** 2  
**Weight:** 2  
**Date:** February, 2018  
**Instructor:** Dr. Nauman  

---

| Q. No.: | 1 | 2 | Sum | Sign |
|---------|---|---|-----|------|
| Scored: |   |   |     |      |
| Total:  | 1 | 1 |     |      |

---

- Attempt all questions on the question sheet.

---

### 1. What output would the following code produce. (Assume all imports etc. are in place.) Write exact answer.

```python
x = [1, 14, 2.0, 0]
x = np.array(x)
x.shape
```

**Output:**

```text
(4,)
```

---

### 2. Can we use the mean squared error loss function for classification? Why?

No, we cannot use the mean squared error loss function for classification. In classification tasks, the target variables are discrete (e.g., 0 or 1 for binary classification), whereas mean squared error is designed for continuous regression problems. Using MSE for classification can lead to poor convergence and suboptimal performance because it does not account for the discrete nature of class labels. Instead, loss functions like cross-entropy are preferred as they are better suited for probabilistic outputs and discrete targets.

---

CS531 Machine Learning (Spring 2018 - Quiz 01)
