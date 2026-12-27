# sessional-1

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Name:** ________________  
**Program:** BS (CS)  
**Semester:** Spring – 2018  
**Time Allowed:** 1:00 hour  
**Course:** Numerical Methods  

**Examination:** Sessional - I  
**Total Marks:** 50, Weightage: 15%  
**Date:** February 19, 2018  
**Instructor:** Mubashir Qayyum  

---

**NOTE:** Attempt all questions.

---

## Q1.  
**(a)** The current $I(t)$ in a circuit is given by the table below:  

| $t$     | 1.0    | 1.1    | 1.2    | 1.3    |
|----------|--------|--------|--------|--------|
| $I(t)$  | 8.2277 | 7.2428 | 5.9908 | 4.5260 |

Use the following Stirling Formula to interpolate $I(1.15)$  
**Note:** Use all data points for interpolation.

$$
x_p = x_0 + p\left[\frac{\Delta y_0 + \Delta y_{-1}}{2}\right] + \left[\frac{p^2}{2!}\right](\Delta^2 y_{-1}) + \left[\frac{p(p^2 - 1^2)}{3!}\right]\left[\frac{\Delta^3 y_{-1} + \Delta^3 y_{-2}}{2}\right] + \left[\frac{p^2(p^2 - 1^2)}{4!}\right](\Delta^4 y_{-2}) + \ldots
$$

**(b)** Derive formula for numerical differentiation based on Stirling. Also evaluate $f'(1.2)$ using obtained formula for the data given in Q1 (a).  
**Points (10)**

---

## Q2.  
Let $f(x) = 3\sin^2\left(\frac{\pi x}{6}\right); \quad x = 0.5, 3.5$  
**Points (10)**

| $x$ | 1    | 2    | 3    |
|------|------|------|------|
| $f(x)$ | 0.75 | 2.25 | 3.00 |

Use inverse interpolation based on Lagrange Formula to evaluate $x$ corresponding to $f(x) = 2.5$

---

## Q3.  
Approximate the integral $\int_{-2}^{2} x^2 e^{-x} dx$, using Composite Simpson’s rule with $h = 2, 1$. Then use Romberg Integration based on Simpson rule to find $O(h^6)$ approximation. Moreover, solve the integral analytically (exactly) and compare the obtained results. Analyze the results and conclude your answer in two lines.  
**Note:** Throughout the problem values should be taken at least 8 decimals places.  
**Points (20)**

---

Numerical Methods

<!-- page 2 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** Spring-2020  
**Time Allowed:** 1 hour  
**Course:** MT207-Numerical Methods  
**Examination:** Sessional-I  
**Total Marks:** 45, Weightage: 15  
**Date:** 26 / 02 / 2020  
**Instructor:** Osama Sohrab  

---

**NOTE:** Attempt all questions.

---

## Q1.  
**(a)** Why is relative error more meaningful than the absolute error. Briefly explain with examples.  
[5]

**(b)** Use Intermediate Value Theorem to find an interval of length one that contains a root of the equation  
$$
x^4 = x^3 + 10
$$  
[5]

**(c)** Binary search method is applied to approximate a root of a non-linear equation $ f(x) = 0 $ in the interval $[5,10]$. Calculate the upper bound of the absolute error when the number of iteration is 6.  
[5]

---

## Q2.  
Use Newton-Raphson Method to approximate a root of the equation  
$$
\frac{1}{2} + \frac{1}{4}x^2 - x\sin x - \frac{1}{2}\cos(2x) = 0
$$  
that is accurate to within $10^{-2}$. Take an initial guess $ p_0 = \frac{1}{7} $.  
[15]

---

## Q3.  
Solve the following linear system using LU-Factorization.  
$$
\begin{aligned}
2x + 3y + z &= 9 \\
x + 2y + 3z &= 6 \\
3x + y + 2z &= 8
\end{aligned}
$$  
[15]

---

**The End**
