# fall-sessional-1

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BSCS  
**Semester:** Fall-2020  
**Time Allowed:** 01 hour  
**Course:** Theory of Automata  

**Examination:** Sessional-I  
**Total Marks:** 20 Weightage: 13%  
**Date:** Monday October 19, 2020  
**Instructor Name:** Shakir  

---

**NOTE:** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question. For the last question it is suggested to use GTG.

---

## 1. With respect to a deterministic finite automaton (DFA) which is a 5-tuple (Q, Σ, δ, q₀, F) (DFA), answer the following question for the given DFA.  
[2 marks to each]

(a) Find the members of Q and F.  

(b) δ(λ, 11010100101)  

(c) What is the Language of this DFA?


![State diagram with states λ, 0, 00, 001 and transitions labeled 0,1](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> λ
    λ --> λ: 1
    λ --> 0: 0
    0 --> λ: 1
    0 --> 00: 0
    00 --> 00: 0
    00 --> 001: 1
    001 --> 001: 0,1
```

- States: λ (start), 0, 00, 001 (all double-circled, indicating accept states).
- Transitions: Directed edges labeled with input symbols (0 or 1).
- The diagram represents a finite automaton recognizing strings ending in "00" or "001", with λ handling leading 1s.

</details>


---

## 2. Describe as simply as possible in English the language corresponding to the following: [3 marks to each]

(a) (b + ab)* (a + ab)*  

(b) {b, ab, ba, aab, aba, baa, bbb, aaab, aaba, abaa, abbb, baaa, babb, bbab, bbba, aaaab, aaaba, ...}  

(c) Write RE for the language in part b.

---

## 3. Draw a DFA to accept all those strings which do not contain any substring aa and which end in b. [5 marks]
