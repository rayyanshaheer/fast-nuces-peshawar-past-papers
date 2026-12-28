# 2025-fall-final

National University of Computer & Emerging Sciences  
Peshawar Campus  

---

**Theory of Automata (CS3005)**  
**Final Exam**  
Date: December 23, 2025  
Total Time (hrs): 3 (09:30 AM – 12:30)  
Course Instructor: Dr. Najmul Hassan  
Total Marks: 100  

---

**Note:** Do not write answers below this line.

---

**CLO 1:** Explain, differentiate, and manipulate concepts in automata theory and formal languages, including formal descriptions of regular and context-free languages, finite automata, regular expressions, and Turing machines.

---

**Q1 (20 Marks) — Regular Expressions and DFA Design**  
(4+4+4+4+4)  

Given alphabet set $\Sigma = \{a, b\}$, write Regular Expression and draw DFA for the following languages:  

(a) $L_1$ where words must not contain the substring $ab$  

(b) $L_2$ where words must start in $ba$ and end in $bb$  

(c) $L_3$ where words must have even number of $a$'s  

(d) $L_4$ where each occurrence of $a$ must be followed by $bb$  

(e) $L_5$ where words must start and end in different letters  

---

**Q2 (20 Marks) — Turing Machine Design**  
(5+5+5+5)  

Design Turing machines for the following languages/functions:  

(a) Equal language (words with equal number of $a$'s and $b$'s)  

(b) A function where input is any binary number $n$ and output must be $8n + 1$  

(c) $L = \{a^n b^n c^n \mid n \geq 0\}$  

(d) Even-length palindromes over alphabet $\Sigma = \{a, b\}$

<!-- page 2 -->

CLO 2: Design and transform between equivalent formal models of computation, including regular expressions, finite automata (DFA/NFA), context-free grammars, and Turing machines.

Q2 (20 Marks) — Context-Free Grammar Design  

(a) Convert the NFA given in the figure to DFA  


