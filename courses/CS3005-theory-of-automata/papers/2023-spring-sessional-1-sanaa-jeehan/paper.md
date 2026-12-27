# 2023-spring

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** CS  
**Semester:** Spring-2023  
**Time Allowed:** 1:00 hour  
**Course:** Theory of Automata  
**Examination:** Sessional-I  
**Total Marks:** 40  
**Weightage:** 15%  
**Date:** 11<sup>th</sup> March, 2023  
**Instructor:** Sanaa Jeehan  

---

**NOTE:** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question.

---

## 1. Draw an example of a Deterministic Finite Automata (DFA) having just 1 state, over the alphabet $\Sigma = \{0, 1\}$ that accepts an infinite number of strings.  
[CLO 1: 6 Marks]

## 2. Consider the language defined over $\Sigma = \{a, b\}$ that accepts the strings according to following rule: The string must be of even length if it starts with an 'a', or it must be of odd length if it starts with 'b'.  
a. Write a Regular Expression (RE) for this language.  
[CLO 1, 6 Marks]  

b. Draw a Finite Automata (DFA) for this language.  
[CLO 1, 8 Marks]

## 3. Draw a DFA for the given regular expression.  
RE = (aa + bb)(a+b)\*(bb).  
[CLO 2, 4 Marks]

## 4. Draw a DFA for the language that accepts the strings having odd number of b's where the alphabet is $\Sigma = \{a, b\}$  
[CLO 2, 4 Marks]

## 5. Consider the following DFAs:  

![DFA labeled 'a' with states x1, x2 and transitions labeled 'a', 'b'](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> x1
    x1 --> x1: a
    x1 --> x2: b
    x2 --> x1: a
    x2 --> x2: b
    x2 : accept
```

- State `x1` is the initial state (indicated by incoming arrow from `[*]`).
- State `x2` is the accepting state (double circle).
- Alphabet: {a, b}.
- Transitions: `x1` loops on `a`, goes to `x2` on `b`; `x2` loops on `b`, goes to `x1` on `a`.

</details>
  

![DFA labeled 'b' with states y1, y2, y3 and transitions labeled 'a', 'b'](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> y1
    y1 --> y1: b
    y1 --> y2: a
    y2 --> y1: b
    y2 --> y3: a
    y3 --> y3: a,b
    y3 : accept
```

- The state `y1` has a self-loop labeled `b`.
- The state `y2` transitions to `y1` on input `b` and to `y3` on input `a`.
- The state `y3` is the accepting state (double circle) with a self-loop on inputs `a` and `b`.
- The diagram represents a deterministic finite automaton (DFA) with three states: `y1`, `y2`, `y3`.

</details>
  
a. Construct FA3 = FA1 ∪ FA2 (Union)  
[CLO 2, 6 Marks]  

b. Construct FA4 = FA1 · FA2 (Concatenation)  
[CLO 2, 6 Marks]
