# 2022-fall-final

# National University
of Computer & Emerging Sciences FAST Peshawar Campus

---

**Name:**  
**Program:** BS (CS)  
**Semester:** Fall – 2022  
**Time Allowed:** 3:00 hour  
**Course:** Theory of Automata  
**Examination:** Final  
**Weight:** 50%  
**Total Marks:** 50  
**Date:** Dec, 2022  
**Instructor:** Dr. Nouman Azam  

---

**NOTE:**  
1. Attempt all questions.

---

**Q1:** Using the pumping lemma (7 step procedure) to show that the language $L = \{a^n b^{2n} : n > 0\}$ is non-regular. Points (5) [CLO 3]

**Q2:** Consider the CFG. Points (5) [CLO 3]  
S → FD  
FD → FD OD | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9  
OD → 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9  

Prove that 1634 is a valid word based on the CFG by writing all the productions that will be used in deriving the word.

**Q3:** Draw the syntax tree for the word 1634 using the CFG in question 2. Points (5) [CLO 3]

**Q4:** Convert the CFG into CNF using the five step process showing the results at each step clearly. Points (5) [CLO 3]  
S → ASA | B  
C → λ | 00  
B → 00B | 1  

**Q5:** Construct the total language tree for the grammar in question 4. Points (5) [CLO 3]

**Q6:** Write context free grammar for the following machine. Points (5) [CLO 4]  

![Finite state machine with states S, A, B and transitions labeled a, b](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> S
    S --> A: b
    S --> B: a
    A --> A: b
    A --> B: a
    B --> A: b
    B --> S: a
    B : [*]
```

- States: S (start), A, B (accept state, double circle).
- Transitions labeled with 'a' or 'b' as shown.
- The diagram represents a finite state machine with three states and transitions based on input symbols.

</details>


---

Discrete Structure Final  
Page 1
