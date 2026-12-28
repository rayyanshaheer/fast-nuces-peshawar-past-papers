# 2025-fall

National University of Computer and Emerging Sciences  
Natural Language Processing  
Fall 2025 sessional I  
Instructor: Dr. Omar Khan  
Time Allowed: 1 Hour  

---

**Q1** Present an example of what makes NLU (Natural Language Understanding) difficult.  

(2) (CLO: 1)

**Q2** What is the design philosophy behind QWERTY keyboards?  

(2) (CLO: 1)

**Q3** Write the word Pakistan according to IPA based transcription. Explain why arabic speakers may have difficulty in its pronunciation.  

(2) (CLO: 4)

**Q4** The smallest unit of a written text is grapheme, and the smallest unit of our conversations are phonemes. What challenges do languages like urdu bring that are not an issue in english?  

(2) (CLO: 4)

**Q5** Write Regular Expressions for these languages:  

(a) All numbers that are 4 digits long.  

(b) All words that start with the letter a, i.e. apple, Air, astronomy.  

(c) All strings that start with *the* or *The* but not with *Theology* or *theology*.  
(4)

---

**Q6** Determine by hand the Levenshtein's edit distance between the words *drive* and *brief*. Your answer should include the points at which insertion, deletion, or substitution takes place.  
(6)

**Q7** The conditional probability of a word B, given A $P(B|A) = P(A \cap B)/P(A)$. Yet, in a bigram model, we calculate the likelihood of a word B, given A as $P(B|A) = \text{count}(A,B)/\text{count}(A)$. How did we move from the first form to the second?  

(2) (CLO: 1)

**Q8** Given the corpus below, determine the probabilities for all (a) bigrams and (b) trigrams containing the term *university*:  

(3) (CLO: 1)  

```text
<s>i live in university town</s>
<s>i am a university student</s>
<s>my university is in hayatabad</s>
```

---

Expected Attempt Time: 64 minutes  
Total Paper Marks: 23  
Paper Weightage: 15%

<!-- page 2 -->

Student Name/Roll Number :

National University of Computer and Emerging Sciences  
**Natural Language Processing**  
Fall 2025 Sessional II

Time Allowed: 1 Hour          Instructor: Dr. Omar Khan

---

**Q1** Consider the two training sentences (1) `<s> the snowleopard hunts marmots  </s>` and (2) `<s> the snowleopard is endangered  </s>` which give us the following counts:

| unigrams       | count | bigrams             | counts | trigrams                   | counts |
|----------------|-------|---------------------|--------|----------------------------|--------|
| `<s>`          | 2     | `<s> the`           | 2      | `<s> the snowleopard`      | 2      |
| the            | 2     | the snowleopard     | 2      | the snowleopard hunts      | 1      |
| snowleopard    | 2     | snowleopard hunts   | 1      | snowleopard hunts marmots  | 1      |
| hunts          | 1     | hunts marmots       | 1      | hunts marmots  </s>        | 1      |
| marmots        | 1     | marmots  </s>       | 1      | the snowleopard is         | 1      |
| is             | 1     | snowleopard is      | 1      | snowleopard is endangered  | 1      |
| endangered     | 1     | is endangered       | 1      | is endangered  </s>        | 1      |
| `</s>`         | 2     | endangered  </s>   | 1      |                            |        |

Now, a test sentence involving $P(\text{marmots} \mid \text{the, snowleopard})$ needs to be calculated. Do this using (a) Laplace +1, (b) Backoff, (c) Interpolation (using any suitable $\lambda$ values)  

(4) (CLO: 1)

---

**Q2** Consider the dataset below containing three reviews along with their labels as positive or negative. Calculate (a) the probability $P(-)$ and (b) the maximum likelihood of $P(\text{movie} \mid +)$.  

(3) (CLO: 3)

- i liked the movie  
- I hated the movie because it was an action movie  
+ That was a really cool movie  

---

**Q3** Consider the composition of three documents to be:  
$D_1 = \{A, B, B, B\}$, $D_2 = \{A, B, D, D, G\}$, and $D_3 = \{C, D, E, F, G\}$. Attempt the following:  
a) Construct the term-frequency table for the documents.  
b) Calculate the TF-IDF for entry B in $D_1$.  
c) Which terms have the largest TF-IDF over all documents?  

(3) (CLO: 3)

---

**Q4** Considering the term-term matrix below, determine the cosine similarity of the terms information and digital.  

(4) (CLO: 3)

|           | pie  | data  | computer |
|-----------|------|-------|----------|
| cherry    | 442  | 8     | 2        |
| digital   | 5    | 1683  | 1670     |
| information | 5   | 3982  | 3325     |

---

**Q5** Consider the sentence *I promise to back the bill* and the tables below, determine the probability of *back* as a verb versus *back* as a noun using the Hidden Markov Model using markov chain of order 2. The column values corresponding to word to are VB: 0, TO: 0.00000018, NN: 0, PPSS: 0.  

(4) (CLO: 2)

**Transition Probabilities:**

|           | VP    | TO     | NN     | PPSS   |
|-----------|-------|--------|--------|--------|
| `<s>`     | .019  | .0043  | .041   | .067   |
| VB        | .0038 | .035   | .047   | .0070  |
| TO        | .83   | 0      | .00047 | 0      |
| NN        | .004  | .016   | .087   | .0045  |
| PPSS      | .23   | .00079 | .0012  | .00014 |

**Emission Probabilities:**

|           | I     | promise | to     | back   |
|-----------|-------|---------|--------|--------|
| VB        | 0     | .0093   | 0      | .00008 |
| TO        | 0     | 0       | 0.99   | 0      |
| NN        | 0     | .0085   | 0      | .00068 |
| PPSS      | .37   | 0       | 0      | 0      |

---

Expected Attempt Time: 54 minutes  
Total Paper Marks: 15  
Paper Weightage: 15%
