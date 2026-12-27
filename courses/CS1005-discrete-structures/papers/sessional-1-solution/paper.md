# sessional-1-solution

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:**  
**Program:** BS (SE) / CS-R  
**Semester:** Spring – 2020  
**Time Allowed:** 1 hour  
**Course:** Discrete Structures  
**Examination:** Sessional-I  
**Total Marks:** 42  
**Weight:** 15  
**Date:** Feb 2020  
**Instructor:** Dr. Nouman Azam  

---

**NOTE:** Attempt all questions.

---

## Q1: Use the principle of resolution to show that the hypothesis “Chohan works hard”, “If Chohan works hard then he is a dull boy”, “if Chohan is a dull boy, he will not get a job” imply the conclusion “Chohan will not get the job”. (Marks 3)

---

## Q2: Write the negation of the following statements in English using the logical equivalence of $\neg \forall x\, P(x) = \exists x\, \neg P(x)$ and $\neg \exists x\, P(x) = \forall x\, \neg P(x)$. No credit will be given if you didn’t use these logical equivalences. (6 marks)

**a.** $\forall x \forall y\, (P(x,y) \rightarrow \neg Q(x,y))$

---

**Note:** When you are done with simplification of the quantifiers then also use the equivalences of $P \rightarrow Q = \neg P \vee Q$ and De Morgan’s law to simplify further your answer. I will deduct marks if you ignore this.

<!-- page 2 -->

$$  
\neg P(1,1) \vee \neg P(1,2) \vee P(1,3) \quad \cdots \quad \vee \neg P(3,3)
$$

---

**Q3:** Write a logical expression corresponding to the following using only the predicates, logical conjunctions, disjunction and nothing else. Assume the domain of $x,y = \{1,2,3\}$ (Marks 9)

$$
\neg \forall x \, \forall y \, P(x,y) = \neg \left[ \left[ P(1,1) \wedge P(1,2) \wedge P(1,3) \right] \wedge \left[ P(2,1) \wedge P(2,2) \wedge P(2,3) \right] \wedge \left[ P(3,1) \wedge P(3,2) \wedge P(3,3) \right] \right]
$$

$$
\exists x \, \exists y \, \neg P(x,y) = \left[ \neg P(1,1) \vee \neg P(1,2) \vee \neg P(1,3) \right] \wedge \left[ \neg P(2,1) \vee \neg P(2,2) \vee \neg P(2,3) \right] \wedge \left[ \neg P(3,1) \vee \neg P(3,2) \vee \neg P(3,3) \right]
$$

$$
\exists x \, \forall y \, P(x,y) = \left[ P(1,1) \wedge P(1,2) \wedge P(1,3) \right] \vee \left[ P(2,1) \wedge P(2,2) \wedge P(2,3) \right] \vee \left[ P(3,1) \wedge P(3,2) \wedge P(3,3) \right]
$$

$$
\forall x \, \exists y \, \neg P(x,y) = \left[ \neg P(1,1) \vee \neg P(1,2) \vee \neg P(1,3) \right] \wedge \left[ \neg P(2,1) \vee \neg P(2,2) \vee \neg P(2,3) \right] \wedge \left[ \neg P(3,1) \vee \neg P(3,2) \vee \neg P(3,3) \right]
$$

---

**Q4:** The following question relates to the inhabitants of the island of knights and knaves created by Smullyan. The knights only speak the truth when they are happy. The knaves always speak lie regardless they are happy or sad. You encounter two people A and B. Determine if possible what A and B are if they address you in the way. If you cannot determine what these two people are, can you draw any conclusions? (Marks 20)

<!-- page 3 -->

Scenario 2: Assume all knights to be sad

CASE 1: Knight, Knight  
1) $P \land Q = F$  
2) $\neg P = F$  
$\quad \text{Not Holds}$  
$\quad T \land T = T$  
$\quad P = T, \quad Q = T, \quad \neg P = F, \quad \neg Q = F$

CASE 2: Knight, Knave  
1) $P \land Q = F$  
2) $\neg P = F$  
$\quad \text{Hold}$  
$\quad T \land F = F$  
$\quad F = F$  
$\quad P = T, \quad Q = F, \quad \neg P = F, \quad \neg Q = T$

CASE 3: Knave, Knight  
1) $P \land Q = F$  
2) $\neg P = F$  
$\quad \text{Does not hold}$  
$\quad F \land T = F$  
$\quad T \ne F$  
$\quad P = F, \quad Q = T, \quad \neg P = T, \quad \neg Q = F$

CASE 4: Knave, Knave  

1) $P \land Q = F$  
2) $\neg P = F$  
$\quad \text{Does not hold}$  
$\quad F \land F = F$  
$\quad F = F$  
$\quad P = F, \quad Q = F, \quad \neg P = T, \quad \neg Q = T$

Conclusion: A is Knight, B is Knave

Q5: Assume that the statement “if it is sunny day then I will not go to beach” is in contrapositive form. Make the following forms of this statement (3 marks)

Converse:  
$\neg P \to Q$  
If it is not sunny then I will go to beach

Contrapositive:  
$P \to \neg Q$  
If it is sunny then I will not go to beach

Inverse:  
$\neg Q \to \neg P$  
I will not go to beach if it is sunny
