# sessional-1

# National University
of Computer & Emerging Sciences Peshawar Campus

Program: BS (CS)  
Semester: Spring-2022  
Time Allowed: 01 hour  
Course: Natural Language Processing  

Examination: Sessional-I  
Total Marks: 15 Weightage: 15  
Date: 16th March 2022  
Instructor Name: M. Taimoor Khan  

---

**NOTE:** Attempt all questions.

---

## Question 1: Write examples to elaborate duality and recursiveness of a natural language. [3 Marks]

## Question 2: Assume a bi-gram model is trained on a dataset that has produced the following probability scores for the given sequence of tokens. Calculate perplexity for this bi-gram model. [3 Marks]

**Text sequence:** The opportunity is still there  
**Bigram scores:**  
The opportunity: 0.25  
opportunity is: 0.4  
is still: 0.7  
still there: 0.1  

## Question 3: Represent the following dataset using frequency representation as a bag-of-words approach. Assume the characters in capital as unique tokens. [4 Marks]

**Dataset**  
d1: A A E C C E  
d2: B B E D D  
d3: D B  
d4: B B C  
d5: A C E E  

## Question 4: Use the above dataset in Question 3, to evaluate the paradigmatic association between the tokens A and B. Use the general window of size 3 with Jaccard’s index. [5 Marks]

---

... END ...

<!-- page 2 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** Spring-2020  
**Time Allowed:** 01 hour  
**Course:** Natural Language Processing  

**Examination:** Sessional-I  
**Total Marks:** 26  
**Weightage:** 10  
**Date:** 26th Feb 2020  
**Instructor Name:** Dr. Taimoor Khan  

---

**NOTE:** Attempt all questions.

---

## Question 1: What functions are performed by natural language. [5 Marks]

## Question 2: Evaluate the following: [6 Marks]  
a) In regular expression `r's/([0-9]+)/'` what does `\1` would refer to  
b) Calculate Levenshtein Distance between the words 'book' and 'ball'.  
c) According to Porter Stemmer rule  
    (m>0) EED -> EE  
    Find output of the terms 'speed' and 'indeed'

## Question 3: Find trigram score for 'I am Sam' using the following dataset. Use laplace smoothing to avoid zero. [5 Marks]  
<s> I am Sam </s>  
<s> Sam I am </s>  
<s> I do not like green eggs and beef </s>

## Question 4: Write code to convert corpus into TF-IDF representation and train a k-Nearest Neighbors classifier on it, keeping the value of k = 3. [10 Marks]  
Assume that the dataset is read into the variable corpus as list of strings i.e., corpus = ['...', '...', '...']  

**Help:**  
Class: TfidfVectorizer  
    fit_transform(unstructured data)  
Class: KNeighborsClassifier  
    fit(structured input, labels)
