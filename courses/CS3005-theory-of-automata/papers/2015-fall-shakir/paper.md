# 2015-fall-shakir

**Program:** BSCS  
**Semester:** FALL - 2015  
**Time Allowed:** 1:00 hour  
**Course:** Theory of Automata  
**Examination:** Sessional I  
**Total Marks:** 20  
**Weightage:** 12  
**Date:** 14 September, 2015  
**Instructor:** Shakir  

---

**NOTE** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question.

---

### 1. Write a descriptive definition of the following:  
**a.** Let $\Sigma = \{a, b\}$  
$(a+b)^*a(a+b)(a+b)$  

**b.** Let $\Sigma = \{a, b\}$  
$(a+b)^*(aa+bb)(a+b)^*$  

**c.** Let $\Sigma = \{0, 1\}$  

![State diagram with states and transitions labeled 0 and 1](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> S1
    S1 --> S1: 1
    S1 --> S2: 0
    S2 --> S1: 1
    S2 --> S3: 0
    S3 --> S3: 0
    S3 --> S4: 1
    S4 --> S4: 0,1
```

- S1 is the initial state (indicated by incoming arrow from [*]).
- S3 and S4 are accepting states (double circles).
- All transitions are labeled with input symbols 0 or 1, as per the diagram.

</details>


---

### 2. Construct a regular expression defining each of the following languages over the alphabet $\Sigma = \{a, b\}$:  
**2.1** $\{w \mid w \text{ has length } \geq 2 \text{ and its 2nd symbol is } b\}$  

**2.2** The language EVEN-EVEN, of strings with even number of a’s and even number of b’s,  
$L = \{\lambda, aa, bb, aaaa, aabb, abab, abba, baab, baba, bbaa, bbbb, \ldots\}$  

---

### 3. Draw DFA for the following  
**a.** $b^*ab^*a(a + b)^*$  

**b.** Let $\Sigma = \{0,1,2,3,4,5,6,7,8,9\}$ //decimal numbers  
$\Sigma^*(0+2+4+6+8)$  

---

Paper Name: Theory of Automata
