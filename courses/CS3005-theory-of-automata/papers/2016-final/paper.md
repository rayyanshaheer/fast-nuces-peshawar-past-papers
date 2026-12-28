# 2016-final

# National University
of Computer & Emerging Sciences, Peshawar Campus

**Name:**  
**Program:** BSCS  
**Examination:** FINAL  
**Semester:** FALL - 2016  
**Total Marks:** 70  
**Weightage:** 50  
**Date:** December 19, 2016  
**Time Allowed:** 3:00 hour  
**Course:** CS301 (Theory of Automata)  
**Instructor:** Shakir  

---

**NOTE:** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question. Consider the default alphabet Σ = {a, b}.

---

**Paper Name:** Theory of Automata  

---

### 1. Describe the languages accepted by the following DFA using Descriptive Definition [5 marks]


![DFA diagram with states: initial state (−), transitions labeled 'a,b' to a central state, from central state: 'b' to left state, 'a,b' to right state, and 'a' to right state; right state has self-loop 'a,b'](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> S1
    S1 --> S2: a,b
    S2 --> S3: b
    S2 --> S4: a
    S3 --> S2: a,b
    S4 --> S2: a,b
    S4 --> S4: a,b
```

- The initial state is marked as `[*]` (start state).
- State `S4` has a self-loop labeled `a,b`, indicating it remains in the same state on input `a` or `b`.
- All states are unnamed in the diagram; they are labeled as `S1`, `S2`, `S3`, `S4` for clarity in the diagram representation.

</details>


---

### 2. Draw a DFA for all strings in which the letter b is never tripled. This means that no word contains the substring bbb [6 marks]

---

### 3. Describe the languages accepted by the following DFA using RE [6 marks]


![DFA diagram with states: 1−, 2, 3+, 4; transitions: 1− → 2 (b), 2 → 3+ (a), 2 → 4 (b), 3+ → 2 (b), 3+ → 3+ (a), 4 → 4 (a), 4 → 3+ (b); state 3+ is accepting](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> 1-
    1- --> 2: b
    2 --> 3+: a
    2 --> 4: b
    3+ --> 2: b
    3+ --> 3+: a
    4 --> 4: a
    4 --> 3+: b
    3+ --> [*]

    note right of 3+
        State 3+ is accepting
    end note
```

- States: 1− (initial), 2, 3+ (accepting), 4
- All transitions are labeled with input symbols (a or b)
- Self-loop on 3+ labeled 'a', self-loop on 4 labeled 'a'

</details>


---

### 4. Convert the following Mealy Machine into Moore and Run the input string 011011 on below Mealy Machine to find the output along with states [8 marks]


![Mealy Machine diagram with states q0, q1, q2, q3; transitions: q0 → q1 (1/1), q0 → q2 (0/0), q1 → q1 (0/1), q1 → q2 (1/1), q2 → q0 (0/0), q2 → q3 (1/1), q3 → q3 (0/1), q3 → q2 (1/1); state q0 is initial](assets/fig_p01_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q0
    q0 --> q1: 1/1
    q0 --> q2: 0/0
    q1 --> q1: 0/1
    q1 --> q2: 1/1
    q2 --> q0: 0/0
    q2 --> q3: 1/1
    q3 --> q3: 0/1
    q3 --> q2: 1/1
```

- State `q0` is the initial state, marked by an incoming arrow from `[*]`.
- All transitions are labeled with input/output pairs (e.g., `1/1` means input 1 produces output 1).
- The diagram represents a Mealy machine with four states: `q0`, `q1`, `q2`, `q3`.

</details>


**Input string:** 011011  
**States sequence:** q0 q2 q1 q0 q2 q1  
**Output sequence:** 0 0 1 1 0 1
