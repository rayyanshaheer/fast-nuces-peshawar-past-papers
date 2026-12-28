# sessional-2

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:**  

**Program:** BS (CS)  
**Semester:** Fall 2017  
**Time Allowed:** 1:00 hour  
**Course:** Data Mining  

**Examination:** Sessional-II  
**Total Marks:** 45 Weightage: 15%  
**Date:** 28 October, 2017  
**Instructor:** Shoaib M. Khan  

---

**NOTE:** Attempt all questions.

---

## 1 Decision Tree Classifier [4+4+4+4+4+4]  
**24 marks**

Based on the food journal of a person with allergies, your task is to construct a decision tree that allows the patient to predict if a certain combination of foods will be fine, or will make him sick. The patient knows that three types of food are involved, but cannot determine which combinations of the three cause problems. The patient has collected the following information:

| Apple | Beans | Carrots | Outcome |
|-------|-------|---------|---------|
| No    | Yes   | No      | Sick    |
| No    | Yes   | Yes     | Sick    |
| No    | Yes   | No      | Sick    |
| Yes   | Yes   | Yes     | Sick    |
| Yes   | Yes   | No      | Fine    |
| No    | No    | Yes     | Fine    |
| Yes   | No    | No      | Fine    |
| No    | No    | Yes     | Fine    |

*Note: This is an artificial example and does not have any medical validity. Please do not use it for actual allergies!*

a. Which of the attributes is the best choice to start? Why?

b. Use the attribute identified as the best starting selection, and construct the decision tree based on the above sample set. Please order the tree by putting the positive branches (“Yes” cases) on the left, and the negative ones on the right.

c. Using a different attribute, construct an alternative decision tree from the same sample set. Select the first attribute in alphabetical order that is different from the one you chose in the previous question. So, if you selected “Apple” above, use “Bean” now, and if you selected “Bean” or “Carrot”, use “Apple” now. Please order the tree again by putting the positive branches (“Yes” cases) on the left, and the negative ones on the right.

d. The patient is planning to have the foods listed below in the next two days. Based on your decision trees, what is the predicted outcome? What is your explanation for the prediction?

- **First Tree, starting with attribute** ________

| Apple | Beans | Carrots | Outcome |
|-------|-------|---------|---------|
| Yes   | No    | Yes     |         |
| No    | No    | No      |         |

- **Second Tree, starting with attribute** ________

| Apple | Beans | Carrots | Outcome |
|-------|-------|---------|---------|
| Yes   | No    | Yes     |         |
| No    | No    | No      |         |

e. If you were the allergy patient, would you be confident enough to make decisions according to the trees? If so, which one would you prefer? Explain your answer!

f. Suppose that the patient misunderstood the directions for collecting the sample data, and only recorded those combinations that led to an allergic reaction. Would it still be possible to construct a useful decision tree? Explain your answer!

---

DM

<!-- page 2 -->

| 2 | Pre-Processing<br>Why do we smooth data and how? Explain with the help of example. | 5<br>marks |

| 3 | KNN<br>In the following questions you will consider a $k$-nearest neighbor classifier using Euclidean distance metric on a binary classification task. We assign the class of the test point to be the class of the majority of the $k$ nearest neighbors. Note that a point can be its own neighbor.<br><br>
![scatter plot with x-axis 0-10, y-axis 0-10, points at (2,4) *, (4,4) +, (4,2) *, (6,4) *, (6,2) +, (4,6) *](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

3. For digital logic circuits, plots, or curves:
   - Output an exact gate/input/output wiring list or axis labels and key plotted coordinates.

**Axis Labels:**
- X-axis: 0 to 10, labeled at 0, 2, 4, 6, 8, 10
- Y-axis: 0 to 10, labeled at 0, 2, 4, 6, 8, 10

**Plotted Points:**
- (2, 4) — symbol: `*`
- (4, 4) — symbol: `+`
- (4, 2) — symbol: `*`
- (6, 4) — symbol: `*`
- (6, 2) — symbol: `+`
- (4, 6) — symbol: `*`

All points are plotted within the 10x10 grid.

</details>
<br><br>a. How would the point (8, 1) be classified using 2-nn? | 6<br>marks |

| 4 | Sequential Pattern Mining<br>Consider the following frequent 3-sequences:<br>$<\{1,2,3\}>, <\{1,2\}\{3\}>, <\{1\}\{2,3\}>, <\{1,2\}\{4\}>, <\{1,3\}\{4\}>, <\{1,2,4\}>, <\{2,3\}\{3\}>, <\{2,3\}\{4\}>, <\{2\}\{3\}\{3\}>, \text{ and } <\{2\}\{3\}\{4\}>.$<br><br>a. List all the candidate 4-sequences produced by the candidate generation step of the Generalized Sequential Patterns (GSP) algorithm.<br>b. List all the candidate 4-sequences pruned during the candidate pruning step of the GSP algorithm (assuming no timing constraints). | 10<br>marks |

DM
