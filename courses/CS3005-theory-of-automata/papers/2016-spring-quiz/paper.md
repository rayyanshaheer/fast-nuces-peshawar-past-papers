# 2016-spring-quiz

National University of Computer and Emerging Sciences  
School of Computing  Spring 2016  Islamabad Campus  0271  

---

Q6. [10pts] Minimize the following DFA. Show the resultant state diagram and transition table.


![State diagram of a DFA with states q0, q1, q2, q3, q4, q5, transitions labeled 0 or 1, q1 and q2 are accepting states (double circles), q5 is also accepting, q0 is start state (arrow pointing to it)](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q0
    q0 --> q1: 0
    q0 --> q2: 1
    q1 --> q1: 0
    q1 --> q3: 1
    q2 --> q2: 1
    q2 --> q4: 0
    q3 --> q5: 0,1
    q4 --> q5: 0,1
    q5 --> q5: 0,1

    note right of q1
        q1 and q2 are accepting states (double circles)
    end note

    note right of q5
        q5 is also an accepting state
    end note

    note left of q0
        q0 is the start state (arrow pointing to it)
    end note
```

- States: q0 (start), q1, q2, q3, q4, q5
- Accepting states: q1, q2, q5 (indicated by double circles)
- All transitions are labeled with 0 or 1 as shown in the diagram
- q5 has a self-loop for both 0 and 1

</details>


|   | 0     | 1     |
|---|-------|-------|
| q0 | q1    | q2    |
| q1 | q3    | q4    |
| q2 | q4    | q3    |
| q3 | q5    | q5    |
| q4 | q5    | q5    |
| q5 | q5    | q5    |
