# 2018-fall

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BSCS  
**Semester:** FALL - 2013  
**Time Allowed:** 3:00 hour  
**Course:** CS301 (Theory of Automata)  

**Examination:** Final  
**Total Marks:** 50  **Weightage:** 40  
**Date:** Dec. 28, 2013  
**Instructor:** Shakir  

---

**NOTE:** Attempt all questions.

---

## 1. Answer each part for the following context-free grammar G.

$$
\begin{aligned}
S &\to aTb \mid bTa \\
R &\to XRX \mid S \\
T &\to XTX \mid X \mid \Lambda \\
X &\to a \mid b
\end{aligned}
$$

a) What are the non-terminals of G?  
b) What are the terminals of G?  
c) Which is the start variable of G?  
d) Give a string in L(G).  
[5]

---

## 2. Check whether the following is ambiguous or not for '2+2*2'.

$$
\begin{aligned}
E &\to E + T \mid T \\
T &\to T * F \mid F \\
F &\to (E) \mid N \\
N &\to 0 \mid 1 \mid \ldots \mid 9
\end{aligned}
$$  
[5]

---

## 3. Convert below deterministic finite automata M to a context-free grammar G whose language is equal to the language of M.


![Deterministic Finite Automaton with states S, A, B, C and transitions labeled 0,1; state C is accepting with self-loop on 0,1](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> S
    S --> S: 0
    S --> A: 1
    A --> A: 1
    A --> B: 0
    B --> C: 1
    C --> C: 0,1
    C : [accepting]
```

- State `S` is the start state (indicated by incoming arrow from `[*]`).
- State `C` is the accepting state (double circle).
- All transitions are labeled with input symbols `0` or `1`.

</details>


[4]

---

## 4. Convert the following CFG into CNF:

$$
\begin{aligned}
A &\to BAB \mid B \mid A \\
B &\to 00 \mid A
\end{aligned}
$$  
[6]

---

## 5. Draw the total language tree for the following CFG up to level 4 by considering starting non-terminal at level 0 (zero).

$$
\begin{aligned}
S &\to XaY \mid YbX \\
X &\to YY \mid aY \mid b \\
Y &\to b \mid bb
\end{aligned}
$$  
[4]
