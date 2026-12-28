# 2023

**Program:** CS  
**Semester:** Fall-2023  
**Time Allowed:** 3 hours  
**Course:** Theory of Automata  
**Examination:** Final  
**Total Marks:** 75  
**Weightage:** 50%  
**Date:** 29th December, 2023  
**Instructor:** Sanaa Jeehan  

---

**NOTE:** Attempt all questions.  
If there is some rough work with a question, that should be done on the same page on a side. That rough work might get you some marks.  
In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question.

---

## Question #1

a) Can a Palindrome be termed as a Regular Language? Why or why not? Justify your answer with an example.

b) How is a regular language accepted or rejected generally? How do we accept or reject it using an automata?

c) Give an example of a Deterministic Finite State Automata (DFA) that accepts no language.

[Time: 15 Minutes, CLO 1, 4 + 3 + 3 Marks]

---

## Question #2

a) Let $ A = \{01, 11\} $ and $ B = \{01, 11, 111\} $. Show that $ A^* $ and $ B^* $ are not equal. Also show that $ A^* \subset B^* $.

b) Define the language Arithmetic Expression recursively. This language shall contain the operations Plus (+), Minus (-), divide (/) and Multiply (×). Example word of this language can be “9 + 4 / 3”.

[Time: 15 Minutes, CLO 1, 5 + 5 Marks]

---

## Question #3

Construct a DFA for each of the following descriptions.

a) A language defined over the alphabet $ \Sigma = \{a, b, c\} $ that contains even number of 'a' and always ends on 'b'.

b) A language defined over the alphabet $ \Sigma = \{a, b\} $ that does not contain the substring 'aaba'.

[Time: 25 Minutes, CLO 2, 6 + 6 Marks]

---

## Question #4

a) Convert the following Transition Graph - TG to Regular Expression – RE using the state elimination method.


![Transition Graph with states q0, 1, 2, 3, qf and transitions labeled with Λ, a+b, a, b](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q0
    q0 --> 1: Λ
    1 --> 2: a+b
    2 --> 1: b
    2 --> 2: a
    2 --> qf: Λ
    2 --> 2: b
    qf : qf
```

- States: `q0`, `1`, `2`, `qf` (accept state, double circle).
- Transitions: `Λ` (epsilon) from `q0` to `1`, and from `2` to `qf`.
- Self-loops on `2` for `a` and `b`.
- Edge from `2` to `1` labeled `b`.
- Edge from `1` to `2` labeled `a+b`.
- `qf` is the final state, indicated by double circle.

</details>


- State q0 has an incoming Λ-edge from outside.
- q0 → 1 via Λ.
- 1 → 2 via a+b.
- 2 → qf via Λ.
- 2 → 2 via a.
- 2 → 3 via b.
- 3 → 2 via a.
- 3 → 1 via b.
- qf is a final state (double circle).

<!-- page 2 -->

b) Convert the following Non-Deterministic Finite Automata – NFA to DFA.


![NFA diagram with states q₀, q₁, q₂ and transitions labeled 0, 1](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q0
    q0 --> q1: 1
    q1 --> q2: 0
    q2 --> q1: 1
    q0 --> q0: 0
    q1 --> q1: 0,1
    q2 --> q2: 0,1
    q2 : [*]
```

- Start state: `q0` (indicated by incoming arrow from `[*]`)
- Accept state: `q2` (double circle)
- All transitions are directed and labeled with input symbols (0 or 1) as shown in the diagram.

</details>


[Time: 20 Minutes, CLO 3, 4 + 4 Marks]

---

**Question #5**

a) A Moore Machine is a Generator. However, it can be used as a Recognizer machine if required. Considering $\Sigma = \{a, b, c\}$, construct a Moore Machine that can be used to recognize a triple word, i.e. aaa, bbb or ccc. Write your assumptions clearly, and mention what will be the output when a triple word is recognized.

b) Transform the following Mealy Machine into an equivalent Moore Machine (of course, we have to ignore the first output of the Moore Machine).


![Mealy Machine diagram with states q₁, q₂, q₃, q₄ and transitions labeled with input/output pairs like a/1, b/0](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q1
    q1 --> q1: a/1
    q1 --> q2: b/0
    q2 --> q4: a/1, b/1
    q4 --> q3: a/0
    q3 --> q2: a/1
    q3 --> q3: b/1
    q4 --> q1: b/1
```

- Start state: `q1` (indicated by incoming arrow from `[*]`)
- All transitions are labeled with input/output pairs (e.g., `a/1` means input `a` produces output `1`)
- States: `q1`, `q2`, `q3`, `q4` — no explicit accept states marked, but `q3` has a self-loop for `b/1` and is part of a cycle.

</details>


[Time: 25 Minutes, CLO 3, 5 + 5 Marks]

---

**Question #6**

a) Convert the following Context Free Grammar – CFG to its equivalent Chomsky’s Normal Form – CNF. Write each step clearly.

$$
\begin{aligned}
S &\to aXbX \\
X &\to aY \mid bY \mid \varepsilon \\
Y &\to X \mid c
\end{aligned}
$$

b) Construct a Pushdown Automata – PDA for the CFG converted to its CNF form in part (a).

[Time: 25 Minutes, CLO 4, 6 + 6 Marks]

---

**Question #7**

a) Is the following grammar ambiguous? Support your answer with solved example.

$$
\begin{aligned}
S &\to aB \mid ab \\
A &\to AB \mid a \\
B &\to Abb \mid b
\end{aligned}
$$

b) Design a Turing Machine that accepts the language Odd – Odd defined over the $\Sigma = \{a, b\}$, i.e. a string will be accepted only if the number of ‘a’ and ‘b’ in that string is odd.

[Time: 25 Minutes, CLO 4, 5 + 8 Marks]
