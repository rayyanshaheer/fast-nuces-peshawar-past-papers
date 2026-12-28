# 2014-shakir

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Name:**  
**Program:** BSCS  
**Semester:** FALL - 2016  
**Time Allowed:** 1:00 hour  
**Course:** CS301 (Theory of Automata)  
**Examination:** S-II  
**Total Marks:** 30 Weightage: 15  
**Date:** October 27, 2016  
**Instructor:** Shakir  

---

**NOTE:** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question.

---

## 1. Convert the following NFA to a DFA [8]


![NFA diagram with states p, q, r, s; transitions: p to p on 0,1; p to q on 0; q to r on 0,1; r to s on 0; s to s on 0,1; s is final state](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> p
    p --> p: 0,1
    p --> q: 0
    q --> r: 0,1
    r --> s: 0
    s --> s: 0,1
    s : [accept]
```

- Start state: `p` (indicated by incoming arrow from `[*]`)
- Accept state: `s` (double circle)
- All transitions are deterministic and labeled with input symbols (0 or 1)

</details>


---

## 2. Apply the Kleene’s Theorem on below two NFA’s to perform union operation to get DFA or NFA without lambda. [4]

### NFA 1


![NFA with states q0 (initial and final), q1; transitions: q0 to q1 on 'a'; q1 to q0 on 'a'](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q0
    q0 --> q1: a
    q1 --> q0: a
    q0 : q0
    q1 : q1
    note right of q0
        q0 is both initial and final state
    end note
```

- The diagram shows a Non-Deterministic Finite Automaton (NFA) with two states: `q0` (initial and final) and `q1`.
- Transitions: `q0` → `q1` on input 'a', and `q1` → `q0` on input 'a'.
- The double circle around `q0` indicates it is an accepting state.

</details>


### NFA 2:


![NFA with states r0 (initial and final), r1, r2; transitions: r0 to r1 on 'a'; r1 to r2 on 'a'; r2 to r0 on 'a'](assets/fig_p01_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> r0
    r0 --> r1: a
    r1 --> r2: a
    r2 --> r0: a
    r0 : r0
    r1 : r1
    r2 : r2
    note right of r0
        r0 is initial and final state (double circle)
    end note
```

- The diagram shows a 3-state NFA with states r0, r1, r2.
- r0 is both initial (arrow from [*]) and final (double circle).
- All transitions are labeled 'a'.
- The structure forms a cycle: r0 → r1 → r2 → r0.

</details>


---

Paper Name: Theory of Automata
