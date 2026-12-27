# 2022-sessional-1

# National University
of Computer & Emerging Sciences Peshawar Campus

Program:  
Semester: Fall-2022  
Time Allowed: 1 hour  
Course: CS3005 Theory of Automata  

Examination: Sessional-1  
Total Marks: 20 Weightage: 20  
Date: Saturday Sep. 2022  
Instructor Name: Dr. Nouman  

---

**NOTE:** Attempt all questions. In case of an ambiguity in a question, make an assumption, write your assumption and carry on with the question.

---

**1.** Construct a TG corresponding to the regular expression $(a+b)^* (aa+bb) (a+b)^*$ (Marks 4)  
Note: Explicitly mark the initial and final states.

**2.** Write a regular expression corresponding to the TG given below. Show all the steps in detail. (Marks 4)  


![State diagram with states q1, q2, q3, q4 and transitions labeled a, b](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
stateDiagram-v2
    [*] --> q1
    q1 --> q2: a
    q1 --> q1: b
    q2 --> q2: a
    q2 --> q3: b
    q3 --> q1: b
    q3 --> q4: a
    q4 --> q2: a
    q4 --> q3: b
    q4 : accept
```

- Start state: `q1` (indicated by incoming arrow from `[*]`)
- Accept state: `q4` (double circle)
- All transitions are labeled with `a` or `b` as shown in the diagram.

</details>


Note: Show all the steps, intermediate results and clearly write the final answer

**3.** Draw a FA for the regular expression $(aa)(a+b)^*(bb)$. (Marks 4)  
Note: Make sure you take care of all the possibilities and clearly mark the initial and final states.

**4.** Draw an FA which recognizes all words containing 000 or 111 defined over the language $\Sigma\{0,1\}$ (Marks 4)  
Note: Make sure you take care of all the possibilities and clearly mark the initial and final states.

**5.** Write a regular expression defined over $\Sigma\{a,b,c\}$ ending on 'aa'. (Marks 4)  
Note: Pay special attention to the alphabets in the languages.
