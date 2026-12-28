# 2022-sessional-2

# National University of Computer & Emerging Sciences

---

**Program:** BS (CS)  
**Semester:** Spring 2022  
**Time Allowed:** 1 hour  
**Course:** CS4051 - Information Retrieval  

**Examination:** Sessional-II  
**Marks:** 25, Weightage: 15  
**Date:** 10-05-2022  
**Instructor:** Waqas Ali  

---

**NOTE:** Attempt all questions.

---

## 1. This problem deals with the vector space model (using tf-idf weights). Consider the following documents: [3+3+2]

| Doc1 | Information Retrieval Systems |
|------|-------------------------------|
| Doc2 | Information Storage           |
| Doc3 | Digital Speech Synthesis Systems |
| Doc4 | Speech Filtering, Speech Retrieval |

a. Construct the tf-idf vector for the given documents.

b. Rank all the documents in the collection for the query “Speech Systems”.

c. Compute the cosine similarities between (i) docs 1 and 2 (ii) docs 3 and 4.

---

## 2. Answer the following for the probabilistic information retrieval

a. In the binary independence model, the odds of the probability of relevance is given as: [3+2+1]

$$
O(R|q, \vec{x}) = \frac{p(R=1|q)}{p(R=0|q)} \times \prod_{x_i=q_i=1} \frac{p_i(1-r_i)}{r_i(1-p_i)} \times \prod_{q_i=1} \frac{1-p_i}{1-r_i}
\quad \text{(1)}
$$

where $x$ is the binary term incidence vector representing the document $d$, $q$ is the query, $R$ is the relevance of the query with the document $d$. Also $p_i = p(x_i=1|R=1,q)$ and $r_i = p(x_i=1|R=0,q)$, where each $x_i$ represents a term, $x_i=1$ means the term exists and $x_i=0$ means the term does not exist.

State why $\frac{p(R=1|q)}{p(R=0|q)}$ and $\prod_{q_i=1} \frac{1-p_i}{1-r_i}$ are considered as constants in equation (1) and the only quantity to be estimated for rankings is $\prod_{x_i=q_i=1} \frac{p_i(1-r_i)}{r_i(1-p_i)}$. You may use an example to aid your argument.

b. What is the significance of relevance feedback in probabilistic information retrieval.

c. Why is length normalization important (it is performed in BM25).

---

## 3. Answer the following regarding evaluation measures for information retrieval: [3+1+3]

a. Calculate the recall (at each stage) and mean average precision for the following two queries:

**Query 1** There are four relevant documents for this query. Ranking for this query is as follows:

<!-- page 2 -->

| R = 1 | R = 0 | R = 0 | R = 1 | R = 1 | R = 0 | R = 0 | R = 1 |
|-------|-------|-------|-------|-------|-------|-------|-------|
| R = 1 | R = 0 | R = 1 | R = 1 | R = 1 | R = 0 | R = 1 | R = 1 |

**Query 2** There are six relevant documents for this query. Ranking for this query is as follows:

Note: R = 1 means relevant and R = 0 means non-relevant

b. Why is the normalized discounted cumulative gain considered a better measure for evaluating web search as compared to mean average precision?

c. Consider there are five documents judged on 0 - 3 relevance scale (3 being the most relevant and 0 being non-relevant). Relevance of each document is given below in the format doc:relevance:  
d1: 2, d2: 3, d3: 2, d4: 1, d5: 1  

Calculate the normalized discounted cumulative gain for the following two ranking functions:

| Ranking function | Ranking function |
|------------------|------------------|
| Document order   | Rank             | Document order | Rank |
| d4               | 1                | d3             | 2    |
| d2               | 3                | d1             | 2    |
| d1               | 2                | d5             | 1    |
| d5               | 1                | d2             | 3    |
| d3               | 2                | d4             | 1    |

4. Consider that the following dataset which contains news and their categories is used to train the naive bayes classifier:

| News | Category |
|------|----------|
| Today is a sunny day | Weather |
| Pakistan will play a match against Australia today | Sports |
| It might rain tomorrow | Weather |
| If it rains the match will be delayed | Sports |
| When it rains, there is usually a lot of water | Weather |
| If Chile took their chances, they would have won | Sports |

Using the naive bayes method, determine whether the following news belongs to the “Weather” or the “Sports” category (show every calculation that is required):  
“**There is little chance of rain today, the match may start on time**”

Note: The words in bold are stop words. Consider stemming is performed (e.g. chances = chance, delay = delayed etc).

The End
