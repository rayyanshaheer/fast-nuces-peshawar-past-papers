# 2020-final

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** Spring-2020  
**Time Allowed:** 03 hour  
**Course:** Natural Language Processing  
**Examination:** Final  
**Total Marks:** 85 **Weightage:** 50  
**Date:** 26<sup>th</sup> June 2020  
**Instructor Name:** Dr. Taimoor Khan  

---

**NOTE:** Attempt all questions.

**Note:** Preprocessing to normalize the dataset is not required unless explicitly asked in a question.

---

## Question 1: Answer the following briefly. [6 x 5 = 30 Marks]

a) What specific challenges would you expect in case you have to apply the techniques studied in the course to your regional language?

b) What is meant by Bag-of-Words Approach? Explain with example.

c) What is the advantage of using BM25 over capped frequency representation.

d) Calculate edit distance between your first and last name, using simple distance measure.

e) What does the matrices *theta* and *phi* hold, to represent state of the model for any given iteration in topic models.

f) Differentiate between instance and model based classifiers.

---

## Question 2: Pick a sentence from the following dataset based on the last digit of your registration number. Calculate the following for the chosen sentence. [5+5 = 10 Marks]

a) Bigram and trigram scores for first 2 words in the sentence.

b) Most frequent trigram at character level (considering each character as a unique token).

### Dataset 1:

0. Language is the development, acquisition, maintenance and use of complex systems of communication.

1. The prehistoric languages could only communicate the observations i.e., having physical existence in time and space Over a period of time.

2. The delicacy of languages allowed to have abstract concepts and theories.

3. Natural language is the method for human communication, either spoken or written.

4. It consist of the use of words in a structured and conventional way.

5. It is a system of communication that is used by a particular community.

6. Just like anything else, language can also be used or abused.

7. There are around 5000 to 7000 languages in the world depending on the arbitrary distinction between languages and their dialects.

8. Natural language is processed differently as it passes through different parts of the human brain.

9. Humans acquire language through social interactions in early childhood and generally speak fluently by 3 years.

---

## Question 3: Justify the use of paradigmatic and syntagmatic word association for dimensionality reduction with the help of an example scenario. It should be clearly highlighted where and how the above mentioned associations help. [10 Marks]

<!-- page 2 -->

**Question 4:** Generally a dictionary is maintained for a dataset to keep track of all unique words or tokens in the dataset, called global dictionary. [5+5 = 10 Marks]  
a) Explain how global dictionaries are going to respond to new words in the test data.  
b) Under what circumstances do we need to have local dictionaries and how it helps.

**Question 5:** Pick two sentences from the Dataset 1 given in Question 2, based on the last two digits of your registration number. Use any representation scheme to structure the data in the form of a matrix having two rows, representing the two sentences. Calculate the similarity between the two sentences using cosine similarity as $ \text{sim}(x,y) = \sum x_i \cdot y_i $. [10 Marks]

**Question 6:** Consider a trained linear classifier represented by the equations Eq.1 and Eq.2. Given the following test data, do the following. [1+4+10 = 15 Marks]  
$$
z = 2x_1 + x_2 - 1 \quad \text{.................(Eq.1)}
$$
$$
y = 
\begin{cases}
1 & \text{if } z \geq 1 \\
0 & \text{if } z < 1
\end{cases}
\quad \text{...................(Eq.2)}
$$

a) Assume values for the word-count column between 1 – 10.  
b) Evaluate all labels for all the instances given in test data.  
c) Calculate accuracy, precision and recall.

**Test data:**

| Sr. No. | Sentence-count | Word-count | Labels |
|---------|----------------|------------|--------|
| 1       | 5              | *          | A      |
| 2       | 5              | *          | B      |
| 3       | 10             | *          | A      |
| 4       | 10             | *          | B      |
