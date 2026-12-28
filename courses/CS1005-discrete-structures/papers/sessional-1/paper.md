# sessional-1

Discrete Structures (CS 211)  
Sessional-I Question Paper Fall 2015, Time: 1hour  
Shoaib Muhammad Khan  

**Note: Attempt All Questions**  

---

**Question 1 (4 points)**  

Show the following:  

1. An implication is logically equivalent to its contrapositive.  
2. The converse and inverse of an implication are logically equivalent.  

---

**Question 2 (8 points)**  

Demonstrate that  

$$
[\neg p \land (p \lor q)] \to q
$$  

is a tautology in two ways:  

1. Using a truth table  
2. Using the laws of logic  

---

**Question 3 (4 points)**  

Determine the validity of the following argument using truth table:  

$$
\begin{aligned}
p \to q \lor \neg r \\
q \to p \land r \\
\therefore p \to r
\end{aligned}
$$  

---

**Question 4 (8 points)**  

Show the validity of the following argument using rule of inference.  

$$
\begin{aligned}
p \to q \\
\neg q \\
p \lor s \\
l \to \neg s \\
l \to u \\
\therefore u
\end{aligned}
$$  

---

**Question 5 (8 points)**  

Write the conclusions for the given rule of inferences.  

| Name                 | Equivalence         | Name                 | Equivalence         |
|----------------------|---------------------|----------------------|---------------------|
| Modus Ponens         | $p$                | Modus tollens        | $\neg q$           |
|                      | $p \to q$          |                      | $p \to q$          |
|                      | $\therefore$       |                      | $\therefore$       |
| Hypothetical syllogism | $p \to q$        | Disjunctive syllogism | $p \lor q$         |
|                      | $q \to r$          |                      | $\neg p$           |
|                      | $\therefore$       |                      | $\therefore$       |
| Addition             | $p$                | Simplification       | $p \land q$        |
|                      | $\therefore$       |                      | $\therefore$       |
| Conjunction          | $p$                | Resolution           | $p \lor q$         |
|                      | $q$                |                      | $\neg p \lor r$    |
|                      | $\therefore$       |                      | $\therefore$       |

<!-- page 2 -->

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:** [Student Name]  
**Program:** BS (CS)  
**Semester:** Fall - 2018  
**Time Allowed:** 1:30 hour  
**Course:** Discrete Structures  

**Examination:** Sessional-1  
**Total Marks:** 61 Weightage: 30%  
**Date:** October 2018  
**Instructor:** Dr. Nouman Azam  

---

**NOTE:** Attempt all questions.

---

## Part 1: Propositional Logic

### 1. (8 Marks)
What are the truth values of the following statements?

a. If 2 = 3 then 5 = 5  

b. If 3 = 2 then 5 = 6  

c. 3 = 2 if and only if 5 + 3 = 2 + 3  

d. 100 = 100 if and only if [3 + 2x = 3]

**Notes on solving this**  
1. Write only true or false nothing else. This will make my life easy

---

### 2. (5 Marks)
Are these system specifications consistent?  
"Whenever the system software is being upgraded, users cannot access the file system. If users can access the file system, they can save new files. If users cannot save new files, then the software system is not being upgraded."

**Notes on solving this**  
1. "if p then q" is equivalent to "q whenever p" so think over statement one before solving  
2. Show all the details of the propositional assignments to variables. Also write logic expression corresponding to every statement.

---

### 3. (Marks 20)
The following question relates to the inhabitants of the island of knights and knaves created by Smullyan where **Knights always speak lies** and **Knaves always speak the truths** (Read this twice).  
You encounter two people A and B. Determine if possible what A and B are if they address you in the ways described. If you cannot determine what these two people are, can you draw any conclusions?

a. A says "at least one of us is a knave" and B says nothing.  

b. A says "The two of us are both knights" and B says "A is a knave"

**Notes on solving this**  
Do a rigorous analysis as we performed in the class by taking care of all the possibilities for both A and B. Significant portion of the marks are dedicated to the analysis.

---

## Part 2: Quantifiers

### 4. (Marks 6)
Suppose the domain of the Q(x,y,z) consists of the triplets x,y,z where x = {0, 1, 2}, y = z = {0, 1}.  
Write out these propositions using conjunction, disjunction and negation.

a. ∀y Q(0,y,0)  

b. ∃x Q(x,1,1)  

c. ∃z ¬Q(0,0,z)

---

Discrete Structures

<!-- page 3 -->

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:** Salman Cheema  
**Program:** BS (CS)  
**Semester:** Fall – 2019  
**Time Allowed:** 1 hour  
**Course:** Discrete Structures  

**Examination:** Sessional-1  
**Total Marks:** 26  
**Weightage:** 15%  
**Date:** September 2019  
**Instructor:** Dr. Nouman Azam  

---

**NOTE:** Attempt all questions.

---

## Part 1: Propositional Logic

### Q1: (4 Marks)

Are these system specifications consistent?

- The user has paid the subscription fee and has not entered a valid password.
- IF the user has entered a valid password and has paid the subscription fee then access is granted.
- If the user has not paid the subscription fee then access is not granted.
- If the user has not entered a valid password and has paid the subscription fee then access is granted.

---

**Notes on solving this**

Assume the following propositions.

- $ p $ = The user has paid the subscription fee  
- $ q $ = The user has entered a valid password  
- $ r $ = User access is granted.

---

### Q2: (Marks 10)

