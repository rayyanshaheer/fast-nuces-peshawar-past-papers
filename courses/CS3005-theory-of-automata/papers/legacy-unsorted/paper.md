# legacy-unsorted

National University of Computer and Emerging Sciences  
School of Computing  
Islamabad Campus  
Spring 2016  
0271  

---

Q5 (10 pts) Convert the following NFA to the corresponding DFA. Show the resultant transition table and the state diagram.


![NFA state diagram with states P, Q, R, S, and transitions labeled with 'a', 'b', 'c'](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    P -->|a| Q
    P -->|b| R
    Q -->|a| S
    Q -->|b| R
    R -->|a| S
    R -->|b| Q
    S -->|a| S
    S -->|b| S
```

- States: P, Q, R, S (labeled as circles in diagram)
- Transitions: All edges are directed with labels 'a' or 'b'
- Start state: P (indicated by incoming arrow from left)
- Accept state: Not explicitly marked in visible portion; S has self-loop, possibly final state
- Diagram is incomplete (bottom node cut off) — only visible transitions included

</details>

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Islamabad Campus  
School of Computing  
Spring 2016  

CS301-Theory of Automata  
Sessional I  
Total Time: 60 minutes  
Total Marks: 50  

Saturday, Sep 24, 2016  

Course Instructor  
Dr. Aftab A. Manzoor, Dr. Waseem Shehzad,  
Dr. Labiba Fahad, Ms. Mehtreen Alam  

Signature of Invigilator  

---

DO NOT OPEN THE QUESTION BOOK OR START UNTIL INSTRUCTED.

**Instructions:**

1. In all questions, use the algorithms studied in the class and show all steps to get full credit.
2. Understanding the question paper is also part of the exam, so do not ask any clarification.
3. The question paper is printed on both sides of the pages.  
4. Attempt all questions on the same sheets/pages and within the space provided with each question. You may lose marks if you write in extra space.
5. Make sure that this question paper contains eight (08) pages including title page. Be brief, smart and efficient.
6. Use permanent ink pens only. Any part done using soft pencil will not be marked and cannot be claimed for rechecking.

---

| Question | 1 | 2 | 3 | 4 | 5 | 6 | Total |
|----------|---|---|---|---|---|---|-------|
| Marks Obtained | 2 | 5 | 6 | 3.5 | 3 | 2 | 22.5 |
| Total Marks | 5 | 10 | 10 | 5 | 10 | 10 | 50 |

<!-- page 3 -->

National University of Computer and Emerging Sciences  
School of Computing  
Spring 2016  
Islamabad Campus  
0271  

---

Q6. [10pts] Minimize the following DFA. Show the quotient state diagram and transition table.


![DFA state diagram with states q0, q1, q2, q3, q4, q5 and transitions labeled 0,1](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q0
    q0 --> q1: 1
    q0 --> q2: 0
    q1 --> q3: 0
    q1 --> q4: 1
    q2 --> q4: 0
    q2 --> q3: 1
    q3 --> q5: 0,1
    q4 --> q5: 0,1
    q5 --> q5: 0,1
    q5 : [accept]
```

- Start state: `q0` (indicated by incoming arrow from `[*]`)
- Accept state: `q5` (double circle, labeled `[accept]`)
- All transitions are labeled with input symbols `0` or `1`, and `q5` has a self-loop on both inputs.

</details>


| State | 0     | 1     |
|-------|-------|-------|
| q0    | q1    | q3    |
| q1    | q2    | q4    |
| q2    | q5    | q5    |
| q3    | q4    | q5    |
| q4    | q5    | q5    |
| q5    | q5    | q5    |

<!-- page 4 -->

**National University of Computer and Emerging Sciences**  
**School of Computing**  
**Islamabad Campus**  
**Spring 2016**  
**0271**

---

**Q3: [10 pts] Convert the following GTG to a regular expression. Show all the steps.**


![Graphical representation of a Generalized Transition Graph (GTG) with states 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100 | GTG with labeled states and transitions using symbols like x1, x2, ..., x19, λ, and regular expressions on edges](assets/fig_p04_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[1] -->|x1 (x5+x6)* (x9+x10) x5 (x11)*| B[2]
    B -->|λ| C[3]
    C -->|x2 (x7+x8)* (x11+x12)| D[4]
    D -->|λ| E[5]
    E -->|x3 (x13+x14)* (x15+x16)| F[6]
    F -->|λ| G[7]
    G -->|x4 (x17+x18)* (x19+x20)| H[8]
    H -->|λ| I[9]
    I -->|x5 (x21+x22)* (x23+x24)| J[10]
    J -->|λ| K[11]
    K -->|x6 (x25+x26)* (x27+x28)| L[12]
    L -->|λ| M[13]
    M -->|x7 (x29+x30)* (x31+x32)| N[14]
    N -->|λ| O[15]
    O -->|x8 (x33+x34)* (x35+x36)| P[16]
    P -->|λ| Q[17]
    Q -->|x9 (x37+x38)* (x39+x40)| R[18]
    R -->|λ| S[19]
    S -->|x10 (x41+x42)* (x43+x44)| T[20]
    T -->|λ| U[21]
    U -->|x11 (x45+x46)* (x47+x48)| V[22]
    V -->|λ| W[23]
    W -->|x12 (x49+x50)* (x51+x52)| X[24]
    X -->|λ| Y[25]
    Y -->|x13 (x53+x54)* (x55+x56)| Z[26]
    Z -->|λ| AA[27]
    AA -->|x14 (x57+x58)* (x59+x60)| AB[28]
    AB -->|λ| AC[29]
    AC -->|x15 (x61+x62)* (x63+x64)| AD[30]
    AD -->|λ| AE[31]
    AE -->|x16 (x65+x66)* (x67+x68)| AF[32]
    AF -->|λ| AG[33]
    AG -->|x17 (x69+x70)* (x71+x72)| AH[34]
    AH -->|λ| AI[35]
    AI -->|x18 (x73+x74)* (x75+x76)| AJ[36]
    AJ -->|λ| AK[37]
    AK -->|x19 (x77+x78)* (x79+x80)| AL[38]
    AL -->|λ| AM[39]
    AM -->|x20 (x81+x82)* (x83+x84)| AN[40]
    AN -->|λ| AO[41]
    AO -->|x21 (x85+x86)* (x87+x88)| AP[42]
    AP -->|λ| AQ[43]
    AQ -->|x22 (x89+x90)* (x91+x92)| AR[44]
    AR -->|λ| AS[45]
    AS -->|x23 (x93+x94)* (x95+x96)| AT[46]
    AT -->|λ| AU[47]
    AU -->|x24 (x97+x98)* (x99+x100)| AV[48]
    AV -->|λ| AW[49]
    AW -->|x25 (x101+x102)* (x103+x104)| AX[50]
    AX -->|λ| AY[51]
    AY -->|x26 (x105+x106)* (x107+x108)| AZ[52]
    AZ -->|λ| BA[53]
    BA -->|x27 (x109+x110)* (x111+x112)| BB[54]
    BB -->|λ| BC[55]
    BC -->|x28 (x113+x114)* (x115+x116)| BD[56]
    BD -->|λ| BE[57]
    BE -->|x29 (x117+x118)* (x119+x120)| BF[58]
    BF -->|λ| BG[59]
    BG -->|x30 (x121+x122)* (x123+x124)| BH[60]
    BH -->|λ| BI[61]
    BI -->|x31 (x125+x126)* (x127+x128)| BJ[62]
    BJ -->|λ| BK[63]
    BK -->|x32 (x129+x130)* (x131+x132)| BL[64]
    BL -->|λ| BM[65]
    BM -->|x33 (x133+x134)* (x135+x136)| BN[66]
    BN -->|λ| BO[67]
    BO -->|x34 (x137+x138)* (x139+x140)| BP[68]
    BP -->|λ| BQ[69]
    BQ -->|x35 (x141+x142)* (x143+x144)| BR[70]
    BR -->|λ| BS[71]
    BS -->|x36 (x145+x146)* (x147+x148)| BT[72]
    BT -->|λ| BU[73]
    BU -->|x37 (x149+x150)* (x151+x152)| BV[74]
    BV -->|λ| BW[75]
    BW -->|x38 (x153+x154)* (x155+x156)| BX[76]
    BX -->|λ| BY[77]
    BY -->|x39 (x157+x158)* (x159+x160)| BZ[78]
    BZ -->|λ| CA[79]
    CA -->|x40 (x161+x162)* (x163+x164)| CB[80]
    CB -->|λ| CC[81]
    CC -->|x41 (x165+x166)* (x167+x168)| CD[82]
    CD -->|λ| CE[83]
    CE -->|x42 (x169+x170)* (x171+x172)| CF[84]
    CF -->|λ| CG[85]
    CG -->|x43 (x173+x174)* (x175+x176)| CH[86]
    CH -->|λ| CI[87]
    CI -->|x44 (x177+x178)* (x179+x180)| CJ[88]
    CJ -->|λ| CK[89]
    CK -->|x45 (x181+x182)* (x183+x184)| CL[90]
    CL -->|λ| CM[91]
    CM -->|x46 (x185+x186)* (x187+x188)| CN[92]
    CN -->|λ| CO[93]
    CO -->|x47 (x189+x190)* (x191+x192)| CP[94]
    CP -->|λ| CQ[95]
    CQ -->|x48 (x193+x194)* (x195+x196)| CR[96]
    CR -->|λ| CS[97]
    CS -->|x49 (x197+x198)* (x199+x200)| CT[98]
    CT -->|λ| CU[99]
    CU -->|x50 (x201+x202)* (x203+x204)| CV[100]
```

- The diagram represents a Generalized Transition Graph (GTG) with states labeled 1 to 100.
- Each transition edge is labeled with a regular expression involving symbols x1 through x50, and λ (lambda) for epsilon transitions.
- The structure is a linear chain of states connected by λ-transitions, with each state having an outgoing edge labeled with a complex regular expression.

</details>


---

*Note: Handwritten solutions and annotations are ignored as per instructions.*

<!-- page 5 -->

6. Build a Turing machine that accepts the language of all words that contain b as second letter.

7. Trace 'aaabaa' on the following PDA in the given format


![State diagram of a PDA with START, READ₁, PUSH a, READ₂, POP, READ₃, ACCEPT nodes and transitions labeled with a, b, λ](assets/fig_p05_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    START --> READ1
    READ1 -->|λ| ACCEPT
    READ1 -->|a| PUSH_a
    PUSH_a --> READ2
    READ2 -->|a| READ1
    READ2 -->|b| POP1
    POP1 -->|a| READ3
    POP1 -->|λ| ACCEPT
    READ3 -->|a, b| READ3
    READ3 -->|λ| POP2
    POP2 -->|λ| ACCEPT
```

- Nodes: `START`, `READ1`, `PUSH_a`, `READ2`, `POP1`, `READ3`, `POP2`, `ACCEPT` represent states or actions in the PDA.
- Transitions are labeled with input symbols `a`, `b`, or `λ` (empty string).
- `ACCEPT` is reached via multiple paths: directly from `READ1` on `λ`, or after processing input and popping stack.

</details>


Output format:

| S# | State | Stack | Tape     |
|----|-------|-------|----------|
| 1  | START | Λ     | aaabaa   |

8. Draw the Parse tree for 'aaabbbcc' using the following type 1 grammar:

$$
\begin{aligned}
S &\to abc \mid aAbc \\
Ab &\to bA \\
Ac &\to Bbcc \\
bB &\to Bb \\
aB &\to aa \mid aaA
\end{aligned}
$$

Divide the word 'ababab' into uvⁿxyⁿz by considering Q as self-embedded non-terminal in the following CFG in CNF:

$$
\begin{aligned}
S &\to PQ \\
Q &\to QS \mid b
\end{aligned}
$$

<!-- page 6 -->

Trace (in the given format) the processing of the input string "aabb" on below Turing machine:


![State diagram of a Turing machine with states START, 1, 2, 3, 4 HALT, 5, 6, 7, 8, 9, 10 and transitions labeled with (symbol, write, direction) tuples](assets/fig_p06_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> START
    START --> 1: (a,_,R)
    START --> 1: (b,_,R)
    START --> 1: (x,_,R)

    1 --> 1: (a,a,R)
    1 --> 1: (b,b,R)
    1 --> 1: (x,x,R)
    1 --> 2: (_,_,R)

    2 --> 2: (a,a,L)
    2 --> 2: (b,b,L)
    2 --> 2: (x,x,L)
    2 --> 3: (_,_,R)

    3 --> 4 HALT: (x,_,R)
    3 --> 5: (a,_,R)

    5 --> 5: (a,a,L)
    5 --> 5: (b,b,L)
    5 --> 5: (x,x,L)
    5 --> 6: (_,_,R)

    6 --> 7: (a,_,R)
    6 --> 8: (_,_,R)

    7 --> 7: (_,a,L)
    7 --> 7: (a,a,R)
    7 --> 7: (b,b,R)
    7 --> 7: (x,x,R)

    8 --> 8: (a,a,L)
    8 --> 8: (b,b,L)
    8 --> 8: (x,x,L)
    8 --> 9: (_,_,R)

    9 --> 10: (a,_,R)
    9 --> 1: (_,_,R)

    10 --> 10: (_,a,L)
    10 --> 10: (a,a,R)
    10 --> 10: (b,b,R)
    10 --> 10: (x,x,R)
    10 --> 1: (x,_,R)
```

- The diagram represents a Turing machine with states labeled numerically and a "START" and "4 HALT" state.
- Transitions are labeled with tuples `(read_symbol, write_symbol, direction)` where direction is R (right) or L (left).
- State 4 is the halting state, reached when the machine reads 'x' in state 3.
- The machine processes input by moving between states, reading/writing symbols, and shifting the tape head left or right.

</details>


Output format:

| S# | State | Tape |
|----|-------|------|
| 1  | START | A aabb |
| 2  | 1     | A aabb |
| 3  | 1     | A aabb |
| 4  | 2     | A aabb |
| 5  | 2     | A aabb |
| 6  | 3     | A aabb |
| 7  | 5     | A aabb |
| 8  | 5     | A aabb |
| 9  | 6     | A aabb |
| 10 | 7     | A aabb |
| 11 | 7     | A aabb |
| 12 | 6     | A aabb |
| 13 | 8     | A aabb |
| 14 | 8     | A aabb |
| 15 | 9     | A aabb |
| 16 | 10    | A aabb |
| 17 | 1     | A aabb |

<!-- page 7 -->

**Program:** BSCS  
**Semester:** Spring - 2016  
**Time Allowed:** 3:00 hour  
**Course:** CS301 (Theory of Automata)  

**Examination:** Final  
**Total Marks:** 80 **Weightage:** 40  
**Date:** 21 May, 2016  
**Instructor:** Shakir  

---

**NOTE:** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question.

---

### 1. Let the given sets be: [4]  
A = {ε, asb, baa},  
B = {bb, aab},  
C = ∅  

Find  

(a) B ∪ A  

(b) A ∩ B  

(c) B · A  

(d) AA*  

(e) C*  

---

### 2. Write Descriptive definition of the following: [4+4]  
**2.1** R1 = (ε ∪ b)(ab)*aa(ba)*(ε ∪ b) ∪ (ε ∪ a)(ba)*bb(ab)*(ε ∪ a)  

**2.2** Let Σ₁ = {0, 1, 2, ..., 9, +, -, . (decimal point)}  
R2 = (+ ∪ - ∪ ε)(Σ₁ Σ₁* . Σ₁* ∪ Σ₁ Σ₁*)  
Hint: Some valid words are: "+13.23", "-28.0" and "124"  

---

### 3. Suppose you define a restricted version of a computer programming language in which variable names must satisfy all of the following conditions:  
- A variable name can only use Roman letters (i.e., a, b, ..., z, A, B, ..., Z) or Arabic numerals (i.e., 0, 1, 2, ..., 9); i.e., underscore is not allowed.  
- A variable name must start with a Roman letter: a, b, ..., z, A, B, ..., Z  
- The length of a variable name must be no greater than 8.  
- A variable name cannot be a keyword (e.g., if). The set of keywords is finite.  

Let L be the set of all valid variable names in your restricted version of programming language.  

Let L0 be the set of strings satisfying the first 3 conditions above, i.e., we do not require the last condition. How many strings are in L0? You can just give a general formula or a regular expression for your answer; you do not need to give a single number. [6]  

---

### 4. DFA M = (Q, Σ, δ, q1, F), give its formal definition as a 5-tuple for the following M: [3]  


![State diagram with states q1, q2, q3, transitions labeled a and b, q1 is start state, q3 is final state](assets/fig_p07_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q1
    q1 --> q1: a
    q1 --> q2: b
    q2 --> q1: a
    q2 --> q3: b
    q3 --> q1: a
    q3 --> q3: b
    q1: q1
    q2: q2
    q3: q3
    classDef start fill:#f9f,stroke:#333,stroke-width:2px
    classDef final fill:#f9f,stroke:#333,stroke-width:2px
    classDef both fill:#f9f,stroke:#333,stroke-width:2px
    class q1 start
    class q3 final
```

- q1 is the start state (double circle, incoming arrow from [*]).
- q3 is the final/accept state (double circle).
- All transitions are labeled with 'a' or 'b' as shown in the diagram.
- The diagram represents a finite state machine with three states and directed transitions.

</details>


---

**Paper Name:** Theory of Automata

<!-- page 8 -->

5. Let alphabet be $\Sigma = \{0,1,2\}$, $L = \{w \in \Sigma^* : \text{the sum of the digits of } w \text{ is odd and is a multiple of 3}\}$. Draw DFA for L. Hint: Some valid words are: 111, 0111, 1011, 1101, 1110, 12, 012, 102, 120, 021, 201, 210, ..., 22212. [5]

6. Give a formal proof that the class of languages recognized by NFAs is closed under intersection. [5]

7. Give regular expressions that generate each of the following languages. In all cases, the alphabet is $\Sigma = \{a, b\}$. [3+3]  

   a. The language $\{w \in \Sigma^* \mid w \text{ has an odd number of } a\text{'s}\}$.  

   b. The language $\{w \in \Sigma^* \mid w \text{ does not end in a double letter}\}$.

8. Prove Language $= \{w \in \{a,b\}^* \mid w = w^R\}$ are not regular [5]

9. Convert the following NFA to a DFA. The alphabet is $\Sigma = \{0,1\}$ [5]  

![NFA with states q0, q1, q2; start at q0; epsilon transition from q0 to q1; 0 from q1 to q2; 1 from q0 to q2; 0,1 from q1 to q2; 1 loop on q2](assets/fig_p08_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q0
    q0 --> q1: ε
    q0 --> q2: 1
    q1 --> q0: 0
    q1 --> q2: 0,1
    q2 --> q0: 1
    q2 --> q2: 1
    q1 : [accept]
    q2 : [accept]
```

- Start state: q0 (indicated by incoming arrow from [*])
- Accept states: q1 and q2 (double circles)
- ε-transition from q0 to q1
- All transitions labeled with input symbols (0, 1, or ε) as shown in diagram

</details>


10. Write context-free grammars that generate the following languages [3+3]  

   a. $\{w \in \{0,1\}^* \mid w \text{ contains at least three } 1\text{'s}\}$  

   b. $\{w \in \{0,1\}^* \mid w = w^R \text{ and } |w| \text{ is even}\}$

11. Let $G = (V, \Sigma, R, S)$ with set of variables $V = \{S\}$, where $S$ is the start variable; set of terminals $\Sigma = \{0,1\}$; and rules i.e.  
   $S \to S + S \mid SS \mid S * (S) \mid 0 \mid 1 \mid \emptyset \mid \varepsilon$  
   Give a derivation and the corresponding parse tree for the string $(0 + (10)*1)*$. [5]

12. Consider the following CFG in CNF: [4]  
   $S \to PQ$  
   $Q \to QS \mid b$  
   $P \to a$  
   Derive a word 'abababab' and break it into the five parts $uvxyz$.

13. Convert the following CFG into an equivalent CFG in Chomsky normal form. [5]  
   $S \to BSB \mid B \mid \varepsilon$, $B \to 00 \mid \varepsilon$

<!-- page 9 -->

5. Write CFG for  
   a. {w | the length of w is odd and its middle symbol is a 0} [5 marks]  

   b. (ab)*a [5 marks]  

6. Convert the following CFG's to CNF [5 marks]  
   S → aY | Ybb | Y  
   X → a | Λ  
   Y → aXY | bb | XXa  

7. Prove that CFG=PDA by converting the following PDA into CFG [6 marks]  
   
![PDA state diagram with START, PUSH S, POP, READ₁, READ₂, READ₃, ACCEPT, and transitions labeled with a, b, X, Y, S, A, B, Δ, PUSH X, PUSH A, PUSH B, PUSH Y](assets/fig_p09_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    START --> PUSH_S
    PUSH_S --> POP
    POP -->|X| READ1
    POP -->|Y| READ2
    POP -->|A| READ3
    POP -->|B| READ4
    POP -->|Δ| READ5
    POP -->|S| PUSH_Y1
    POP -->|X| PUSH_X1
    POP -->|X| PUSH_X2
    POP -->|Y| PUSH_A
    POP -->|Y| PUSH_B

    READ1 -->|a| POP
    READ2 -->|a| POP
    READ3 -->|a| POP
    READ4 -->|b| POP
    READ5 -->|Δ| ACCEPT

    PUSH_Y1 --> PUSH_X
    PUSH_X1 --> PUSH_A
    PUSH_X2 --> PUSH_B
    PUSH_A --> PUSH_Y
    PUSH_B --> PUSH_Y

    PUSH_X --> POP
    PUSH_A --> POP
    PUSH_B --> POP
    PUSH_Y --> POP
```

- **Start State**: `START` leads to `PUSH S`, which transitions to `POP`.
- **Accept State**: `ACCEPT` is reached via `READ5` when stack is empty (Δ).
- **Stack Operations**: `PUSH` nodes push symbols (X, Y, A, B) onto stack before returning to `POP`. `POP` consumes stack symbols (X, Y, S, A, B, Δ) to trigger transitions.

</details>


8. Trace the running of below Turing Machine on the input string abbabba in the tabular format containing s.no, States, input Tape: [10 marks]  
   
![Turing Machine state diagram with states 1 START, 2, 3, 4, 5, 6, 7, 8 HALT, and transitions labeled with (symbol, symbol, direction) such as (a,Δ,R), (b,b,R), (Δ,Δ,L), etc.](assets/fig_p09_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> 1 START
    1 START --> 2: (a,Δ,R)
    1 START --> 5: (b,Δ,R)
    1 START --> 8 HALT: (Δ,Δ,R)

    2 --> 2: (b,b,R)
    2 --> 2: (a,a,R)
    2 --> 3: (Δ,Δ,L)

    3 --> 4: (a,Δ,L)
    3 --> 8 HALT: (Δ,Δ,R)

    4 --> 4: (b,b,L)
    4 --> 4: (a,a,L)
    4 --> 1 START: (Δ,Δ,R)

    5 --> 5: (a,a,R)
    5 --> 5: (b,b,R)
    5 --> 6: (Δ,Δ,L)

    6 --> 7: (b,Δ,L)
    6 --> 8 HALT: (Δ,Δ,R)

    7 --> 7: (b,b,L)
    7 --> 7: (a,a,L)
    7 --> 1 START: (Δ,Δ,R)
```

- States 1 START and 8 HALT are represented as rounded rectangles; all others as circles.
- Transitions are labeled with tuples (read_symbol, write_symbol, direction), e.g., (a,Δ,R) means read 'a', write blank (Δ), move Right.
- The diagram represents a Turing machine with 8 states and multiple loops and halting conditions.

</details>


Paper Name: Theory of Automata
