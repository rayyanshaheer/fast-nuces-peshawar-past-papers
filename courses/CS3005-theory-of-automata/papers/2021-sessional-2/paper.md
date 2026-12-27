# 2021-sessional-2

# National University
of Computer & Emerging Sciences Peshawar Campus

Program: BS-CS  
Semester: Fall-2021  
Time Allowed: 1 hour  
Course: Theory of Automata  

Examination: Sessional-II  
Total Marks: 26 Weightage: 15  
Date: 24/11/2021  
Instructor Name: Shakir  

---

**NOTE:** Attempt all questions.

---

## 1. Convert the following Mealy machine to Moore machine.  

![State diagram with states q0, q1, q2 and transitions labeled with input/output pairs](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q0
    q0 --> q1: 1/0
    q0 --> q2: 1/0
    q1 --> q0: 0/1
    q2 --> q0: 0/1
    q1 --> q2: 0/0
    q2 --> q1: 0/0
```

- The diagram represents a Mealy machine with three states: q0, q1, q2.
- q0 is the initial state, indicated by the triangle pointing to it.
- Each transition is labeled with input/output (e.g., "1/0" means input 1 produces output 0).
- The machine is symmetric between q1 and q2 for transitions with input 0.

</details>


## 2. Prove that the language of equal number of a’s and b’s is non-regular or not using pumping lemma and regular properties?  
[4+4]

## 3. Write Context free grammar of the following and derive five word in canonical form.  
[3+3]  

1. Even palindrome = {ε, aa, bb, aaaa, abba, baab, bbbb, ...}  
2. All strings with more a’s than b’s.

## 4. Check whether the following grammar is ambiguous or not for ‘abbabab’ by deriving and drawing parse tree.  
[6]  
S → TbT  
T → aTb | bTa | TT | ε
