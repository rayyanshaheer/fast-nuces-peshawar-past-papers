# 2023-fall-sessional-2

# National University
of Computer & Emerging Sciences Peshawar Campus

**Program:** CS  
**Semester:** Fall-2023  
**Time Allowed:** 1:00 hour  
**Course:** Theory of Automata  
**Examination:** Sessional-II  
**Total Marks:** 30  
**Weightage:** 15%  
**Date:** 11th November, 2023  
**Instructor:** Sanaa Jeehan  

---

**NOTE:** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question.

---

## 1. Convert the following Non-Deterministic Finite Automata - NFA to Deterministic Finite Automata - DFA (Use the transition Table method).


![NFA diagram with states q0, q1, q2, q3 and transitions labeled 'a' and 'b'](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q0
    q0 --> q1: a
    q0 --> q2: a
    q0 --> q3: b
    q1 --> q1: a
    q1 --> q3: a
    q2 --> q0: a
    q2 --> q3: b
    q3 --> q1: a
    q3 --> q2: b
    q3 : accept
```

- Start state: `q0` (indicated by triangle arrow)
- Accept state: `q3` (double circle)
- All transitions are labeled with either 'a' or 'b' as shown in the diagram.

</details>


[14 minutes, CLO 2, 7 Marks]

---

## 2. Consider the following Regular Expression - RE:

$$
(a + b)ba(a + b)^*b
$$

Construct a Mealy Machine that outputs a string ending with '1' when the input string is valid according to the given RE, and ends with '0' otherwise.

[14 minutes, CLO 3, 7 Marks]

---

## 3. Convert the following CFG to Chomsky’s Normal Form – CNF using the 5-step procedure.

$$
\begin{aligned}
S &\to a \mid aA \mid B \\
A &\to aBB \mid \varepsilon \\
B &\to Aa \mid b
\end{aligned}
$$

[15 minutes, CLO 3, 7 Marks]

---

## 4. Construct a Total Grammar Tree for the CFG given below.

$$
\begin{aligned}
S &\to aa \mid bAA \mid aBB \\
A &\to a \mid ab \\
B &\to b \mid ba
\end{aligned}
$$

[8 minutes, CLO 3, 5 Marks]

---

## 5. Write the Context Free Grammar – CFG corresponding to the following DFA.


![DFA diagram with states S, T, U and transitions labeled 'a' and 'b'](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> S
    S --> S: a
    S --> T: b
    T --> S: b
    T --> U: a
    U --> T: a
    U --> U: b
```

- State `S` is the start state (indicated by the triangle arrow).
- State `S` is also an accept state (double circle).
- All transitions are labeled with either 'a' or 'b'.
- The diagram represents a deterministic finite automaton (DFA).

</details>


[8 minutes, CLO 4, 4 Marks]
