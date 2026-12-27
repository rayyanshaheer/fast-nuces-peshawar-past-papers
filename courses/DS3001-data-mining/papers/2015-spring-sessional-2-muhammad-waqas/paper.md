# legacy-unsorted

Question 3: (2+2+2+2+2 = 10 marks)  
Consider the Following Confusion Matrix:

|                     | Predicted: NO | Predicted: YES |       |
|---------------------|---------------|----------------|-------|
| **Actual: NO**      | TN = 50       | FP = 10        | 60    |
| **Actual: YES**     | FN = 5        | TP = 100       | 105   |
|                     | 55            | 110            | 165   |

Calculate the following considering the above confusion matrix:  

a. Accuracy  

b. Error-Rate  

c. Sensitivity  

d. Specificity  

e. Precision  

Question 4: (20 + 20 = 40 marks)  
Consider the Following ANN Architecture  


![Neural network diagram with inputs A=0.1 and B=0.7, hidden neurons C and D, output neuron E, and weights: A→C=0.1, A→D=0.5, B→C=0.3, B→D=0.2, C→E=0.3, D→E=0.4](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Input A=0.1] -->|0.1| C((C))
    A -->|0.5| D((D))
    B[Input B=0.7] -->|0.3| C
    B -->|0.2| D
    C -->|0.3| E((E))
    D -->|0.4| E
    E --> Output[Output]
```

- Nodes C and D are hidden neurons; E is the output neuron.
- All edges are directed with weights as labeled.
- Inputs A and B have fixed values 0.1 and 0.7 respectively.

</details>


Assume that the neurons have a Sigmoid activation function $ f(x) = \frac{1}{1 + e^{-x}} $  

a. Perform a forward pass on the network.  

b. Perform a reverse pass (training) once (target = 1.0, Learning rate = 1).  

Data Mining  
Scanned by CamScanner

<!-- page 2 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** CS12  
**Semester:** SPRING - 2015  
**Time Allowed:** 1.00 hour  
**Course:** Data Mining  
**Examination:** Sessional - II  
**Total Marks:** 90 Weightage: 15  
**Date:** Saturday April 18, 2015  
**Instructor:** Engr. Muhammad Waqas  

---

**NOTE:** Attempt all questions.

---

## Question 1: (10 marks)

Explain briefly (in few lines) the effect of Training Data, Number of attributes and Number of classes on the overall performance of Classifier.

---

## Question 2: (20 + 10 = 30 marks)

Consider the Following Table:

| S.No | Name           | Body Temperature   | Gives-Birth? | Four-legged? | Hibernates? | Class Label |
|------|----------------|--------------------|--------------|--------------|-------------|-------------|
| 1    | Porcupine      | Warm-blooded       | Yes          | Yes          | Yes         | Yes         |
| 2    | Cat            | Warm-blooded       | Yes          | Yes          | No          | Yes         |
| 3    | Bat            | Warm-blooded       | Yes          | No           | Yes         | No          |
| 4    | Whale          | Warm-blooded       | Yes          | No           | No          | No          |
| 5    | Salamander     | Cold-blooded       | No           | Yes          | Yes         | No          |
| 6    | Komodo dragon  | Cold-blooded       | No           | Yes          | No          | Yes         |
| 7    | Python         | Cold-blooded       | No           | No           | Yes         | No          |
| 8    | Salmon         | Cold-blooded       | No           | No           | No          | No          |
| 9    | Eagle          | Warm-blooded       | No           | No           | No          | No          |
| 10   | Guppy          | Cold-blooded       | Yes          | No           | No          | Yes         |

---

### a. Construct a Decision tree for the Above Table. If the Gain (Body Temperature) = 0.00, Gain (Gives_Birth?) = 0.12, Gain (Four-Legged?) = 0.26 and Gain (Hibernate?) = 0.05.

### b. Based on the tree Constructed in part (a), classify the following 2 tuples.

| S.No | Name         | Body Temperature   | Gives-Birth? | Four-legged? | Hibernates? | Class Label |
|------|--------------|--------------------|--------------|--------------|-------------|-------------|
| 11   | Dolphin      | Warm-blooded       | Yes          | No           | No          | ???         |
| 12   | Gila monster | Cold-blooded       | No           | Yes          | Yes         | ???         |

---

Data Mining  

Scanned by CamScanner

<!-- page 3 -->

Question 6: In decision tree classifier the training data is separated by branching on attribute values. [10 Marks]  
a) What are the possible stopping conditions for branching  
b) How decision tree classifier deals with outliers  

Question 7: In clustering algorithms [10 Marks]  
a) How “knee finding” or “elbow finding” helps to find the optimum number of clusters  
b) In order to reduce the number of clusters, how do we merge clusters  

Question 8: While applying data mining algorithms to text [10 Marks]  
a) In Vector Space Model (VSM) a document is represented as a vector having specific values for each word in the vocabulary. What are the possible schemes to calculate this value i.e. the contribution of a word in a document  
b) Why sublinear transformation for term frequency is preferred for VSM presentation  

Question 9: Syntagmatic relationships can be evaluated using conditional entropy. If the conditional entropy of H(meat | cat) = 0.5 and the entropy of H(meat) = 0.8 [10 Marks]  
a) What would be the Mutual Information I(meat; cat)  
b) Can syntagmatic associations help to find paradigmatically associated words  

Data Warehousing and Data Mining
