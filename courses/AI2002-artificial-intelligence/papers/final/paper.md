# final

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BSCS  
**Semester:** FALL - 2015  
**Time Allowed:** 3:00 hour  
**Course:** COAL  

**Examination:** FINAL  
**Total Marks:** 50  
**Weightage:** 40  
**Date:** 11-12-2015  
**Instructor:** M. Tehseen  

---

**NOTE:** Attempt all questions.

---

## Q1

**(A)** Create a procedure named `Difference` that subtracts the first argument from the second one.  
Following is a sample call:  
```text
push 14             ; Second Argument
push 30             ; First Argument
call Difference     ; EAX = 16
```

**(B)** Create a `Swap` procedure that will receive two pointer parameters named `XPTR` and `YPTR`, which contain the addresses of data to be exchanged.

---

## Q2

**(A)** Write a procedure named `Sub_String` that will receive `Source Offset`, `Target Offset`, `StartIndex`, and `EndIndex`, from source array will copy the characters from start index up to end index in the target array.

**(B)** Elaborate the output of the following code:  
```text
mov edi, OFFSET string1
mov eax, 0
L1: cmp BYTE PTR [edi], 0
    je L2
    inc edi
    inc eax
    jmp L1
L2: ret
```

---

## Q3

Implement the following C++ code in assembly language. Without using any directives.

```cpp
for (i = 9; i >= 0; i--) {
    for (j = 0; j <= i; j++) {
        if (Array[j] > Array[j+1]) {
            Swap(Array, j);
        }
    }
}

void Swap(int Arr[], int j) {
    int temp;
    temp = Arr[j];
    Arr[j] = Arr[j+1];
    Arr[j+1] = temp;
}
```

---

Paper Name  
Page 1 of

<!-- page 2 -->

Q4 (A) Write a program to display the sum of first 10 even numbers with yellow foreground and blue background colors.  
[6]  

(B) Considering the following sequence of statements write down the status of zero, carry, sign and overflow flags.  
[4]  

```asm
MOV ax, 0fffh
ADD ax, 0002h
DEC ax
MOV al, -127
SUB al, 2
```

Q5 (A) Write a program to calculate sum of first 10 integers using recursion, without using INVOKE directive.  
[7]  

(B) Evaluate the following expression using signed 32-bit integers. Do not modify any variables other than RES.  
[3]  

$$
\text{RES} = (X * 8) / (Y - 2) + Z
$$

Paper Name  
Page 2 of

<!-- page 3 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

Program: BS (CS-16)  
Semester: SPRING – 2019  
Time Allowed: 3:00 hours  

Examination: Final  
Total Marks: 100 Weightage: 50  
Date: 23-05-2019  
Instructor: Dr. Hafeez Ur Rehman  

---

**NOTE:** Attempt all questions.

---

## Question # 01: Give short answers (max 4 lines) of the following:  
[Marks: 10 x 2]

1. Why we introduce **randomness** in Local search algorithms?  
2. What is the difference between a **state** and a **node** for an agent?  
3. What is a **consistent** hypothesis?  
4. Difference between **classification** and **regression**?  
5. Why we put **negative sign (-)** with gradient descent weight update ($\Delta w$) rule?  
6. Describe at least 3 activation functions that can be used with gradient descent search?  
7. What is linear regression?  
8. In short words, state the problem with RBFS search?  
9. What will be the size of a **hypothesis space** with $d$ number of features (assuming binary features) and 50 target classes?  
10. Comment on the statement: "A classifier trained on less training data is more likely to Overfit".

---

## Question # 02:  
[Marks: 10+10]

**A.** Artificial intelligence may be defined as a discipline that systematizes and automates reasoning processes to create machines that **think/act like humans**, **think/act rationally**. Explain each approach using the example of an **automated vehicle**. List the relative advantages and disadvantages of each approach.

**B.** Differentiate with example the following task environments of an Agent:  
a) Fully vs Partially Observable  
b) Deterministic vs. Stochastic  
c) Episodic vs. Sequential  
d) Discrete vs. Continuous  
e) Static vs. Dynamic  

---

## Question # 03:  
[Marks: 2 + 4 + 4]

**A.** What will happen if the Genetic Algorithm is run with a population size of 1?  

