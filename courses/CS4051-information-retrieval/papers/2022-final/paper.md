# 2022-final

a. Calculate the precision of the system in the top twenty.  
b. Calculate the precision of the system at 25% recall.  
c. Calculate the precision of the system at 33% recall.  

d. Assume that these twenty documents are the complete result set of the system. What is the Average Precision for the query?  

e. What is the largest possible Mean Average Precision that this system could have? Show your calculation.  

f. What is the smallest possible Mean Average Precision that this system could have? Show your calculation.  

6. Consider the following data:  
[5 + 3 + 5 = 13]  

|           | docID | words in document       | in c = China? |
|-----------|-------|-------------------------|---------------|
| training set | 1     | Kyoto Osaka Taiwan      | yes           |
|           | 2     | Japan Kyoto             | yes           |
|           | 3     | Taipei Taiwan           | no            |
|           | 4     | Macao Shanghai Taiwan   | no            |
|           | 5     | London                  | no            |
| test set  | 6     | Taiwan Taiwan Kyoto     | ?             |

a. Train a Naive Bayes classifier on the training dataset (show calculations) and apply the classifier to the test document.  

b. Give the names of at least three features you would use to train a Decision Tree classifier on the dataset given above.  

c. Train a Decision tree classifier on the training dataset given above (show calculations) using the features you listed in part b of this question. Also apply the classifier to the test document.  

7. Answer the following regarding the Word2Vec model:  
[2 + 2 + 3 = 7]  

a. What aspects of the Vector Space Model does the Word2Vec model improve upon?  

b. In the Word2Vec model, what does the dimensions of each vector represent?  

c. Explain how the skip-gram variant of the Word2Vec model work.  

8. Gradient descent is given as:  
[2 + 2 + 3 = 7]  
$$
\theta^{\text{new}} = \theta^{\text{old}} - \alpha \nabla_{\theta} J(\theta)
$$  
Where $J(\theta)$ is the loss function and $\theta$ represents the parameters to be optimized.  

a. What happens when a larger value of $\alpha$ is used?  

b. What happens when a small value of $\alpha$ is used?  

c. What is the difference between gradient descent and stochastic gradient descent in context of the Word2Vec model.  

9. Answer the following regarding web-crawling:  
[5 + 2 = 7]  

a. List the processing steps of crawling.  

b. State how a crawler can be caught in a spider trap. List a strategy to avoid spider traps.  

The End

<!-- page 2 -->

angels:  2: < 36,174,252,651 > ; 4: < 12,22,102,432 > ; 7: < 17 >;  
fools:   2: < 1,17,74,222 > ; 4: < 8,78,108,458 > ; 7: < 3,13,23,193 >;  
fear:    2: < 87,704,722,901 > ; 4: < 13,43,113,433 > ; 7: < 18,328,528 >;  
in:      2: < 3,37,76,444,851 > ; 4: < 10,20,110,470,500 > ; 7: < 5,15,25,195 >;
rush:    2: < 2,66,194,321,702 > ; 4: < 9,69,149,429,569 > ; 7: < 4,14,404 >;
to:      2: < 47,86,234,999 > ; 4: < 14,24,774,944 > ; 7: < 199,319,599,709 >;
tread:   2: < 57,94,333 > ; 4: < 15,35,155 > ; 7: < 20,320 >;  
where:   2: < 67,124,393,1001 > ; 4: < 11,41,101,421,431 > ; 7: < 16,36,736 >;

Which document(s) if any match each of the following queries, where each expression within quotes is a phrase query?

Query 1: “fools rush in”  
Query 2: “fools rush in” AND “angels fear to tread”

3. Consider the following vectors of tf-idf weights of six documents:  
[2 + 2 + 2 + 2 = 8]

|          | Doc1 | Doc2 | Doc3 | Doc4 | Doc5 | Doc6 |
|----------|------|------|------|------|------|------|
| Antony   | 5.25 | 3.18 | 0    | 0    | 0    | 0.35 |
| Brutus   | 1.21 | 6.1  | 0    | 1    | 0    | 0    |
| Caesar   | 8.59 | 2.54 | 0    | 1.51 | 0.25 | 0    |
| Calpurnia| 0    | 1.54 | 0    | 0    | 0    | 0    |
| Cleopatra| 2.85 | 0    | 0    | 0    | 0    | 0    |
| mercy    | 1.51 | 0    | 1.9  | 0.12 | 5.25 | 0.88 |
| worser   | 1.37 | 0    | 0.11 | 4.15 | 0.25 | 1.95 |

a. Calculate the similarity score between Doc2 and Doc6.  

b. Calculate the Jaccard similarity for Doc3 and Doc4.  

c. Calculate the cosine similarity between Doc1 and Doc2.  

d. Is euclidean distance a good measure for calculating similarity between documents in an IR system? You must provide arguments and an example to aid your answer. No formula/calculations required.

4. Consider the following term frequency weights:  
[5]

|          | Doc1 | Doc2 | Doc3 | Doc4 | Doc5 |
|----------|------|------|------|------|------|
| president| 15   | 15   | 15   | 1    | 0    |
| lincoln  | 25   | 1    | 0    | 25   | 25   |

Consider that the term “president” is in 40,000 documents, the term “lincoln” is in 300 documents and the total documents in the collection are 90,000. Additionally the document length is 90% of the average length i.e. dl/avgdl = 0.9. k₁ is set to 1.2 and b = 0.75. Calculate the Retrieval Status Value (RSV) of BM25 given the query “president lincoln” for each of the documents given in the above table.

5. The following list of Rs and Ns represents relevant (R) and non relevant (N) returned documents in a ranked list of 20 documents retrieved in response to a query from a collection of 10,000 documents. The top of the ranked list is on the left of the list. The list shows 6 relevant documents. Assume that there are 8 relevant documents in the collection. [1+1+1+2+3+3 = 11]  
R R N N N   N N R N   R N N N R   N N N N R
