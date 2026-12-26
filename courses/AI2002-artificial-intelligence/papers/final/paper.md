# final

## page_01.jpg (`page_01.jpg`)
_Transcribed by `qwen2.5vl:7b` in 11.2s_

# National University
of Computer & Emerging Sciences Peshawar Campus

| **Student Name:** | **Awais** |
| **Roll No:** | **[REDACTED]** |
| **Program:** | **BSCS** |
| **Semester:** | **FALL - 2015** |
| **Time Allowed:** | **3:00 hour** |
| **Course:** | **COAL** |
| **Examination:** | **FINAL** |
| **Total Marks:** | **50** |
| **Weightage:** | **40** |
| **Date:** | **11-12-2015** |
| **Instructor:** | **M. Tehseen** |

**NOTE:** Attempt all questions.

---

**Q1:** Create a procedure named Difference that subtracts the first argument from the second one. Following is a sample call:
```cpp
push 14 ; Second Argument
push 30 ; First Argument
call Difference ; FAX - 16
```

**Q1:** (b) Create a Swap procedure that will receive two pointer parameters named XPTR and YPTR, which contain the addresses of data to be exchanged.

**Q2:** (a) Write a procedure named Sub_String that will receive Source Offset, Target Offset, StartIndex, and EndIndex, from source array will copy the characters from start index up to end index in the target array.

**Q2:** (b) Elaborate the output of the following code.
```cpp
mov edi, OFFSET string1
mov eax, 0
L1: cmp BYTE PTR [edi], 0
    Je L2
    inc edi
    inc eax
    jmp L1
L2: ret
```

**Q3:** Implement the following C++ code in assembly language. Without using any directives.
```cpp
For (i = 9; i >= 0; i--) {
    For (j = 0; j <= i; j++) {
        If (Array[j] > array[j+1]) {
            Swap(Array, j);
        }
    }
}
```

void Swap(int Arr[], int j)
```cpp
{
    int temp;
    temp = Arr[j];
    Arr[j] = Arr[j+1];
    Arr[j+1] = temp;
}
```

---

## page_02.jpg (`page_02.jpg`)
_Transcribed by `qwen2.5vl:7b` in 4.7s_

**Paper Name:**  
**Page 2 of:**  

| Q4 (A) Write a program to display the sum of first 10 even numbers with yellow foreground and blue background colors. | [6] |
| --- | --- |
| Q4 (B) Considering the following sequence of statements write down the status of zero, carry, sign and overflow flags. | [4] |
| Q5 (A) Write a program to calculate sum of first 10 integers using recursion, without using INVOKE directive. | [7] |
| Q5 (B) Evaluate the following expression using signed 32-bit integers. Do not modify any variables other than RES. | [3] |
| RES = (X * 8) / (Y - 2) + Z | [ ] |

---

## page_03.jpg (`page_03.jpg`)
_Transcribed by `qwen2.5vl:7b` in 26.0s_

# National University of Computer & Emerging Sciences Peshawar Campus

| **Student Name:** | **Roll No:** |
|------------------|--------------|
| **Program:** BS (CS-16) | **Examination:** Final |
| **Semester:** SPRING - 2019 | **Total Marks:** 100 **Weightage:** 50 |
| **Time Allowed:** 3:00 hours | **Date:** 23-05-2019 |
| **Instructor:** Dr. Hafeez Ur Rehman |

**NOTE:** Attempt all questions.

---

**Question #01:** Give short answers (max 4 lines) of the following:
[10 x 2]

1. Why we introduce randomness in Local search algorithms?
2. What is the difference between a state and a node for an agent?
3. What is a consistent hypothesis?
4. Difference between classification and regression?
5. Why we put negative sign (-) with gradient descent weight update (Δw) rule?
6. Describe at least 3 activation functions that can be used with gradient descent search?
7. What is linear regression?
8. In short words, state the problem with RBFS search?
9. What will be the size of a hypothesis space with d number of features (assuming binary features) and 50 target classes?
10. Comment on the statement: "A classifier trained on less training data is more likely to Overfit".

**Question #02:**
[10+10]

A. Artificial intelligence may be defined as a discipline that systematizes and automates reasoning processes to create machines that think/act like humans, think/act rationally. Explain each approach using the example of an automated vehicle. List the relative advantages and disadvantages of each approach.

B. Differentiate with example the following task environments of an Agent:
a) Fully vs Partially Observable
b) Deterministic vs. Stochastic
c) Episodic vs. Sequential
d) Discrete vs. Continuous
e) Static vs. Dynamic

**Question #03:**
[2 + 4 + 4]

A. What will happen if the Genetic Algorithm is run with a population size of 1?

B. In simulated annealing, explain with an example the effect of temperature and worst move (ΔE) on the probability of accepting locally bad move?

C. Consider a very large state space with a search failure probability of 0.25. Considering a Random Restart Hill Climbing: what is the expected number of restarts (number of success? number of failures?) and average number of steps (if avg. of success is 30 and avg. of failure is 12)?

Page 1 of 2

Artificial Intelligence (CS 401)
