# 2016-fall

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Name:**  
**Program:** BSCS  
**Examination:** S-II  
**Semester:** FALL - 2016  
**Total Marks:** 30 Weightage: 15  
**Time Allowed:** 1.00 hour  
**Date:** October 27, 2016  
**Course:** CS301 (Theory of Automata)  
**Instructor:** Shakir  

---

**NOTE:** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question.

---

## 1. Convert the following NFA to a DFA [8]


![NFA diagram with states p, q, r, s and transitions labeled 0,1](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> p
    p --> q: 0
    p --> p: 0,1
    q --> r: 0,1
    r --> s: 0
    s --> s: 0,1
    s : [accept]
```

- State `p` is the initial state (indicated by incoming arrow from `[*]`).
- State `s` is the accepting state (double circle).
- All transitions are labeled with input symbols (0 or 1) as shown in the diagram.

</details>


---

## 2. Apply the Kleene’s Theorem on below two NFA’s to perform union operation to get DFA or NFA without lambda. [4]

### NFA 1


![NFA 1 diagram with states q0, q1 and transitions labeled 'a'](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q0
    q0 --> q1: a
    q1 --> q0: a
    q0: q0
    q1: q1
    classDef acceptState fill:#f9f,stroke:#333,stroke-width:2px;
    class q0 acceptState
```

- The diagram represents a Non-Deterministic Finite Automaton (NFA) with two states: `q0` (accept state, double circle) and `q1`.
- Transitions are labeled with the symbol `a`, forming a bidirectional loop between `q0` and `q1`.
- The start state is `q0`, indicated by the incoming arrow from the initial state node `[*]`.
- Both transitions are labeled `a`, as shown above and below the diagram.

</details>


### NFA 2:


![NFA 2 diagram with states r0, r1, r2 and transitions labeled 'a'](assets/fig_p01_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> r0
    r0 --> r1: a
    r1 --> r2: a
    r2 --> r0: a
    r0: r0
    r1: r1
    r2: r2
```

- r0 is the initial and accepting state (double circle).
- All transitions are labeled with 'a'.
- The diagram represents a cyclic NFA with three states.

</details>


---

Paper Name: Theory of Automata
