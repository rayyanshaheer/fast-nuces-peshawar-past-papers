# 2023

**Program:** BS (CS)  
**Semester:** Fall-2023  
**Time Allowed:** 3 hours  
**Course:** Numerical Computing  

**Examination:** Final  
**Total Marks:** 80, Weightage: 50  
**Date:** 27/12/2023  
**Instructor:** Shams UI Arifeen  

---

**NOTE:** Attempt all questions.

---

**Q. 1 (CLO-3):** Consider $ f(x) = x e^x $, $ x_0 = 1.8 $ with step size 0.1. Take five data points and use two-point formula to approximate first derivative for each data point.  
**(10 marks)**

---

**Q. 2 (CLO-3):** Use the Composite Trapezoidal rule with $ n = 8 $ to approximate the following integral  
**(10 marks)**

$$
\int_0^2 e^{2x} \sin 3x \, dx
$$

**Formula:**
$$
\int_a^b f(x) \, dx \approx \frac{h}{2} \left[ f(a) + 2 \sum_{j=1}^{n-1} f(x_j) + f(b) \right]
$$

---

**Q. 3 (CLO-3):** Use Romberg integration to compute $ R_{3,3} $ for the following integral  
**(10 marks)**

$$
\int_1^{1.5} x^2 \ln x \, dx
$$

**Formula:**
$$
R_{k,j} = R_{k,j-1} + \frac{1}{4^{j-1} - 1} \left( R_{k,j-1} - R_{k-1,j-1} \right), \quad k = j, j+1, j+2, \dots
$$

---

**Q. 4 (CLO-3):** Use the Runge-Kutta method of order four (RK4) with $ h = 0.5 $ to

<!-- page 2 -->

obtain approximations to the solution of the initial-value problem  
(15 marks)

$$  
\frac{\mathrm{d}y}{\mathrm{d}t} - \frac{1 + t}{1 + y} = 0, \quad 1 \leq t \leq 2, \quad y(1) = 2
$$

Formula:  
$$  
w_0 = \alpha, \quad k_1 = h f(t_i, w_i), \quad k_2 = h f\left(t_i + \frac{h}{2}, w_i + \frac{1}{2}k_1\right)
$$  
$$  
k_3 = h f\left(t_i + \frac{h}{2}, w_i + \frac{1}{2}k_2\right), \quad k_4 = h f(t_{i+1}, w_i + k_3)
$$  
$$  
w_{i+1} = w_i + \frac{1}{6}(k_1 + 2k_2 + 2k_3 + k_4)  
$$

Q. 5 (CLO-2): Determine $\|A\|_\infty$ norm and Euclidean norm of  
(5+10 marks)

$$
A = \begin{bmatrix}
1 & 1 & 0 \\
1 & 2 & 1 \\
-1 & 1 & 2
\end{bmatrix}
$$

Q. 6 (CLO-2): Find the first two iterations of the Gauss-Seidel method for the following linear systems, using $x^{(0)} = 0$  
(10 marks)

$$
\begin{aligned}
4x_1 + x_2 - x_3 &= 5 \\
-x_1 + 3x_2 + x_3 &= -4 \\
2x_1 + 2x_2 + 5x_3 &= 1
\end{aligned}
$$

Q. 7 (CLO-4): Write a computer program of Euler’s method for solution of initial value problem, given by $y' = \frac{2}{t}y + t^2 e^t$, $1 \leq t \leq 2$, $y(1) = 0$, $n = 10$  
Compare the approximate solution with the exact solution, given by  
(10 marks)

$$
y(t) = t^2(e^t - e)
$$
