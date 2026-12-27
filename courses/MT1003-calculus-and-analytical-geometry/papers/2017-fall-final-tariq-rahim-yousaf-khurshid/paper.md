# final

**Program:** Calculus-I  
**Semester:** Fall-2017  
**Time Allowed:** 3 hour  
**Examination:** Final  
**Total Marks:** 60  
**Weightage:** 50  
**Instructors:** Dr. Tariq Rahim, Mr. Yousaf Khurshid  

---

**Note:** Attempt all Questions.

---

**Q.1)**  
**(a)** Let  
$$
g(x) = 
\begin{cases}
x^2 - 1, & \text{if } -1 \le x < 0; \\
2x, & \text{if } 0 < x < 1; \\
1, & \text{if } x = 1; \\
-2x + 4, & \text{if } 1 < x < 2; \\
0, & \text{if } 2 < x < 3.
\end{cases}
$$  
Discuss the continuity of this function at $x = 1$ and $x = 2$.  
[2.5 marks]

**(b)** For the function $f$ whose graph is given, state the value of each of the following quantity, if it exists. If it does not exist, explain why?  

(i) $\displaystyle \lim_{x \to 0} f(x)$  

(ii) $\displaystyle \lim_{x \to 3^-} f(x)$  

(iii) $\displaystyle \lim_{x \to 3^+} f(x)$  

(iv) $\displaystyle \lim_{x \to 3} f(x)$  

(v) $f(3)$  


![Graph of function f(x) with grid, x-axis from 0 to 4, y-axis from 0 to 4, showing a curve with a hole at x=3, y=2, and a solid dot at x=3, y=4](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

- x-axis labeled from 0 to 4 (grid lines at 0, 1, 2, 3, 4)
- y-axis labeled from 0 to 4 (grid lines at 0, 1, 2, 3, 4)
- Curve starts at left, rises to y=3 at x=1, then dips to y=2 at x=2, rises again to a hole at (3,2), then continues with a solid dot at (3,4), and then decreases to y=0 at x=4.
- At x=3, there is an open circle (hole) at (3,2) and a solid dot at (3,4).
- The curve is continuous except at x=3, where it has a removable discontinuity (hole at (3,2)) and a defined value at (3,4).
- The function appears to be piecewise: smooth curve from x=0 to x=3 (with hole at (3,2)), then a different curve starting at (3,4) going downward to (4,0).

</details>


[2.5 marks]

**(c)** Find the linear approximation of the function $f(x) = \sqrt[3]{1+x}$ at $a = 0$ and use it to approximate the value $\sqrt[3]{0.95}$.  
[5 marks]

---

**Q.2)**  
**(a)** Let $f(x) = 5 - 3x^2 + x^3$. Discuss this function for local maximum, local minimum, concavity and points of inflection.  
[5 marks]

**(b)** Find the absolute maximum and minimum of the function $x^3 - 6x^2 + 9x + 2$ on $[-1, 1]$.  
[5 marks]

---

**Q.3)**  
**(a)** Evaluate the Riemann Sum for $f(x) = \sqrt{x} - 2$, $1 \le x \le 6$ with $n = 5$ taking the sample points to the right.  
[5 marks]

**(b)** Evaluate the indeterminate limit $\displaystyle \lim_{x \to 0^+} (\cos x)^{\frac{1}{x^2}}$.  
[5 marks]

<!-- page 2 -->

Mathematics — Calculus  

---

**Q.4)**  

(a) Use the Fundamental Theorem of Calculus to compute $g'(x)$ where $g(x) = \int_{2x}^{3x} \frac{u^2 - 1}{u^2 + 1} \, du$. [5 marks]  

(b) Sketch the region enclosed by the given curves. Then find the area of the region $y = x + 1$, $y = 9 - x^2$, $x = -1$, $x = 2$. [5 marks]  

---

**Q.5)**  

(a) Evaluate the integral $\int \frac{dx}{\sqrt{x^2 - a^2}}$, where $a > 0$. [5 marks]  

(b) Evaluate the integral $\int \sin^6 x \cos^2 x \, dx$. [5 marks]  

---

**Q.6)**  

(a) Use partial fractions to evaluate the integral $\int \frac{2x}{(x+3)(3x+1)} \, dx$. [5 marks]  

(b) Evaluate the improper integral $\int_{2}^{5} \frac{dx}{\sqrt{x - 2}}$. [5 marks]

<!-- page 3 -->

Q65. (a) The boundaries of the shaded region are the y-axis, the line $y = 1$ and the curve $y = \sqrt[4]{x}$. Find the area of this shaded region.


![Graph showing shaded region bounded by y-axis, y=1, and y=∜x](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
- Coordinate axes: x-axis labeled from 0 to 1, y-axis labeled from 0 to 1.
- Shaded region bounded by:
  - The y-axis (x = 0),
  - The horizontal line y = 1,
  - The curve y = ∜x (fourth root of x).
- The curve y = ∜x starts at the origin (0,0) and increases to (1,1), where it meets the line y = 1.
- The shaded region is the area above the curve y = ∜x and below y = 1, from x = 0 to x = 1.
```

**Key plotted coordinates:**
- (0,0) — origin, start of curve.
- (1,1) — intersection point of y = 1 and y = ∜x.
- (0,1) — top-left corner of shaded region.

**Axes labels:**
- x-axis: labeled "x" with tick at 1.
- y-axis: labeled "y" with tick at 1.

**Curves:**
- y = 1: horizontal line from (0,1) to (1,1).
- y = ∜x: curve from (0,0) to (1,1), concave down.

**Shaded region:**
- Enclosed by x = 0, y = 1, and y = ∜x.

</details>


(b) Find the area of the shaded region between the curves given in the following figure:


![Graph showing shaded region bounded by x=2, y=√(x+2), and y=1/(x+1)](assets/fig_p03_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    subgraph Shaded Region
        A[x=0] --> B[y=√(x+2)]
        A --> C[y=1/(x+1)]
        B --> D[x=2]
        C --> D
    end
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style D fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#f9f,stroke:#333,stroke-width:2px
    style C fill:#f9f,stroke:#333,stroke-width:2px
```

- The shaded region is bounded on the left by the y-axis (x=0), on the right by the vertical line x=2, above by the curve y=√(x+2), and below by the curve y=1/(x+1).
- The curves intersect at x=0, and the region extends to x=2.
- The diagram includes labeled axes: x-axis and y-axis.

</details>


GOOD LUCK

Calculus - I