The following question relates to the inhabitants of the island of knights and knaves created by Smullyan. You are about to solve a variant of the original problem where **Knights always speak lies** and **Knaves always speak the truth** (Read this twice. If you skip this then you will receive 0 credit). You encounter three people A, B and C. Determine if possible what A, B and C are if they address you in the ways. If you cannot determine what these two people are, can you draw any conclusions?

a. A says “I am a knave or B is a knight” and B says “I am a knight if and only if A is a knight” and C says “I am a knave”.

---

**Notes on solving this**

Do a rigorous analysis as we performed in the class by taking care of all the possibilities for both A, B and C. Significant portion of the marks are dedicated to the analysis. Assume the following while solving this. I will not give you marks if you consider some other propositions.

- $ p $ = A is a knight, $ \neg p $ = A is a knave  
- $ q $ = B is a knight, $ \neg q $ = B is a knave  
- $ r $ = C is a knight, $ \neg r $ = C is a knave

---

## Part 2: Quantifiers

### Q3: (Marks 6)

Suppose the domain of the $ Q(x,y,z) $ consists of the triplets $ x,y,z $ where $ x = \{a_1, a_2, a_3\} $, $ y = z = \{b_1, b_2\} $. Write out these propositions using conjunction, disjunction, negation and the predicate $ Q $.

a. $ \forall y \, Q(a_1, y, b_1) $

b. $ \exists x \, Q(x, b_1, b_1) $

c. $ \exists z \, \neg Q(a_1, a_2, z) $

---

Discrete Structures

<!-- page 4 -->

Q.4: (Marks 6)  
Consider the statement, “if I am a student then I should study hard”. Suppose this statement is in contrapositive form. Construct an English statement that will correspond to  
a) Implication  
b) Inverse  
c) Converse  

Good luck

<!-- page 5 -->

No Answer Sheet:

**National University**  
of Computer & Emerging Sciences FAST Peshawar Campus  

---

**Program:** BS (CS)  
**Semester:** Fall – 2021  
**Time Allowed:** 1 hour  
**Course:** Discrete Structures  
**Examination:** Sessional 1  
**Total Marks:** 30  
**Weight:** 20  
**Date:** Oct 2021  
**Instructor:** Dr. Nouman Azam  

---

**NOTE:** Attempt all questions.

---

**Question 1 (Marks 6)**  
Use the principle of resolution to find what conclusions can be drawn from the argument below  
“Chohan works hard”, “If Chohan works hard then he is a dull boy”, “if Chohan is a dull boy, he will not get a job” (Marks 3)  
Assume the following  

P = Chohan works hard  
Q = Chohan is a dull boy  
R = Chohan will get a job

<!-- page 6 -->

Question 2 (Marks 4)  
Write simplified logical expressions corresponding to the expression given below.

3.1. $\neg \forall x \neg \forall y \neg \exists z \, P(x,y,z) = \exists x \forall y \forall z \, \neg P(x,y,z)$

3.2. $\neg \exists x \, \exists y \, \neg \forall z \, P(x,y,z) = \forall x \, \forall y \, \exists z \, P(x,y,z)$

Note: A simplified expression is one which have no negative before the quantifier and may only have negative just before the predicate.

---

Question 3: (Marks 4)  
Suppose the domain of the $Q(x,y,z)$ consists of the triplets $x,y,z$ where $x = \{0, 1, 2\}$, $y = z = \{0, 1\}$. Write out these propositions using conjunction, disjunction and negation only.

$\forall y \, Q(0,y,0) = Q(0,0,0) \land Q(0,1,0)$

$\exists x \, Q(x,1,1) = Q(0,1,1) \lor Q(1,1,1) \lor Q(2,1,1)$

---

Question 4: (6 marks)  
Assume that the statement “if Ahmad is a knight and Kamran is a knave then Kamran is a knave” is in contrapositive form. Make the following forms of this statement

Solution:  
First define the propositions  
Let  
P = Ahmad is a knight  
Q = Kamran is a knave  

Then the expression corresponding to the given statement is $P \land Q \rightarrow Q$

Converse:  
Expression: $\neg P \lor \neg Q \rightarrow \neg Q$  
English Statement: If Ahmad is not a knight or Kamran is not a knave then Kamran is not a knave.

<!-- page 7 -->

Contrapositive:  
Expression: $p \land q \rightarrow q$  
English Statement: If Ahmad is a knight and Kamran is a knave then Kamran is a knave.

Inverse:  
Expression: $q \rightarrow p \land q$  
English Statement: If Kamran is a knave then Ahmad is a knight and Kamran is a knave.

Question 5: (Marks 10)  
The following question relates to the inhabitants of the island of knights and knaves created by Smullyan. The knights only speak the truth when it is Friday. On all other days they will speak lies. The knaves only speak truth in April. In all other months they will lie. You encounter two people A and B. Determine if possible what A and B are if they address you in the way mentioned below. If you cannot determine what these two people are, can you draw any conclusions?  
(Marks 10)

A says “I am a knight or B is a knight” and  
B says “A is a knave”

Assume it is Thursday in the month of April

Solution: Below is the skeleton of the solution which you will need to fill in to get the marks.

P = A is a knight  
Q = B is a knight  
¬P = A is a knave  
¬Q = B is a knave

CASE 1: Knight, Knight  

1) $p \lor q$ = F  
P = T  
Q = T  
¬P = F  
¬Q = F  

2) ¬p = F
