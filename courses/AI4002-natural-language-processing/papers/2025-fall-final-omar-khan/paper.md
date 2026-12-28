# 2025-fall-final

Student Name/Roll Number :

National University of Computer and Emerging Sciences  
Natural Language Processing  
Fall 2025 Final Examination  
Time Allowed: 3 Hours  
Instructor: Dr. Omar Khan

---

Q1 What are the technical challenges between Naskh and Nastaleeq writing script styles? (2) (CLO 1)

Q2 What is the design philosophy behind QWERTY keyboards? (2) (CLO 1)

Q3 Explain how a spectrogram output like below can be used in speech recognition systems? (2) (CLO 4)


![Spectrogram with time (s) on x-axis and frequency (Hz) on y-axis, showing two panels: (a) waveform and (b) spectrogram with time-frequency intensity patterns](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

- Panel (a): Waveform plot with time (s) on x-axis and amplitude on y-axis, showing a burst of high-amplitude oscillations from ~0.1 to 0.3 s, followed by a small pulse at ~0.35 s, and then low-amplitude oscillations from ~0.4 to 0.9 s.
- Panel (b): Spectrogram with time (s) on x-axis (0 to 1) and frequency (Hz) on y-axis (0 to 5000 Hz), displaying intensity patterns as dark bands. Strong frequency components appear from ~0.1 to 0.3 s, a gap around 0.3–0.4 s, and then intermittent bands from ~0.4 to 0.9 s.
- Both panels share the same time axis (0 to 1 s).

</details>


Q4 Describe techniques other than smoothing that deal with the divide by zero or underflow errors due to out of vocabulary or reduced vocabulary words. (3) (CLO: 1)

Q5 Distinguish between the backoff and interpolation based smoothing schemes for n-gram models. (3) (CLO: 1)

Q6 Consider a naive Bayes model (with unigram language model) with prior probabilities $P(y=1) = 8/10$, $P(y=0) = 2/10$, and likelihood estimates given in the table below. Class $y=1$ implies the document is about NLP, while $y=0$ implies the document is not about NLP. A document is then taken having two a’s, and one c. As such, attempt: (a) What would be the probability that this document is about NLP?, (b) What is the influence of Prior probabilities on class selection? Why not remove them? (4) (CLO: 3)

| word type | a   | b   | c   |
|-----------|-----|-----|-----|
| $P(w|y=1)$ | 5/10 | 3/10 | 2/10 |
| $P(w|y=0)$ | 2/10 | 2/10 | 6/10 |

Q7 Consider 4 documents having a total of 10,000 words. The number of documents having the terms *cascading effect*, *full platter* are 3 and 50 respectively. Construct the TF-IDF score for these terms given the following term frequencies: (4) (CLO: 3)

|           | d1 | d2 | d3 | d4 |
|-----------|----|----|----|----|
| cascading effect | 8  | 10 | 0  | 0  |
| full platter     | 3  | 1  | 2  | 2  |

Q8 Determine tagging errors in the sentences below tagged using the Penn Treebank dataset, and suggest suitable changes.

- I/PRP need/VBP a/DT flight/NN from/IN Atlanta/NN
- Does/VBZ this/DT flight/NN serve/VB dinner/NNS
- I/PRP have/VB a/DT friend/NN living/VBG in/IN Denver/NNP
- Can/VBP you/PRP list/VB the/DT afternoon/NN flights/NNS

(3) (CLO 2)

- CC - Coordinating conjunction
- CD - Cardinal number
- DT - Determiner
- EX - Existential there
- FW - Foreign word
- IN - Preposition or subordinating conjunction
- JJ - Adjective
- JJR - Adjective, comparative
- JJS - Adjective, superlative
- LS - List item marker
- MD - Modal
- NN - Noun, singular or mass
- NNS - Noun, plural
- NNP - Proper noun, singular
- NNPS - Proper noun, plural
- PDT - Predeterminer
- POS - Possessive ending
- PRP - Personal pronoun
- PRPS - Possessive pronoun
- RB - Adverb
- RBR - Adverb, comparative
- RBS - Adverb, superlative
- RP - Particle
- SYM - Symbol
- TO - to
- UH - Interjection
- VB - Verb, base form
- VBD - Verb, past tense
- VBG - Verb, gerund or present participle
- VBN - Verb, past participle
- VBP - Verb, non-3rd person singular present
- VBZ - Verb, 3rd person singular present
- WDT - Wh-determiner
- WP - Wh-pronoun
- WPS - Possessive wh-pronoun
- WRB - Wh-adverb

Q9 Consider a situation where there is an ambiguity in the assignment of a POS term to a word in a sentence. Explain the mathematical framework of a Hidden Markov Model (of order 2, i.e. trigram) which can be used to resolve this ambiguity. (3) (CLO: 2)

Q10 Consider the three sentences $s_1$: The fish is very tasty, $s_2$: I visited Traskoon in Peshawar, and $s_3$: Fish of Traskoon is the best, and the topics ($K=2$) as $t_1$: travel, and $t_2$: food. Using LDA, we have already determined that words best, fish are linked to $t_2$, while word visited, Peshawar are linked to $t_1$. Determine the role of word traskoon into topic selection and how it can be controlled using $\alpha$ and $\beta$ hyper-parameters (Note: Traskoon is a famous fish restaurant in Peshawar). (4) (CLO: 3)

Q11 What is the difference between lemmatization and stemming? Give scenarios where one is superior over the other. (3) (CLO: 2)

<!-- page 2 -->

Student Name/Roll Number :

---

Q12 Consider the sentences *The scholar studied ruins in Mohenjodaro* and *The scholar studied Mohenjodaro ruins*. (a) Construct a valid unified grammar in Chomsky normal form that is valid for both sentences. (b) generate a parse tree for first sentence using CKY parsing. (c) Generate a parse tree for second sentence using Earley parsing approach. (8) (CLO: 2)

Q13 Parse trees for 3 sentences have been generated from a given corpus, which are presented below. Construct the (a) POS probability transition matrix along with the corresponding (b) PCFG production rules, i.e. the CFG rules along with their probabilities. Lastly, determine (c) the Probability of each of the 3 sentences. (4) (CLO: 4)


![Three parse trees for sentences: (1) "the scientist discovered a new element", (2) "scientists discovered data", (3) "the scientist prepared data"](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    S1[S] --> NP1[NP]
    S1 --> VP1[VP]
    NP1 --> DET1[DET]
    NP1 --> N1[N]
    DET1 --> the
    N1 --> scientist
    VP1 --> V1[V]
    VP1 --> NP2[NP]
    V1 --> discovered
    NP2 --> DET2[DET]
    NP2 --> ADJ1[ADJ]
    NP2 --> N2[N]
    DET2 --> a
    ADJ1 --> new
    N2 --> element

    S2[S] --> NP3[NP]
    S2 --> VP2[VP]
    NP3 --> N3[N]
    N3 --> scientists
    VP2 --> V2[V]
    VP2 --> NP4[NP]
    V2 --> discovered
    NP4 --> N4[N]
    N4 --> data

    S3[S] --> NP5[NP]
    S3 --> VP3[VP]
    NP5 --> DET3[DET]
    NP5 --> N5[N]
    DET3 --> the
    N5 --> scientist
    VP3 --> V3[V]
    VP3 --> NP6[NP]
    V3 --> prepared
    NP6 --> N6[N]
    N6 --> data
```

- Three separate parse trees are shown side-by-side, each rooted at `S` (Sentence).
- Each tree decomposes into `NP` (Noun Phrase) and `VP` (Verb Phrase) as primary constituents.
- Leaf nodes contain actual words (e.g., "the", "scientist", "discovered", "a", "new", "element", "data").
- The first tree parses "the scientist discovered a new element".
- The second tree parses "scientists discovered data".
- The third tree parses "the scientist prepared data".

</details>


Q14 Give a correct sequence of shift-reduce ARC operations that will lead to the correct parsing of the sentence *The scientist discovered a new element*, having following dependency relations. (6) (CLO: 4)


![Dependency tree: "discovered" is root, with children "scientist" and "element"; "scientist" has child "The"; "element" has children "a" and "new"](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[discovered] --> B[scientist]
    A[discovered] --> C[element]
    B[scientist] --> D[The]
    C[element] --> E[a]
    C[element] --> F[new]
```

- The dependency tree shows "discovered" as the root verb, with "scientist" and "element" as its direct dependents.
- "The" modifies "scientist", and "a" and "new" modify "element".
- All edges represent syntactic dependency relations (e.g., subject, object, determiner, modifier).

</details>


---

CLO1 (4 4 0 8/16) Be able to build models that would process natural languages and learn its structure  
CLO2 (4 3 0 1/12) Perform lexical, syntactic, and semantic analysis on textual language data  
CLO3 (3 1 2 6/12) Understand application of machine learning and other algorithmic techniques towards NLP  
CLO4 (3 1 1 1/12) To Understand the integration of languages and computing through Linguistic and NLP approaches  

Expected Attempt Time: 145 minutes  
Total Paper Marks: 51  
Paper Weightage: 50%  

2