![NFA with states -1, 2, +3; transitions: self-loop 'a' on -1; 'a' from -1 to 2; 'b' from 2 to +3; 'a' from +3 to 2; state +3 is accepting](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> -1
    -1 --> 2: a
    -1 --> -1: a
    2 --> +3: b
    +3 --> 2: a
    +3 : accepting
```

- State `-1` has a self-loop labeled `a`.
- State `+3` is marked as accepting (double circle).
- Transitions: `a` from `-1` to `2`, `b` from `2` to `+3`, `a` from `+3` to `2`.
- The diagram represents a Non-Deterministic Finite Automaton (NFA).

</details>


Figure 1: Figure for NFA to DFA Conversion  

(b) Prove that regular languages are closed under subtraction and Kleen Closure.

CLO 3: Apply rigorous mathematical methods to prove properties of languages, grammars, and automata.

Q4 (20 Marks) — Prove Context-Free Properties via Grammar Construction  
(5+5+5+5)  
For each language below, prove that it is context-free by constructing a CFG that generates it. For each grammar, provide:  

- The production rules  
- A brief explanation of how the grammar works  
- A sample derivation for one string in the language  

(a) $L_1 = \{a^n b^m \mid n > m \geq 0\}$  
Show how your grammar ensures more a's than b's  

(b) $L_2 = \{w \mid w = w^R\}$ (palindromes)  
Demonstrate a derivation for the string "ababa"  

(c) $L_3 = \{a^i b^j c^k \mid i = j \text{ or } j = k\}$  
Explain how your grammar handles both conditions (i=j or j=k)  

Page 2/3

<!-- page 3 -->

(d) $L_4 = \text{(unequal number of } a\text{'s and } b\text{'s)}$

Justify why your grammar cannot generate strings with equal $a$'s and $b$'s

---

**Q5 (20 Marks) — Demonstrate Language Acceptance via PDA Construction**  
$(5+5+5+5)$

For each language below, show that it is context-free by designing a PDA that accepts it.

(a) $L_1 = \{a^n b^n \mid n \geq 0\}$

Trace the PDA execution for the string "aaabbb" showing stack contents at each step

(b) $L_2 = \{w \mid w = w^R, w \in \{a,b\}^*\}$ (palindromes)

Explain how your PDA determines the middle of the input string

(c) $L_3 = \{a^i b^j \mid i \neq j\}$

Verify that your PDA rejects "aabb" by showing the execution trace

(d) $L_4 = \{a^n b^m c^m d^n \mid n,m \geq 1\}$

<!-- page 4 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

**Theory of Automata (CS3005)**  
**Final Exam**  

Date: 22nd Dec 2025  
Course Instructor(s): Dr. Bilal Jan  
Total Time (Hrs): 3  
Total Marks: 50  
Total Questions: 6  

Roll No  
Section  
Student Signature  


Attempt all the questions.  

---

**CLO #1: Explain, differentiate, and manipulate concepts in automata theory and formal languages, including formal descriptions of regular and context-free languages, finite automata, regular expressions, and Turing machines.**

---

**Q1: Given alphabet set Σ={a,b}, write Regular Expression and draw DFA for the following languages**  
[2+2+2+2+2 = 10 marks]  

i. L1 where words must not contain the substring ab  
ii. L2 where words must start in ba and ends in bb  
iii. L3 where words must have even number of a’s.  
iv. L4 where each occurrence of a must be followed by bb  
v. L5 where words must start and end in different letters  

**CLO#1**

---

**Q2: Explain Turing Machine shortly (only the notation, basic building blocks, and the type of problems solved by a TM).**  

**Design a Turing Machine that reads an input binary string and writes a compressed output.**  
The TM does compression where the first consecutive three 1’s are converted to a single output symbol W, and three 0’s are converted to Z. All other binary input is written as it is.  
[Marks 2+6 = 8]  

**Input:** 0101000101111   **Output:** 0101Z10W1  
**Input:** 0001110111101   **Output:** ZW0W01  

Write down all variations of the tape when the input 0001110111101 is processed by the TM.  

---

**CLO #2: Design and transform between equivalent formal models of computation, including regular expressions, finite automata (DFA/NFA), context-free grammars, and Turing machines.**

---

**Q3: Write/Design the required machines for the following languages. [3+3 = 6 Marks]**  

i. Construct a Moore machine that detects the pattern “abba” in a given input string drawn from the alphabet set Σ={a,b} having R.E as (a+b)(a+b)*  
Example: ababbababbab should output as 000001000010  

ii. Design a Mealy machine that accepts all strings made from the alphabet set Σ={H,T} satisfying the regular expression R.E (H+T)*TT  
Accepted strings:  
THHT → 0001  
HHHTHTT → 00001001  
TT → 01  
Not accepted strings:  
HTHTHT → 000000  
THT → 0100  
HTHT → 0000  

[An accepted string is any word that the machine gives a 1 at the last output symbol]  

---

Spring 2024  
Department of Computer Science

<!-- page 5 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

---

**CLO # 2:**  

**Q4: Convert the given ε-NFA to an equivalent DFA.** [6 marks]  


![ε-NFA diagram with states q0, q1, q2 and transitions labeled a, b, ε](assets/fig_p05_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q0
    q0 --> q1: ε
    q1 --> q2: a
    q0 : q0
    q1 : q1
    q2 : q2
    q0 --> q0: b
    q1 --> q1: b
    q2 --> q2: a
```

- States: q0, q1, q2 with self-loops labeled 'b' on q0 and q1, and 'a' on q2.
- Transitions: ε from q0 to q1, 'a' from q1 to q2.
- Start state: q0 (indicated by incoming arrow from [*]).
- No explicit accept state marked in diagram.

</details>
  

| State | a     | b     | ε     |
|-------|-------|-------|-------|
| q0    | q0    | —     | q1    |
| q1    | q3    | q3    | —     |
| q2    | q2    | q2    | —     |

*Note: Write down all the steps.*

---

**CLO # 3: Apply rigorous mathematical methods to prove properties of languages, grammars, and automata**

**Q5: Write CFGs for the following languages** [part A 6 marks & part B 4 marks total = 10 marks]  

**A)**  
i. G1 where words must be of even length drawn from alphabet set Σ={a,b} without any other restriction.  
ii. G2 where words must follow the pattern b^n a^m ∀ n≥1  
iii. G3 where words must follow the pattern a^n b^m c^k ∀ n,m,k≥1 and k=m+n  
iv. G4 where words must follow the pattern a^n b^m c^k ∀ n,m,k≥1 and n=m+k+1  

**B)**  
Explain Left Most Derivation and Right Most Derivation with an example [you can consider any of the above CFGs when giving an example of LMD or RMD].

---

**CLO # 3: Apply rigorous mathematical methods to prove properties of languages, grammars, and automata**

**Q6:** [10 marks]  
i. Design Push Down Automata for the following language:  
L = WcW^Rc where word W follows the R.E (a+b)* and the alphabet set is Σ={a,b,c}  
Give full description of the state diagram, stack status for all moves of the accepted input string bacabc  

ii. Use Pumping lemma to prove that the language a^n b^n c^n is not context free language.

---

******************************Good Luck******************************  

Spring 2024  
Department of Computer Science