**B.** In simulated annealing, explain with an example the effect of **temperature** and **worst move ($\Delta E$)** on the probability of accepting locally bad move?  

**C.** Consider a very large state space with a search failure probability of 0.25. Considering a Random Restart Hill Climbing; what is the expected number of restarts (number of success? number of failures?) and average number of steps (if avg. of success is 30 and avg. of failure is 12)?

---

Artificial Intelligence (CS 401)

<!-- page 4 -->

Question # 04:  

[Marks: 2+2+6]  

The heuristic path algorithm is a best-first search in which the evaluation function is:  
$$ f(n) = (2 - w) \cdot g(n) + w \cdot h(n). $$  

a. For what values of $w$ is this complete?  

b. For what values is it optimal, assuming that $h$ is admissible?  

c. What kind of search does this perform for $w = 0$, $w = 1$, and $w = 2$?  

Question # 05:  

[Marks: 10]  

Consider an artificially intelligent agent that plays the 15-puzzle game with one of the following goal states G1 or G2:  

G1 =  

|   | 1 | 2 | 3 |  
|---|---|---|---|  
|   | 4 | 5 | 6 | 7 |  
|   | 8 | 9 | 10 | 11 |  
|   | 12 | 13 | 14 | 15 |  

G2 =  

|   | 1 | 2 | 3 | 4 |  
|---|---|---|---|---|  
|   | 5 | 6 | 7 | 8 |  
|   | 9 | 10 | 11 | 12 |  
|   | 13 | 14 | 15 |   |  

Which of the following initial states (S1, S2) are reachable to goal G1 and which are reachable to goal G2? Also give reason to support your answer?  

S1 =  

|   | 15 | 10 | 13 | 12 |  
|---|----|----|----|----|  
|   | 1  |    | 2  | 3  |  
|   | 4  | 5  | 6  | 7  |  
|   | 14 | 11 | 9  | 8  |  

S2 =  

|   | 15 | 12 | 7  | 14 |  
|---|----|----|----|----|  
|   | 13 | 5  | 6  | 11 |  
|   | 8  | 9  | 10 |    |  
|   | 4  | 1  | 2  | 3  |  

Question # 06:  

[Marks: 5+5]  

a. What is the difference between informed and uninformed search strategies? Also write completeness and optimality conditions for Iterative Deepening Search & Uniform Cost search strategies?  

b. Consider an infinite length tree with branching factor of 10 and depth of the shallowest goal state at 20th level (assuming the worst case). What is Time and Space complexity (in terms of nodes) of Depth First Search and Iterative deepening search strategies for this tree (don’t write asymptotic notation but actual number of nodes)?  

Question # 07:  

[Marks: 10 + 10]  

a. Let us consider a perceptron that you want to train for the NOR function. Initialize the weights of the perceptron with values (0.1, 0.1, 0.1). You have to train the perceptron to learn the NOR function. Give values after the first two training iterations of the perceptron learning algorithm. Assume learning rate $\eta = 0.1$, and incremental weight updates.  

b. Derive the formula for $\Delta W_i$ using gradient descent training rule for the following unit with inputs $x_0, x_1, ..., x_n$ (including bias) as well as output $Out$ which is a sigmoid function $\sigma(x)$.  

Whereas, $\sigma'(x) = \sigma(x)(1 - \sigma(x))$ and $net = w_0x_0 + w_0x_0^2 + w_1x_1 + w_1x_1^2 + \ldots + w_nx_n + w_nx_n^2$  


![Diagram of a perceptron unit with inputs x0, x1, xn connected to weights w0, w1, wn, net, σ(net), and output Out](assets/fig_p04_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    x0 -->|w0| net
    x1 -->|w1| net
    xn -->|wn| net
    net -->|σ(net)| Out
```

- The diagram represents a single perceptron unit with multiple inputs (x₀, x₁, ..., xₙ) each connected via weights (w₀, w₁, ..., wₙ) to a summation node labeled "net".
- The output of the summation node is passed through an activation function σ(net) to produce the final output "Out".
- The circle is divided vertically, with "net" on the left and "σ(net)" on the right, indicating the two stages of computation.

</details>
  

----- Good Luck! -----  
Artificial Intelligence (CS 401)
