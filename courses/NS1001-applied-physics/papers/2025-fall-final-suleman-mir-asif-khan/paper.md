# 2025-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

Applied Physics (NS1001)  
Final Exam  
Date: December 24, 2025  
Total Time (Hrs): 03  
Course Instructor(s)  
Dr. Suleman Mir / Engr. Asif khan /  
Engr. Usman Malik  
Total Marks: 50  
Total Questions: 05  

Roll No — Section — Student Signature  
Attempt all the questions.

---

**CLO 1: Comprehend the fundamental laws of physics relevant to computer science and software engineering**

**Question 1:**

a) Figure 1 shows a bird’s eye view of a car going around a highway curve. As the car moves from point 1 to point 2 its speed doubles. Plot the vector diagram showing the direction of the car’s average acceleration between these two points.  
[1.67 Marks]


![bird's eye view of car moving along curved highway from point 1 to point 2, with car at point 1 facing right and at point 2 facing up-left, labeled "Figure 1" below](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Car at Point 1, facing right] --> B[Car moving along curved highway]
    B --> C[Car at Point 2, facing up-left]
    D[Curved highway path from 1 to 2] --> B
    E[Handwritten "X2" near center] --> B
```

- The diagram shows a bird's-eye view of a car traveling along a curved highway from point 1 to point 2.
- Point 1 is on the lower right, with the car facing right; point 2 is on the upper left, with the car facing up-left.
- The curved path is marked with dashed lines and small circles along the edge, indicating the road’s curvature.
- Handwritten "X2" is present near the center, but ignored per instructions.

</details>


b) Prove mathematically that:  
$$
a_c = \frac{4\pi^2}{T^2}
$$  
where the subscript “c” denotes centripetal. You must plot vector diagrams to support your model.  
[5 Marks]

---

**CLO 2: Apply knowledge of basic physical laws to solve various problems of applied nature.**

**Question 2:**

a) A transverse wave on a string is described by the wave:  
$$
y = (0.120\,\text{m}) \cos\left[\left(\frac{\pi}{8}\right)x + 4\pi t\right]
$$

i. Calculate the transverse velocity and acceleration of the string at $t = 0.3\,\text{s}$ and at location $1.60\,\text{m}$.  
[2.5 Marks]

ii. Calculate the wavelength, period, & speed of propagation of the wave.  
[2.5 Marks]

---

Fall 2025  
Department of Computing (CS/AI/SE)

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

b) Two waves:  
$$ y_1 = A \sin(\omega t - kx) \quad \& \quad y_2 = A \cos(\omega t + kx) $$  
interferes at some position. Derive the equation for the wave function. Your derivation must specify the spatial and angular terms and comment on the type of the wave you have achieved. [8 Marks]  

c) For the wave function achieved in Q2(b), Derive the expressions of the position “x” for node and anti-node.  
[hint: spatial angle = $(2n + 1)\frac{\pi}{2}$ & $n\pi$ for node and anti-node respectively.]  
[3.67 Marks]  

CLO 3: Analyze different physical problems using the laws of physics from different areas like circuits and electronics.  

Question 3: Compare the following.  
a) Electric field VS magnetic field VS electro-magnetic field.  
b) Faraday’s law VS Ampere’s law.  
c) Terminal voltage VS electromotive force (e.m.f).  
d) Oscillating charges VS electro-magnetic wave.  
[8 Marks]  

Question 4:  
a) A battery has an e.m.f of 12V. The terminal voltage of the battery is 10V when it is delivering 15W of power to an external load resistor. Calculate the internal resistance of the battery. [5 Marks]  
b) Two resistors connected in series have an equivalent resistance of 690Ω. When they are connected in parallel their equivalent resistance is 150Ω. Compute the resistance of each resistor. [5 Marks]  

Question 5  
For the circuit shown in figure 2 where a source mentioned with an arrow in a circle (DC source) is supplying the current to the circuit. Compute:  
a) The equivalent resistance. [5 Marks]  
b) Terminal voltage. [3.66 Marks]  


![Circuit diagram with 5A DC source, resistors 30Ω, 7.2Ω, 64Ω, 6Ω, 10Ω, and current labels I_A, I_B, I_C](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[5A] --> B
    B --> C[30 Ω]
    B --> D[7.2 Ω]
    D --> E[64 Ω]
    D --> F[6 Ω]
    F --> G[10 Ω]
    C --> H
    E --> H
    G --> H
    H --> A
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style H fill:#f9f,stroke:#333,stroke-width:2px
```

- Current labels: `i_A` through 30Ω resistor, `i_B` through 7.2Ω resistor, `i_C` through 6Ω resistor.
- The 5A current source is oriented upward (positive terminal at top).
- All resistors are connected in a combination of series and parallel: 30Ω is in parallel with the series combination of 7.2Ω, 64Ω, and the parallel combination of 6Ω and 10Ω.
- The 6Ω and 10Ω resistors are in parallel, then in series with 64Ω, then in parallel with 7.2Ω, and the entire combination is in parallel with 30Ω, all fed by the 5A source.

</details>
  

Figure 2  

The End  

Fall 2025  
Department of Computing (CS/AI/SE)
