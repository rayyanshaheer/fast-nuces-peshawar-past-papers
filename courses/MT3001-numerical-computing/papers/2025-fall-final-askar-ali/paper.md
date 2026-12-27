# 2025-fall-final

National University of Computer & Emerging Sciences  
Peshawar Campus  

Numerical Computing (CS2008)  
Final Exam  
Date: Dec 30, 2025  
Course Instructor: Dr. Askar Ali  
Total Time (Hrs): 3  
Total Marks: 70  
Total Questions: 7  


Do not write below this line.  

Attempt all the questions. Each question carries equal marks.  

**CLO #1:** Apply numerical methods for various mathematical operations and tasks such as interpolation, differentiation, integration, the solution of linear and nonlinear equations.  

---

**Q1:** Use the Modified Euler method to approximate the solutions to each of the following initial-value problems, and compare the results to the actual values.  

$$
y' = \frac{1}{t^2}(\sin(2t) - 2ty), \quad 1 \leq t \leq 2, \quad y(1) = 2, \quad h = 0.25
$$  

with actual solution $ y(t) = \frac{1}{2}t^{-2}(1 + \cos 2 - \cos(2t)) $.  

---

**Q2 (a):** Derive the second derivative mid point formula for the function $ f(x) $.  

**(b):** Derive the difference equation for Runge-Kutta method of order 2.  

---

**Q3:** Use the Runge-Kutta method of order 4 for systems to approximate the solutions of the following systems of first-order differential equations.  

$$
\begin{aligned}
u_1' &= 3u_1 + 2u_2 - (2t^2 + 1)e^{2t}, \quad u_1(0) = 1 \\
u_2' &= 4u_1 + u_2 - (t^2 + 2t - 4)e^{2t}, \quad u_2(0) = 1, \quad 0 \leq t \leq 1, \quad h = 0.5
\end{aligned}
$$

<!-- page 2 -->

CLO #2: Analyze Sources of Error and behavior of difference operators of numerical methods and compute the roots of algebraic and transcendental function of nonlinear equations of single variable.

---

Q4: Use Newton’s method to find solutions accurate to within $10^{-4}$ for the following problem.

$$
x^3 - 2x^2 - 5 = 0, \quad \text{for } 1 \le x \le 4
$$

Q5: Determine the $l_2$ norm and spectral radius of

$$
A = \begin{bmatrix}
1 & 1 & 0 \\
1 & 2 & 1 \\
-1 & 1 & 2
\end{bmatrix}.
$$

Q6: Factor the following matrices into the LU decomposition using the LU Factorization Algorithm

$$
A = \begin{bmatrix}
2 & 1 & 0 & 0 \\
-1 & 3 & 3 & 0 \\
2 & -2 & 1 & 4 \\
-2 & 2 & 2 & 5
\end{bmatrix}.
$$

CLO #3: Demonstrate the capability of using numerical analysis library or software for solving related problems of interpolation, differentiation, integration, the solution of linear and nonlinear equations related to the program domain.

---

Q7: Write a Python program using the Taylor method of order 2 to approximate the solution of the initial value problem.

$$
y' = t e^{3t} - 2y, \quad 0 \le t \le 1, \quad y(0) = 0, \quad h = 0.2
$$

Actual solution: $y(t) = 15t e^{3t} - \frac{25}{3} e^{3t} + \frac{1}{25} e^{-2t}$.

---

Good Luck
