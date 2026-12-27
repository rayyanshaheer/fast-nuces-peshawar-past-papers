# sessional-1

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Name:** _________________________  
**Program:** BSCS  
**Semester:** FALL - 2017  
**Time Allowed:** 1:00 hour  
**Course:** Theory of Automata  
**Examination:** Sessional I  
**Total Marks:** 24  
**Weightage:** 12  
**Date:** September 18, 2017  
**Instructor:** Shakir  

---

**NOTE:** Attempt all questions.

---

**1.** Define Regular Expression?  
[2]

**2.** How writing RE of a finite language is very easy as compared to infinite language?  
[4]

**3.** Write a descriptive definition of the following over the alphabet $\Sigma = \{a, b\}$  
[2+2]  
a.  

![State diagram with states q0, q1, q2, q3, transitions labeled 'a' and 'b', q0 is start state, q3 is final state](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q0
    q0 --> q1: a
    q1 --> q0: a
    q0 --> q2: b
    q2 --> q0: b
    q1 --> q3: b
    q3 --> q1: b
    q2 --> q3: a
    q3 --> q2: a
    q3 : [*]
```

- q0 is the start state, indicated by the triangle arrow.
- q3 is the final/accept state, indicated by the double circle.
- All transitions are labeled with either 'a' or 'b'.

</details>
  
b. $(aa + ab + ba + bb)^*$

**4.** Construct a regular expression defining each of the following languages over the $\Sigma = \{a, b\}$  
[4+4]  

a. All strings that contain an even number of b’s  

b. All strings that contain exactly two a’s

**5.** Draw DFA for $a^*b(a^*ba^*b)^*a^*$  
[6]

<!-- page 2 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

Program: BSCS  
Semester: Fall-2019  
Time Allowed: 1 hour  
Course: Theory of Automata  

Examination: Sessional I  
Total Marks: 30 Weightage: 15  
Date: Tuesday, September 24, 2019  
Instructor Name: Shakir  

---

**NOTE:** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question. Consider the default alphabet $\Sigma = \{a, b\}$.

---

## 1. Give Descriptive definition after writing ten words in canonical form for the following language defined over alphabet $\Sigma = \{a, b\}$,  
[10 minutes, 5 marks]  
Step 1. Basic Words: $\wedge, a, b$ belong to this Language  
Step 2. Rule: $s_1 s_2$ are also part of this language where, where $s_1 \in b^*$ and $s_2 \in a^*$  
Step 3. No other strings except described above are part of this language  

---

## 2. Write ten words in canonical form and Descriptive definition for the following language  
[10 minutes, 6 marks]  

![Finite Automaton with states labeled + and -, transitions labeled a and b](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> S1
    S1 : -
    S1 --> S2 : a
    S1 --> S3 : b
    S2 : +
    S3 : +
    S2 --> S2 : a
    S2 --> S3 : b
    S3 --> S2 : a
    S3 --> S3 : b
    S2 --> S4 : a
    S4 : 
    S4 --> S4 : a,b
```

- Start state is `S1` (labeled `-`).
- States `S2` and `S3` are labeled `+` (likely accept states).
- State `S4` has a self-loop labeled `a,b`.
- All transitions are directed and labeled with `a` or `b`.

</details>


---

## 3. Write Regular Expression for all strings that do not end with aa.  
[10 minutes, 5 marks]  

---

## 4. Prove that a language containing finite number of words is regular.  
[4 minutes, 3]  

---

## 5. Give Finite Automata for each of the following language defined over alphabet $\Sigma = \{a, b\}$  
Language having all strings with alternating a’s and b’s (except single a and b), some example of strings are a, b, ab, ba, aba, bab, abab, baba, ababa, babab, ababab, or bababa...  
[12 minutes, 8 marks]  

---

## 6. Convert the following identifier rules of your own computer programming language into regular expression or deterministic finite automata  
[4 minutes, 3 marks]  

1. Must start with a letter, [a-z] or [A-Z]  
2. The name of identifier cannot begin with a digit.  
3. However, Underscore can be used as first character.  
4. Space is not allowed  
5. Then there is either a  
   a). Letter; [a-z] or [A-Z]  
   b) Number [0-9]  
   c) Underscore  

6. An identifier can be as long as you want.

<!-- page 3 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:**  
**Semester:** Fall-2018  
**Time Allowed:** 90 min  
**Course:** Theory of Automata  
**Examination:** Midterm  
**Total Marks:** 30  
**Weightage:** 30%  
**Date:** Friday, October 19, 2018  
**Instructor Name:** Shakir  

---

**NOTE:** Attempt all questions.

---

**1.** Suppose any mathematical model of computing that you have already studied. How you will determine the language of it? [3]

**2.** Why all words are strings, but not all strings are words? [2]

**3.** Describe the limitation of Deterministic Finite Automata (DFA) [3]

**4.** Write any application of Finite automata in computing. [2]

**5.** Draw DFA for set of all strings that are at least of length 4 and contains even number of 1’s. [8]

**6.** Prove that Non-Deterministic Finite Automata (NFA) is equal in power for the following NFA [6]


