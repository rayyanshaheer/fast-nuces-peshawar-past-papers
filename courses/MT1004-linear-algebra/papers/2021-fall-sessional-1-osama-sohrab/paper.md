# 2021-fall-sessional-1

# National University
of Computer & Emerging Sciences Peshawar Campus

Program: BS (SE)  
Semester: Fall-2021  
Time Allowed: 1 hour  
Course: MT104-Linear Algebra  

Roll No & Section: _________________________  
Examination: Sessional-I  
Total Marks: 50, Weightage: 15  
Date: 23 / 10 / 2021  
Instructor: Osama Sohrab  

---

**NOTE: ATTEMPT ALL PROBLEMS.**

---

## Problem # 01  
**Marks = 15**

Apply KCL (Kirchhoff’s Current Law) & KVL (Kirchhoff’s Voltage Law) on the following circuit to obtain a linear system and then solve the linear system to calculate the unknown currents $I_1$, $I_2$ and $I_3$.


![Circuit diagram with three parallel branches: top branch has 5V battery (positive on left) and 3Ω resistor with current $I_1$ flowing left to right; middle branch has 4V battery (positive on right) and 4Ω resistor with current $I_2$ flowing left to right; bottom branch has 3V battery (positive on right) and 5Ω resistor with current $I_3$ flowing left to right. All branches connect at left and right nodes.](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[5V + -] --> B[3Ω]
    C[4V - +] --> D[4Ω]
    E[3V - +] --> F[5Ω]
    B --> G
    D --> G
    F --> G
    H --> A
    H --> C
    H --> E
    style H fill:none,stroke:none
    style G fill:none,stroke:none
```

- Top branch: 5V battery (positive on left) in series with 3Ω resistor; current I₁ flows left to right.
- Middle branch: 4V battery (positive on right) in series with 4Ω resistor; current I₂ flows left to right.
- Bottom branch: 3V battery (positive on right) in series with 5Ω resistor; current I₃ flows left to right.
- All branches are connected in parallel between left and right nodes (H and G).

</details>


---

## Problem # 02  
**Marks = 15**

Find the possible flows in the following networks of pipes.


![Pipe network diagram: a diamond-shaped graph with 5 edges labeled $f_1$ to $f_5$. Top node has inflow 50. Left node has inflow 40. Right node has outflow 60. Bottom node has outflow 50. Edges: $f_1$ from left to top, $f_2$ from top to right, $f_3$ from left to right, $f_4$ from left to bottom, $f_5$ from bottom to right. All flows are directed as indicated by arrows.](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Left Node] -->|f1| B[Top Node]
    B -->|f2| C[Right Node]
    A -->|f3| C
    A -->|f4| D[Bottom Node]
    D -->|f5| C
    A <--|40| A
    B <--|50| B
    C -->|60| C
    D -->|50| D
```

- Nodes: Left, Top, Right, Bottom — labeled as per diagram.
- Edges: Directed flows f1 to f5 with arrows as shown.
- External flows: 40 into Left, 50 into Top, 60 out of Right, 50 out of Bottom.

</details>


---

## Problem # 03  
**Marks = 15**

**(a)** Balance the chemical equation  
$$
\mathrm{CO_2 + H_2O \rightarrow C_6H_{12}O_6 + O_2}
$$  
[Photosynthesis]

Page 1 | 2
