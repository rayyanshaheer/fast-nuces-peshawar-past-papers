# final

**Program:**  
**Semester:** Fall-2017  
**Time Allowed:** 3 hours  
**Course:** CS301 (Theory of Automata)  
**Examination:** FINAL  
**Total Marks:** 50  
**Weightage:** 50  
**Date:** December 15, 2017  
**Instructor Name:** Shakir  

---

**NOTE:** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question. Consider the default alphabet $\Sigma = \{a, b\}$.

---

### 1. Write Descriptive definition and RE for the following DFA. (4+4 point, 15+15 minutes)

#### 1.1


![DFA with states A, B, C, D; A is start state; D is final state; transitions: A→C on 1, A→B on 0, C→D on 0, B→D on 1, D→D on 0,1](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> A
    A --> C: 1
    A --> B: 0
    C --> D: 0
    B --> D: 1
    D --> D: 0,1
    D : final
```

- Start state: A (indicated by incoming arrow from [*])
- Final state: D (double circle)
- All transitions are directed with explicit input symbols (0 or 1) as labels.

</details>


#### 1.2


![DFA with start state ε; states 0, 1, 00, 01, 10, 11; 00 is final state; transitions: ε→0 on 0, ε→1 on 1, 0→00 on 0, 0→01 on 1, 1→10 on 0, 1→11 on 1, 00→00 on 0, 00→01 on 1, 01→10 on 0, 01→11 on 1, 10→00 on 0, 10→01 on 1, 11→10 on 0, 11→11 on 1](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> ε
    ε --> 0: 0
    ε --> 1: 1
    0 --> 00: 0
    0 --> 01: 1
    1 --> 10: 0
    1 --> 11: 1
    00 --> 00: 0
    00 --> 01: 1
    01 --> 10: 0
    01 --> 11: 1
    10 --> 00: 0
    10 --> 01: 1
    11 --> 10: 0
    11 --> 11: 1

    note right of 00
        00 is the final (accepting) state.
    end note

    note right of ε
        Start state is ε.
    end note
```

- Start state: ε (with incoming arrow from [*])
- Accepting state: 00 (double circle)
- All transitions are labeled with input symbols (0 or 1)
- States: ε, 0, 1, 00, 01, 10, 11

</details>


---

### 2. Draw a DFA or NFA accepting the set of strings over an alphabet $\{0,1,2,\dots,9\}$ such that the final digit has not appeared before. (5 points, 15 minutes)

---

### 3. Give an algorithm to tell, for two regular languages $L$ and $M$ over the alphabet $\{0,1\}$, whether there is a string from this same alphabet that is in neither $L$ nor $M$. (3 point, 5 minutes)

<!-- page 2 -->

4. Convert the following NFA to a DFA (4 points, 10 minutes)


![NFA diagram with states p, q, r, s, transitions labeled 0,1, and s as accepting state](assets/fig_p02_01.png)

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
    s : [accepting state]
```

- Start state: `p` (indicated by incoming arrow from `[*]`)
- Accepting state: `s` (double circle)
- All transitions are deterministic in this diagram (no ε-transitions or multiple edges for same input)

</details>


5. Let $ L = \{ 0^n 1^{2n} \mid n > 1 \} $. Show that $ L $ is not regular. (5 points, 10 minutes)

6. Generate a parse tree for ‘00011’ using the following grammar: (3 points, 10 minutes)

$$
\begin{aligned}
S &\to A \mid B \\
A &\to 0A \mid \lambda \\
B &\to 0B \mid 1B \mid \lambda
\end{aligned}
$$

7. Give a context-free grammar for: (3+3 points, 15+15 minutes)

7.1 $ L = \{ x \cdot y \in \{a, b\}^* \mid y = \text{rev } x \} $ e.g. aa, bb, aaaa, abba, baab, bbbb ...

7.2 $ \{ w \mid w \text{ starts and ends with the same symbol} \} $

8. Convert the following CFG into CNF: (6 points, 10 minutes)

$$
\begin{aligned}
S &\to 0A0 \mid 1B1 \mid BB \\
A &\to C \\
B &\to S \mid A \\
C &\to S \mid \lambda
\end{aligned}
$$

9. Draw a Turing machine accepting the palindromes over {a,b}: that is, all strings $ x \in \{a,b\}^* $ such that $ x = \text{rev } x $. (8 points, 20 minutes)

Hint: Build a machine which repeatedly scans the tape from left to right, trying to match the first input symbol (which is directly replaced by the blank symbol) with the last input symbol (also directly replaced by the blank symbol)

10. Draw a pushdown automata for the following: (5 points, 15 minutes)

$$
\begin{aligned}
S &\to SB \mid AB \\
A &\to CC \\
B &\to b \\
C &\to a
\end{aligned}
$$


![Partially drawn PDA diagram with states, transitions, and stack operations](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Push S] --> B{PDA}
    B --> C[B]
    B --> D[a]
    C --> E[b]
    D --> F[a]
    F --> G[x]
    D --> H[ ]
    H --> B
```

- The diagram represents a Pushdown Automaton (PDA) with a start state labeled "Push S" leading to a decision node "PDA".
- From "PDA", two transitions occur: one to state "B" (labeled with 'S' on the edge) and another to state "a".
- State "B" transitions to state "b", which has a downward arrow (possibly indicating a final or accepting state).
- State "a" transitions to state "a" (self-loop) and also to state "x".
- There is an unlabeled transition from an empty rectangle back to the "PDA" node, suggesting a loop or return path.
- The diagram is incomplete, with an empty rectangle on the right and some unclear annotations.

</details>

<!-- page 3 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** Fall 2018  
**Time Allowed:** 3:00 hour  
**Course:** Theory of Automata  

**Examination:** FINAL  
**Total Marks:** 50  
**Weightage:** 50  
**Date:** January 02, 2018  
**Instructor:** Shakir  

---

**NOTE:** Attempt all questions. In case of any ambiguity write your assumption and continue accordingly.

---

## 1. Write Descriptive Definition or regular expression after writing at least 10 words in canonical form of the following languages: [3+3+3]

### a.

![Finite automaton with states q0, q1, q2 and transitions labeled a, b, 3, 2](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q0
    q0 --> q2: b
    q0 --> q1: a
    q1 --> q1: 3
    q1 --> q2: b
    q2 --> q1: 3
    q2 --> q2: b
```

- q0 is the start state, indicated by the incoming arrow from [*].
- q2 is the accept state, shown with a double circle.
- All transitions are directed and labeled with symbols (a, b, 3). The label "2" on the edge from q2 to q1 appears to be a mislabel or artifact; the visible arrow is labeled "3" in the diagram. The edge from q2 to q1 is labeled "3" in the image, not "2". The label "3" is also present on the self-loop at q1. The label "b" is on the self-loop at q2. The transition from q0 to q2 is labeled "b". The transition from q0 to q1 is labeled "a". The transition from q1 to q2 is labeled "b". The transition from q2 to q1 is labeled "3". The label "2" near the edge from q2 to q1 is likely a misprint or misannotation and should be ignored as per the visual evidence.

</details>


### b.
S → AAB  
A → a|b  
B → aB|bB|λ

### c.

![Pushdown Automaton diagram with START, READ, PUSH, POP, ACCEPT, REJECT states and transitions labeled a, b, x, Δ](assets/fig_p03_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    START[START] --> READ{READ}
    READ -- a --> PUSH_X[ PUSH X ]
    PUSH_X --> READ
    READ -- b --> POP1{POP}
    POP1 -- x --> HEAD2{HEAD}
    HEAD2 -- b --> POP1
    HEAD2 -- a --> REJECT[REJECT]
    READ -- Δ --> POP2{POP}
    POP2 -- x --> ACCEPT[ACCEPT]
    POP2 -- Δ --> HEAD2
    ACCEPT -- Δ --> POP2
    REJECT --> POP2
```

- The diagram represents a Pushdown Automaton with states: START, READ, PUSH_X, POP1, HEAD2, REJECT, POP2, ACCEPT.
- Transitions are labeled with input symbols (a, b, Δ) and stack operations (PUSH X, POP).
- ACCEPT is the final accepting state; REJECT is the rejecting state.
- The stack symbol 'x' is used in POP transitions to indicate matching or consumption.

</details>


---

## 2. Run ‘aabbab’ on the following Machine and write output along with states [4]


![Finite automaton with states q0, q1, q2 and transitions labeled a, b, c, d](assets/fig_p03_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q0
    q0 --> q1: a/d
    q0 --> q2: c/d
    q1 --> q0: b/d
    q1 --> q2: b/d
    q2 --> q0: a/d
    q2 --> q1: c/d
```

- States: q0, q1, q2 (all appear as circular nodes).
- Transitions are labeled with combinations like "a/d", "b/d", "c/d" — likely representing input/output pairs (e.g., on input 'a', output 'd').
- The diagram is a directed graph with bidirectional transitions between states.
- Initial state is marked by an arrow from [*] to q0. No explicit accept states are marked.

</details>


---

Paper Name: Theory of Automata

<!-- page 4 -->

3. Prove that $ L = a^n b^n a^{n+1} $ for $ n=1,2,3 $ is Non-Regular. [5]

4. Draw a parse tree for $ 3 + 4 * 7 $ using grammar of Ruby language [6]

1. PROGRAM → COMPSTMT  
2. COMPSTMT → STMT (TERM EXPR)* [TERM]  
3. STMT → CALL do ['|' [BLOCK_VAR] '|'] COMPSTMT end  
4. | undef FNAME  
5. | alias FNAME FNAME  
6. | STMT if EXPR  
7. | STMT while EXPR  
8. | STMT unless EXPR  
9. | STMT until EXPR  
10. | 'BEGIN' '(' COMPSTMT ')'  
11. | 'END' '(' COMPSTMT ')'  
12. | LHS '=' COMMAND [do ['|' [BLOCK_VAR] '|'] COMPSTMT end]  
13. | EXPR  
14. EXPR → MLHS '=' MRHS  
15. | return CALL_ARGS  
16. | ARG  
17. ARG → LHS '=' ARG  
18. | LHS OP_ASGN ARG  
19. | ARG ':' ARG  
20. | ARG '**' ARG  
21. | PRIMARY  
22. PRIMARY → '(' COMPSTMT ')'  
23. | LITERAL  
24. LITERAL → numeric  
25. | STRING  
26. | REGEXP  

5. Convert the following into Chomsky Normal Form (CNF) [6]  
S → ASB  
A → aAS|a|ε  
B → SbS|a|bb  

6. Draw Push Down Automata for the following: [10]  
S → XB | λ  
A → a  
B → b  
X → AS  

7. Draw a Turing Machine for $ L = \{ anbancn \mid n > 0 \} $ with the following: [10]  
The machine searches for first occurrence of 'a' and replaces with X and then finds first occurrence of 'b' and then finds first occurrence of 'c' and come to backward without any change  
e.g.  
aabbccΔ, XabbccΔ, XabbcΔ, XaXbcc, XaXbecΔ, XaXbXcΔ, XaXbXcΔ, XaXbXcΔ, XaXbXcΔ,  
XaXbXcΔ, XaXbXcΔ, XaXbXcΔ, XaXbXcΔ, XaXbXcΔ, XaXbXcΔ, XaXbXcΔ, ΔXXbXcΔ,  
ΔXXbXcΔ, ΔXXXXcΔ, ΔXXXXcΔ, ΔXXXXXΔ, ΔXXXXXΔ, ΔXXXXXXΔ,  
ΔXXXXXXΔ, ΔXXXXXXΔ, ΔXXXXXXΔ, ΔXXXXXXΔ, ΔXXXXXXΔ, ΔXXXXXXΔ,  
ΔXXXXXXΔ, ΔXXXXXXΔ, ΔXXXXXXΔ, ΔXXXXXXΔ, ΔXXXXXXΔ, ΔXXXXXXΔ, ACCEPT  

Paper Name: Theory of Automata