![NFA diagram with states 1, 2, 3; transitions: ε from 1 to 2, a from 1 to 3, a from 2 to 3, a,b from 2 to 3, b loop on 3](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> 1
    1 --> 2: ε
    1 --> 3: a
    2 --> 3: a, b
    3 --> 2: a
    3 --> 3: b
    2 --> 1: a
    state 2 <<accept>>
```

- States: 1 (start), 2 (accept), 3 (non-accept)
- ε-transition from state 1 to state 2
- All transitions are directed as shown; no undirected edges or weights beyond labels

</details>


**7.** Convert the following automata into Regular Expression by eliminating the state 2, 1, 4, 5, then 3. [6]


![Automata diagram with states 1, 2, 3, 4, 5; transitions: a from 1 to 2, b from 2 to 1, λ from 1 to 3, a from 3 to 4, a from 4 to 5, b from 5 to 3](assets/fig_p03_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> 1
    1 --> 2: a
    2 --> 1: b
    1 --> 3: λ
    3 --> 4: a
    4 --> 5: a
    5 --> 3: b
```

- States: 1, 2, 3, 4, 5 (all represented as circles with numbers).
- Transitions: Directed arrows labeled with symbols (a, b, λ) as specified.
- No explicit start or accept states marked in diagram.

</details>

<!-- page 4 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BSCS  
**Semester:** Fall-2019  
**Time Allowed:** 1 hour  
**Course:** Theory of Automata  

**Examination:** Sessional I  
**Total Marks:** 30  
**Weightage:** 15  
**Date:** Tuesday, September 24, 2019  
**Instructor Name:** Shakir  

---

**NOTE:** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question. Consider the default alphabet $\Sigma = \{a, b\}$.

---

## 1. Give Descriptive definition after writing ten words in canonical form for the following language defined over alphabet $\Sigma = \{a, b\}$,  
[10 minutes, 5 marks]  
Step 1. Basic Words: $\wedge, a, b$ belong to this Language  
Step 2. Rule: $s_1 s_2$ are also part of this language where, where $s_1 \in b^*$ and $s_2 \in a^*$  
Step 3. No other strings except described above are part of the this language  

## 2. Write ten words in canonical form and Descriptive definition for the following language  
[10 minutes, 6 marks]  

![Finite Automaton with states and transitions labeled 'a' and 'b'](assets/fig_p04_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> S1
    S1 : −
    S1 --> S2 : a
    S1 --> S3 : b
    S2 : +
    S3 : +
    S2 --> S4 : a
    S2 --> S3 : b
    S3 --> S2 : a
    S3 --> S3 : b
    S4 : 
    S4 --> S4 : a,b
```

- The initial state is labeled with "−" and a "+" inside, indicating it may be both start and accepting.
- States S2 and S3 are accepting (marked with "+").
- State S4 has a self-loop labeled "a,b", meaning it accepts any sequence of 'a' and 'b' once reached.
- All transitions are directed and labeled with 'a' or 'b'.

</details>
  

## 3. Write Regular Expression for all strings that do not end with aa.  
[10 minutes, 5 marks]  

## 4. Prove that a languages containing finite number of words is regular.  
[4 minutes, 3]  

## 5. Give Finite Automata for each of the following language defined over alphabet $\Sigma = \{a, b\}$  
Language having all strings with alternating a’s and b’s (except single a and b), some example of strings are $b, ab, ba, aba, bab, abab, baba, ababa, babab, ababab$ or $bababa...$  
[12 minutes, 8 marks]  

## 6. Convert the following identifier rules of your own computer programming language into regular expression or deterministic finite automata  
[4 minutes, 3 marks]  

1. Must start with a letter, [a-z] or [A-Z]  
2. The name of identifier cannot begin with a digit.  
3. However, Underscore can be used as first character.  
4. Space is not allowed  
5. Then there is either a  
   a) Letter, [a-z] or [A-Z]  
   b) Number [0-9]  
   c) Underscore  

6. An identifier can be as long as you want.

<!-- page 5 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:**  
**Semester:** Fall-2018  
**Time Allowed:** 90 min  
**Course:** Theory of Automata  

**Examination:** Midterm  
**Total Marks:** 30  
**Weightage:** 30%  
**Date:** Friday, October 19, 2018  
**Instructor Name:** Shakir  

---

**NOTE:** Attempt all questions.

---

**1.** Suppose any mathematical model of computing that you have already studied. How you will determine the language of it? [3]

**2.** Why all words are strings, but not all strings are words? [2]

**3.** Describe the limitation of Deterministic Finite Automata (DFA) [3]

**4.** Write any application of Finite automata in computing. [2]

**5.** Draw DFA for set of all strings that are at least of length 4 and contains even number of 1’s. [8]

**6.** Prove that Non-Deterministic Finite Automata (NFA) is equal in power for the following NFA [6]


![State diagram with states 1, 2, 3; transitions: ε from 1 to 2, 'a' from 1 to 3, 'a' from 2 to 3, 'a,b' from 2 to 3, 'b' loop on 3](assets/fig_p05_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> 1
    1 --> 2: ε
    2 --> 1: a
    1 --> 3: a
    2 --> 3: a, b
    3 --> 2: a, b
    3 --> 3: b
    state 2 [*] 
```

- State 1 is the start state (indicated by incoming arrow).
- State 2 is the accept state (double circle).
- All transitions are directed as shown; ε denotes an empty-string transition.

</details>


**7.** Convert the following automata into Regular Expression by eliminating the state 2, 1, 4, 5, then 3. [6]


![State diagram with states 1, 2, 3, 4, 5; transitions: 'a' from 1 to 2, 'b' from 2 to 1, 'a' from 3 to 4, 'c' from 4 to 5, 'b' from 5 to 3, and 'λ' from 1 to 3](assets/fig_p05_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> 1
    1 --> 2: a
    2 --> 1: b
    1 --> 3: λ
    3 --> 4: a
    4 --> 5: c
    5 --> 3: b
```

- States 1, 2, 3, 4, 5 are represented as circular nodes.
- Transitions are labeled with symbols: 'a', 'b', 'c', and 'λ' (lambda).
- State 3 is marked with a '+' symbol inside, indicating it may be an accepting or special state.

</details>
