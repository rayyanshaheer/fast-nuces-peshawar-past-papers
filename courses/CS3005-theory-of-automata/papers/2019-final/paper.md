# 2019-final

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BSCS  
**Semester:** Fall-2019  
**Time Allowed:** 3 hours  
**Course:** Theory of Automata  
**Examination:** Final  
**Total Marks:** 60  
**Weightage:** 40%  
**Date:** Wednesday, December 18, 2019  
**Instructor Name:** Shakir  

---

**NOTE:** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question.

---

## 1. Define the following languages using any mathematical model (descriptive, recursive, regular expression, machines, grammar) other than given below along with 10 words of each. [3+5+4 marks]

### (a)

![Finite automaton diagram with states: start state (-), middle state, accepting state (+), and transitions labeled a, b](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> S1
    S1 --> S2: a, b
    S2 --> S3: a, b
    S2 --> S4: a
    S2 --> S5: b
    S3 --> S2: a
    S4 --> S2: a, b
    S5 --> S2: a, b
    S3 : +
```

- Start state is labeled `[*]` (initial state) transitioning to state `S1` (labeled `-`).
- State `S2` is the central state with self-loops and transitions to `S3` (accepting state, labeled `+`) and `S4`, `S5`.
- All transitions are labeled with `a`, `b`, or both, as shown in the diagram.

</details>


### (b)
$ S \rightarrow aSa \mid aSb \mid bSa \mid bSb \mid a \mid b $

### (c)

![Flowchart diagram with START, HEAD, READ, REJECT, ACCEPT nodes and transitions labeled a, b, λ](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    START --> READ1
    READ1 -->|b| READ1
    READ1 -->|a| READ2
    READ1 -->|λ| REJECT1
    READ2 -->|b| READ2
    READ2 -->|a| READ3
    READ2 -->|λ| REJECT2
    READ3 -->|a,b| READ3
    READ3 -->|λ| ACCEPT
```

- The diagram represents a finite automaton or state machine with three `READ` states, each acting as a decision node.
- `START` initiates the process, and `ACCEPT` is the final accepting state.
- `REJECT` states are terminal and indicate failure; transitions labeled `λ` (lambda) denote epsilon moves or empty transitions.

</details>


---

## 2. Associate a regular expression $ r $ with finite deterministic automaton $ M = (Q, \Sigma, \delta, i, F) $ over $ \Sigma $ denoting the same language as that accepted by $ M $ illustrating your answer by constructing such a regular expression $ r $ when $ M $ is the finite deterministic automaton with

- $ Q = \{q1, q2, q3\} $
- $ \Sigma = \{0, 1\} $
- $ i $ (Initial state) = $ q1 $
- $ F $ (Final State) = $ \{q3\} $

and with transition function $ \delta $ defined by the table

|       | 0   | 1   |
|-------|-----|-----|
| q1    | q2  | q3  |
| q2    | q3  | q2  |
| q3    | q3  | q2  |

<!-- page 2 -->

3. Run the input sequence aabab on the following mealy machine. What are the respective outputs? [5 marks]


![Mealy machine with states q₀/1, q₁/0, q₂/1 and transitions labeled with input/output pairs](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q0/1
    q0/1 --> q1/0: a
    q0/1 --> q2/1: b
    q1/0 --> q0/1: b
    q1/0 --> q2/1: a
    q2/1 --> q1/0: a
    q2/1 --> q2/1: b
    q1/0 --> q1/0: a
    q2/1 --> q1/0: b
```

- The diagram represents a Mealy machine with states labeled `q0/1`, `q1/0`, `q2/1` (state/output).
- Transitions are labeled with input symbols `a` or `b`.
- The machine starts at `q0/1` (implied initial state).
- Note: There is a self-loop on `q2/1` labeled `b`, and a transition from `q1/0` to `q1/0` labeled `a` (self-loop). Also, `q2/1` has an edge to `q1/0` labeled `a`, and `q1/0` has an edge to `q2/1` labeled `a`. The diagram includes a cross-edge from `q0/1` to `q2/1` labeled `b`, and from `q0/1` to `q1/0` labeled `a`.

</details>


4. State the Pumping Lemma and explain how it is used to prove that the language {a^n b^n | n > 0} [4+6]  

   (a) is non-regular language?  

   (b) is non-context free?

5. Convert the following Context Free Grammar into Chomsky Normal Form. [6]  
   S → ABS | ε  
   A → xyz | ε  
   B → wB | v

6. Consider the grammar below for roman numerals, with terminals {c, l, x, v, i}. c = 100, l = 50, x = 10, v = 5, i = 1. Notice that underline lowercase characters here to represent the numerals, to distinguish them from the non-terminals. Is this grammar ambiguous for 47: “xlvii”? [6 marks]  
   S → xTU | lX | X  
   T → ε | l  
   X → xX | U  
   U → iV | vI | I  
   Y → x | v  
   I → i | ε

7. Generate aaabbbccc from the following unrestricted grammar [6 marks]  
   1. S → ABCS  
   2. S → TC  
   3. CA → AC  
   4. BA → AB  
   5. CB → BC  
   6. CTC → TCc  
   7. TC → TB  
   8. BTB → TBb  
   9. TB → TA  
   10. ATA → TAa  
   11. TA → ε

8. Trace the execution chains of abaaba strings on given Turing machine. [8 marks]  
   
![Turing machine state diagram with states 1 to 13, transitions labeled with (symbol, write, direction) and START/HALT nodes](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> 1
    1 --> 2: (a,A,R)\n(b,B,R)
    2 --> 3: (a,a,R)\n(b,b,R)
    3 --> 3: (a,a,R)\n(b,b,R)
    3 --> 4: (a,a,L)\n(X,X,L)\n(Y,Y,L)
    4 --> 5: (b,Y,L)\n(a,X,L)
    5 --> 6: (b,b,L)\n(a,a,L)
    6 --> 1: (A,A,R)\n(B,B,R)
    6 --> 6: (a,a,L)\n(b,b,L)
    5 --> 7: (A,A,L)\n(B,B,L)
    7 --> 7: (A,A,L)\n(B,B,L)
    7 --> 8: (#,#,R)
    8 --> 9: (*,*,R)\n(A,A,R)\n(B,B,R)
    8 --> 10: (B,#,R)
    8 --> 11: (B,#,R)
    8 --> 12: (A,#,R)
    8 --> 13: (*,*,R)
    9 --> 9: (*,*,R)\n(A,A,R)\n(B,B,R)
    9 --> 11: (Y,*,L)
    10 --> 10: (*,*,R)\n(A,A,R)\n(B,B,R)
    10 --> 12: (X,*,L)
    11 --> 11: (*,*,L)\n(B,B,L)\n(A,A,L)
    12 --> 12: (B,B,L)\n(*,*,L)\n(A,A,L)
    13 --> 13: (*,*,R)
    13 --> [*]: (∆,∆,R)
```

- States 1 to 13 represent Turing machine states; START and HALT are terminal states.
- Transitions are labeled with (read_symbol, write_symbol, direction), e.g., (a,A,R) means read 'a', write 'A', move right.
- Self-loops on states 3, 6, 7, 9, 10, 11, 12, 13 indicate repeated transitions under specified conditions.

</details>
