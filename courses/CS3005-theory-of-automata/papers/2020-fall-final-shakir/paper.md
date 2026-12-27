# 2020-fall-final

# National University
of Computer & Emerging Sciences Peshawar Campus

**Program:** BSCS  
**Semester:** Fall-2020  
**Time Allowed:** 02 hour  
**Course:** Theory of Automata  

**Examination:** FINAL  
**Total Marks:** 25  
**Weightage:** 40%  
**Date:** Monday January 11, 2020  
**Instructor Name:** Shakir  

---

**NOTE:** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question.

---

1. Write descriptive definition of the given DFA  
   
![DFA diagram with states AC, BD, E and transitions labeled a, b](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> AC
    AC --> BD: a
    AC --> AC: b
    BD --> BD: a
    BD --> E: b
    E --> BD: a
    E --> E: b
```

- States: AC (start), BD (accept), E (accept) — indicated by double circles.
- Transitions labeled with 'a' or 'b' as shown.
- The diagram represents a DFA with three states and transitions based on input symbols 'a' and 'b'.

</details>


   [2]

2. Draw DFA for the  
   S → 0S | 1S | 0Z | 1Z  
   Z → λ | 0Z | 1Z  

   [3]

3. Write 10 word in canonical form and Regular Expression for Odd number of a’s or an odd number of b’s.  
   [1+2]

4. Convert the following CFG into CNF  
   S → A | B  
   A → 0A | 0C  
   B → B1 | C1  
   C → λ | 0C1  

   [3]

5. Prove that all Regular Languages are Context Free  
   [4]

6. Draw a PDA for the set of all strings of the form $0^a1^b$ such that $a \geq b$.  
   [4]

7. Generate the word ‘aaaa’ and draw parse tree for the following unrestricted grammar:  
   S → ACaB  
   Ca → aaC  
   CB → DB  
   CB → E  
   aD → Da  
   AD → AC  
   aE → Ea  
   AE → λ  

   [5]
