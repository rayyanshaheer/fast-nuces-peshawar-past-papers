# 2022-spring-final

# National University
of Computer & Emerging Sciences Peshawar Campus

Program: BS ( EE )  
Semester: Spring-2022  
Time Allowed: 03 hours  
Course: MT2008-Multivariable Calculus  

Examination: Final  
Total Marks: 105, Weightage: 50  
Date: 16/06/2022  
Instructor: Osama Sohrab  

---

**NOTE:** Attempt all problems.

---

## Problem # 01  
[10][CLO 1]  

Two resistors in an electrical circuit with resistance $R_1$ and $R_2$ wired in parallel with a constant voltage give an effective resistance of $R$, where  
$$
\frac{1}{R} = \frac{1}{R_1} + \frac{1}{R_2}.
$$


![Circuit diagram showing a battery connected to two resistors R₁ and R₂ in parallel](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    BATTERY -- wire --> NODE1
    NODE1 -- wire --> R1
    NODE1 -- wire --> R2
    R1 -- wire --> NODE2
    R2 -- wire --> NODE2
    NODE2 -- wire --> OUTPUT

    BATTERY[+ -]
    R1[R₁]
    R2[R₂]
    NODE1(( ))
    NODE2(( ))
    OUTPUT(( ))
```

- The battery is connected in series to a parallel combination of resistors R₁ and R₂.
- R₁ and R₂ are connected between two common nodes (NODE1 and NODE2), forming a parallel configuration.
- The output wire extends from NODE2, completing the circuit.

</details>


Calculate $\frac{\partial R}{\partial R_1}$ and $\frac{\partial R}{\partial R_2}$ and describe how an increase in $R_1$ with $R_2$ constant affects $R$?

---

## Problem # 02  
[10][CLO 2]  

Let $w$ be a function of $z$, where $z$ is a function of $x$ and $y$, and each of $x$ and $y$ is a function of $t$. Sketch a labeled tree diagram and write the Chain Rule formula for $dw/dt$.

---

## Problem # 03  
[10][CLO 3]  

The body mass index (BMI) for an adult human is given by the function $B(w, h) = w/h^2$, where $w$ is weight measured in kilograms and $h$ is height measured in meters. Use differentials to approximate the change in the BMI when weight increases from 55 to 56.5 kg and height increases from 1.65 to 1.66 m.
