# sessional-2

**National University**  
of Computer & Emerging Sciences Peshawar Campus  

---

**Program:** BSCS  
**Semester:** FALL - 2017  
**Time Allowed:** 1:00 hour  
**Course:** CS301 (Theory of Automata)  

**Examination:** S-II  
**Total Marks:** 30  **Weightage:** 15  
**Date:** Thursday, October 26, 2017  
**Instructor:** Shakir  

---

**NOTE:** Attempt all questions.

---

**1.** Draw DFA or NFA for the $(0 + 1)^*0((0 + 1)(0 + 1)(0 + 1))^*0(0 + 1)^*$  
The NFA recognizes all strings that contain two 0’s separated by a substring whose length is a multiple of 3.  
[8]

---

**2.** Give solid reason for the following FA3  
[3+3]


![FA1, FA2, and FA3 state diagrams](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> A
    A --> B: 1
    B --> A: 0,1
    A --> A: 0

    [*] --> C
    C --> D: 0
    D --> C: 1
    C --> C: 1
    D --> D: 0

    [*] --> [A,C]
    [A,C] --> [B,C]: 1
    [B,C] --> [A,D]: 0
    [A,D] --> [A,C]: 0
    [A,D] --> [B,C]: 1
    [B,C] --> [A,C]: 1

    note right of A
        FA1: States A (start), B (accept)
    end note

    note right of C
        FA2: States C (start, accept), D
    end note

    note right of [A,C]
        FA3: Product automaton of FA1 and FA2
        States: [A,C] (start), [B,C], [A,D]
    end note
```

- FA1: Start state A, accept state B; self-loop on A for 0, transition A→B on 1, B→A on 0 or 1.
- FA2: Start and accept state C; self-loop on C for 1, C→D on 0, D→C on 1, self-loop on D for 0.
- FA3: Product automaton with states [A,C] (start), [B,C], [A,D]; transitions labeled with input symbols (0 or 1) as shown.

</details>


**2.1** Which of the state in FA3 will be final for the product/concatenation FA1 FA2  
**2.2** Which of the state in FA3 will be final for FA1 ∩ FA2

<!-- page 2 -->

3. Write RE for the following using state elimination method. State q2 should be eliminated first, then q7, then q5, then q3, then q4, then q6, and then q1. : [8]


![Finite automaton diagram with states q1 to q7 and transitions labeled 'a' or 'b'](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q1
    q1 --> q2: b
    q1 --> q3: a
    q2 --> q2: b
    q2 --> q4: a
    q3 --> q4: b
    q3 --> q5: a
    q4 --> q4: b
    q4 --> q6: a
    q5 --> q6: b
    q5 --> q7: a
    q6 --> q6: b
    q6 --> q7: a
    q7 --> q7: a,b
    q6 : [*]
```

- Start state: `q1` (indicated by incoming arrow from `[*]`)
- Accept state: `q6` (double circle)
- All transitions are labeled with either 'a' or 'b' as shown in the diagram.

</details>


4. Prove that a language (L) that contains a or b at middle is non-regular. [8]

Paper Name: Theory of Automata
