# 2016

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BSCS  
**Semester:** FALL - 2016  
**Time Allowed:** 1:00 hour  
**Course:** CS301 (Theory of Automata)  

**Examination:** Sessional I  
**Total Marks:** 18 Weightage: 15  
**Date:** 19-September-2016  
**Instructor:** Shakir  

---

**NOTE:** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question.

---

### 1) What are the applications of regular expression in Computing? Give a solid example  
[2]

### 2) Write a descriptive definition of the following:  
[2+2]

#### 2.1 Let $\Sigma = \{0, 1\}$  

![Finite automaton diagram with states and transitions labeled 0 and 1](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> S1
    S1 --> S1: 1
    S1 --> S2: 0
    S2 --> S3: 1
    S3 --> S4: 0
    S4 --> S4: 0
    S4 --> S5: 1
    S5 --> S5: 0,1

    note right of S1
        S1 is initial state
    end note

    note right of S4
        S4 is accepting state (double circle)
    end note

    note right of S5
        S5 is accepting state (double circle)
    end note
```

- States: S1 (initial), S2, S3, S4, S5 (accepting states: S4 and S5)
- Transitions: S1 loops on '1', goes to S2 on '0'; S2 to S3 on '1'; S3 to S4 on '0'; S4 loops on '0', goes to S5 on '1'; S5 loops on '0,1'
- Double circles indicate accepting states (S4 and S5)

</details>


#### 2.2 Let $\Sigma = \{0, 1\}$  
$(a+b)^*a(a+b)(a+b)$

### 3) Write regular expression for the following:  
[3+3]

#### 3.1 $\{w \mid w \text{ has length } \geq 2 \text{ and its 2nd-symbol is } b\}$

#### 3.2 $\{w \mid w \text{ is an odd decimal number system over } \Sigma = \{0,1,2,3,4,5,6,7,8,9\}\}$

### 4) Draw a DFA for the following:  
[3+3]

#### 4.1 $b^*ab^*a(a+b)^*$

#### 4.2 $(a+b)^+ (a+b) (a+b)^+ (a+b) (a+b) (a+b)^*$
