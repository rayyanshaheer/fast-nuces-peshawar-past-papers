# final

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** Spring-2021  
**Time Allowed:** 2 hours & 30 Minutes  
**Course:** Natural Language Processing  

**Examination:** Final  
**Total Marks:** 100 **Weightage:** 50  
**Date:** 1st July 2021  
**Instructor Name:** Taimoor Khan  

---

**NOTE:** Attempt all questions.

---

## Question 1: Propose a solution for the following scenario by providing the process in steps that would lead from raw data to a forecasting model. [10 Marks]

An automated system is to be developed using artificial intelligence that would process thousands of resumes and evaluate them based on their relevance to a job description. The resumes that are related must be ranked based on a criteria that includes qualification, experience and other skills. Using a threshold only the top candidates are invited for interview.

---

## Question 2: What are the shortcomings of data driven and linguistics based approaches. Give examples for each from the scenario given in Question 1. [10 Marks]

---

## Question 3: In this course we discussed different types of projects in NLP. Give an example of a project that use a combination of data driven and linguistics based approach. [10 Marks]

---

## Question 4: Language models generally suffer from the following problems. Suggest a solution to each of these problems. [10 Marks]

a) Null probability  
b) Underflow  
c) Disproportionate N-gram probabilities  
d) Out of vocabulary words  

---

## Question 5: The following dataset has four sentences without punctuations. Evaluate paradigmatic association between the words “cricket” and “basketball” using Jaccard’s index. [10 Marks]

He plays cricket on Sunday  
He studies on week days  
He plays basketball and baseball too  
He plays cricket on Saturday evenings  

---

## Question 6: The following dataset has documents with two labels that are Sports and Studies. Predict label for the unseen document (last document) using Naïve bayes classifier. Use binary representation for vectorizing documents. [10 Marks]

| Document | Label |
|----------|-------|
| He plays cricket on Sunday | Sports |
| He studies on week days | Studies |
| He plays basketball and baseball too | Sports |
| He plays cricket on Saturday evenings | Sports |
| He studies mathematics | |

<!-- page 2 -->

Question 7: The following dataset in D[] has word IDs and their respective random topic initialization in Z[]. Assume the hyper-parameters α (alpha) and β (beta) have 0.1 value. Calculate θ (theta) values for the words in the first document. [10 Marks]

Dataset with 4 documents and 3 unique words  
D[0] = {w₀, w₀, w₀}  
D[1] = {w₁, w₁, w₀, w₁, w₁, w₁, w₁, w₁, w₁, w₁}  
D[2] = {w₂, w₂, w₂, w₂, w₂, w₂, w₂, w₂, w₂, w₂}  
D[3] = {w₀, w₀, w₀, w₀, w₀, w₀, w₀, w₀, w₀, w₀, w₁, w₁, w₁, w₁, w₁, w₁, w₁, w₁, w₁, w₁}

Random topic initialization  
Z[0] = {t₀, t₀, t₁}  
Z[1] = {t₁, t₁, t₀, t₁, t₁, t₀, t₀, t₁, t₁, t₀}  
Z[2] = {t₁, t₀, t₁, t₀, t₀, t₀, t₁, t₁, t₀, t₀}  
Z[3] = {t₁, t₀, t₀, t₁, t₁, t₀, t₁, t₁, t₀, t₀, t₁, t₁, t₁, t₀, t₁, t₁, t₀, t₁, t₁, t₁}

Note: w₀, w₁ and w₂ are word IDs and t₀, t₁ are topic IDs. So the dataset has a vocabulary size of 3 and the desired number of topics is two.

Question 8: Consider the following dataset having four review documents on phone. Using a dictionary based approach assume that all the positive words have sentiment score of +1, all the negative words have sentiment score of -1 and all background (subjective) words have sentiment score of 0. [10 Marks]  
a) Evaluate sentiment scores for product level sentiment analysis.  
b) Identify explicit and implicit aspects from the given data.

D1: I like the camera of this phone but it is expensive.  
D2: The phone has smooth sides.  
D3: This phone comes in three different colors. I like it in grey color.  
D4: The phone has slow processor

Question 9: The following table has 6 test documents along with their actual and predicted labels. Draw confusion matrix using the information provided. [10 Marks]

| Document ID | Actual Label | Predicted Label | Document ID | Actual Label | Predicted Label |
|-------------|--------------|-----------------|-------------|--------------|-----------------|
| 1           | A            | A               | 4           | B            | A               |
| 2           | A            | A               | 5           | C            | B               |
| 3           | B            | C               | 6           | C            | B               |

Question 10: Write your code to classify documents using deep neural networks. Assume the libraries Tensorflow, Keras, Numpy, NLTK are accessible and imported. Assume the data is already read from a file into the variables trainX, trainY, testX and testY. TrainX and testX has raw documents as text which are of variable length. trainY and testY have three labels that are CAT, DOG and DUCK. [10 Marks]
