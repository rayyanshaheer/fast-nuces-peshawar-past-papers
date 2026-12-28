# 2022-final

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS(CS)  
**Semester:** Spring-2022  
**Time Allowed:** 03 hours  
**Course:** Natural Language Processing  
**Examination:** Final  
**Total Marks:** 93  
**Weightage:** 50  
**Date:** 17th June 2022  
**Instructor Name:** M. Taimoor Khan  

---

**NOTE:** Attempt all questions.

---

## Question 1: The following dataset has three reviews and their labels as Positive or Negative. [10 Marks]

a. Calculate prior probability P(Negative)  

b. Calculate maximum likelihood for P(movie | Positive)

### Dataset_1

| Document                          | Label    |
|-----------------------------------|----------|
| I liked the movie                 | Positive |
| I hated the movie because it was an action movie | Negative |
| Really cool movie                 | Positive |

---

## Question 2: Given the classification results in the following confusion matrix. [10 Marks]

a. Compute the classification accuracy  

b. Compute precision using macro averaging

| Classified as     | Positive | Negative | Correct  |
|-------------------|----------|----------|----------|
|                   | 150      | 10       | Positive |
|                   | 15       | 200      | Negative |

---

## Question 3: Answer the following about topic modeling. [15 Marks]

a. How can we determine suitable number of topics.  

b. What is the stopping criteria for topic modeling  

c. Assume that a scalar value 0.1 is used for alpha. If this value is increased to 100, what will be the effect.

---

## Question 4: Write steps to perform aspect-based sentiment analysis on the following movie reviews. [10 Marks]

### Dataset_2

- I liked the cast of this movie  
- I hated the movie because it was an action movie  
- Really cool locations in the movie

---

## Question 5: Arrange the following dense word vectors in decreasing order of their relevance to the word vector [3, 2, 2]. [10 Marks]

- [1, 2, 3]  
- [4, 1, 1]  
- [3, 2, 3]  

**Note:** You may use any distance measure

<!-- page 2 -->

* Question 6: Structure the following dataset using sequence-based integer encoding, so that it can be provided to recurrent neural network. [10 Marks]

Dataset 3

| Documents | Labels     |
|-----------|------------|
| O D A B C | Negative   |
| B D F O   | Negative   |
| N A N B A | Positive   |
| A B N A   | Positive   |
| O A B A C |            |

Note: Provide sequence-based integer encoding of these documents.

Question 7: The following dataset had three training documents D1 to D3 and a test document D4. For the test document, generate the next word in the sequence using simple interpolation (formula given below). Let $\lambda_1 = 0.4$, $\lambda_2 = 0.3$ and $\lambda_3 = 0.3$. Use add-k smoothing to avoid null probabilities with $k = 2$. [10 Marks]

$$
\hat{P}(w_n | w_{n-2} w_{n-1}) = \lambda_1 P(w_n | w_{n-2} w_{n-1}) + \lambda_2 P(w_n | w_{n-1}) + \lambda_3 P(w_n)
$$

Dataset 4  
D1: a b c d  
D2: a a b d  
D3: a a b c a  
D4: a b c _

Question 8: Briefly answer the following. [18 Marks]  

a. Give an example of paradigmatic word association  

b. What are the possible actions in edit distance algorithms  

c. What are the different types of stopwords (unwanted words) in dataset  

d. Give an example of recursiveness in languages  

e. What is diachronic study of language  

f. Differentiate between syntactic and semantic analysis of language  

--- END ---
