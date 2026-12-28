# 2026-fall

National University of Computer and Emerging Sciences  
Peshawar Campus  

Applied Machine Learning (CS4104)                      Sessional-I Exam  
Date: September 20, 2026                              Total Time (Hrs): 1  
Course Instructor                                     Total Marks: 35  
Mr. shoaib khan                                       Total Questions: 3  

Roll No           Section           Student Signature  


Attempt all the questions.  

CLO #: 2 Implement and fine-tune appropriate supervised (classification, regression) and unsupervised (clustering, association rule mining, dimensionality reduction) algorithms tailored to specific domain constraints.  

Q1: An e-commerce retailer wants to optimize product recommendations on its checkout page using Association Rule Mining. The store tracks 8 customer transactions involving five key items: Laptop (L), Mouse (M), Keyboard (K), Headphones (H), and Webcam (W).  

| Transaction ID | Items Purchased |  
|----------------|-----------------|  
| T1             | {L,M,K}         |  
| T2             | {L,M,H}         |  
| T3             | {L,M,K,W}       |  
| T4             | {M,K,H}         |  
| T5             | {L,M,K,H}       |  
| T6             | {L,H,W}         |  
| T7             | {M,K,W}         |  
| T8             | {L,M,K,H}       |  

a. Assuming a minimum support threshold of minsup = 50% (i.e., minimum count of 4 transactions), identify the set of frequent itemsets $L_1$, $L_2$ and $L_3$. Apply the Apriori pruning property to determine which candidate 3-itemset(s) survive pruning. [12 marks]  

b. For the candidate rule $R_1: \{L, M\} \Rightarrow \{K\}$, calculate its Confidence. [3 marks]  

CLO #: 2  

Q2: A cloud infrastructure team tracks 10 server maintenance logs to train a Decision Tree model predicting whether a server will experience an outage (Target: Outage? ∈ {Yes,No}).  

Fall 2026  
Department of Computer Science

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

| Server ID | CPU Load | Memory Usage (%) | Outage? |
|-----------|----------|------------------|---------|
| S1        | High     | 85               | Yes     |
| S2        | High     | 90               | Yes     |
| S3        | Low      | 40               | No      |
| S4        | Medium   | 75               | Yes     |
| S5        | Low      | 60               | No      |
| S6        | Medium   | 80               | Yes     |
| S7        | High     | 50               | No      |
| S8        | Low      | 95               | Yes     |
| S9        | Medium   | 30               | No      |
| S10       | Low      | 70               | No      |

a. Calculate the parent entropy $H(S)$ of the target variable Outage? [4 marks]  

b. Calculate the expected conditional entropy $H(S \mid \text{CPU Load})$. [6 marks]

---

CLO #: 3 Apply frequent pattern discovery techniques to extract actionable association rules and sequential patterns from transaction and temporal data.

---

**Q3:** An online learning platform tracks student module completions over time to identify common learning pathways. A dataset of sequence database $S_{DB}$ contains 5 student sequences. Each sequence consists of ordered events/elements containing items (courses completed in the same semester):

- Item Set: $I = \{A, B, C, D, E\}$

| Student ID | Sequence (s)             |
|------------|--------------------------|
| S1         | $\langle (A)(B,C)(D) \rangle$ |
| S2         | $\langle (A,B)(C)(D,E) \rangle$ |
| S3         | $\langle (B)(C)(D) \rangle$     |
| S4         | $\langle (A)(C)(D,E) \rangle$   |
| S5         | $\langle (A)(B)(C)(D) \rangle$  |

[10 marks]

a. Determine whether the sequence $s = \langle (A)(C)(D) \rangle$ is a subsequence of each student's sequence ($S_1$ through $S_5$). Calculate its absolute support count $\text{sup}(s)$ and determine if it is frequent under a minimum support threshold of $\text{minsup} = 60\%$ (i.e., minimum count of 3).

b. Consider two frequent 3-sequences:  
$s_1 = \langle (A,B)(C) \rangle$ and $s_2 = \langle (B)(C,D) \rangle$  
Show how $s_1$ and $s_2$ join in the GSP algorithm to generate candidate 4-sequences ($C_4$).

c. If the frequent 3-sequences set $L_3$ contains:  
$L_3 = \{ \langle (A)(B)(C) \rangle, \langle (A)(C,D) \rangle, \langle (B)(C,D) \rangle, \langle (A)(B)(D) \rangle \}$

d. Determine whether $c = \langle (A)(B)(C,D) \rangle$ survives the GSP pruning step. Explain your reasoning.

---

Department of Computer Science

<!-- page 3 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

# Applied Machine Learning (CS4104)  
**Sessional-II Exam**  

Date: October 29, 2026  
Course Instructor: Mr. shoaib khan  

Total Time (Hrs): 1  
Total Marks: 35  
Total Questions: 5  

Roll No          Section          Student Signature  

---

**Attempt all the questions.**  
**CLO #: 1 Implement and apply machine learning algorithms to solve applied problems.**  

---

1. A Decision Tree Regressor is fitted on a dataset with continuous target values. During a node split evaluation, the parent node contains target values [2,4,6,8]. The node is split into two child nodes: Left child $L = [2,4]$ and Right child $R = [6,8]$. What is the reduction in variance (or Mean Squared Error) achieved by this split? [5 marks]  

2. Consider the following Decision Tree:  

[[FIGURE: 320,540,700,730 | Decision Tree diagram with root node "petal length (cm) <= 2.35", entropy = 1.58, samples = 105, value = [34, 32, 39], class = virginica; True branch leads to node with entropy = 0.0, samples = 34, value = [34, 0, 0], class = setosa; False branch leads to node with entropy = 0.993, samples = 71, value = [0, 32, 39], class = virginica]]  

i. Calculate the entropy of training dataset. [5 marks]  
ii. Calculate the entropy at best split point i.e. petal length 2.35. [5 marks]  

---

Fall 2026  
Department of Computer Science

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**CLO #: 2 Analyze the performance and limitations of various ML models.**

3. Given three models with predicted probability vectors for classes A and B:  
   Model 1: ((0.51, 0.49))  
   Model 2: ((0.20, 0.80))  
   Model 3: ((0.70, 0.30))  

   a. Calculate the final predicted class using simple soft voting versus if Model 2 is assigned a weight of 2.0 and the others a weight of 1.0. [5 marks]  

   b. Why does soft voting generally outperform hard voting, and in what specific scenario might hard voting be safer or more reliable? [5 marks]  

---

**CLO #: 3 Develop and optimize ML solutions for real-world datasets and applications.**

4. A dataset contains a single feature $ X = [-100, 2, 4, 6, 12, 1000] $. Calculate the Min-Max normalized values $ X_{\text{minmax}} \in [0,1] $ and Z-Score normalized values $ X_{\text{zscore}} $ for $ X_i = 2 $ and $ X_i = 12 $. Explain mathematically why Min-Max normalization compresses the non-outlier data ([2,12]) into a tiny sub-interval compared to Z-Score normalization. [5 marks]  

5. Suppose we want to compute a 10-Fold Cross-Validation error on 100 training examples. We need to compute error N1 times, and the Cross-Validation error is the average of the errors. To compute each error, we need to build a model with data of size N2 and Validate the model on the data of size N3. What are the appropriate numbers for N1, N2, N3? [5 marks]  

---

Fall 2026  
Department of Computer Science
