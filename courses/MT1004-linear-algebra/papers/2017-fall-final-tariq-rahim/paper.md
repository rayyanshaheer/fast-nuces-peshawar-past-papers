# final

# National University  
of Computer and Emerging Sciences Peshawar Campus  

---

**Program:** BS(CS) 2017  
**Semester:** Fall 2018  
**Time Allowed:** Three hours  
**Course:** Linear Algebra  

**Exam:** Final Exam  
**Total Marks:** 50  
**Weightage:** 50  
**Date:** December 31, 2018  
**Instructor:** Dr. Tariq Rahim  

---

**Note:** Attempt all questions.

---

## Q1.  
a. Suppose that the system  
$$
\begin{aligned}
x_1 + 3x_2 &= f \\
cx_1 + dx_2 &= g
\end{aligned}
$$  
is consistent for all values of $f$ and $g$. What can you say about the coefficients $c$ and $d$? Justify your answer.

b. Suppose that $a, b, c,$ and $d$ are constants such that $a$ is not zero and the system  
$$
\begin{aligned}
ax_1 + bx_2 &= f \\
cx_1 + dx_2 &= g
\end{aligned}
$$  
is consistent for all possible values of $f$ and $g$. What can you say about the numbers $a, b, c,$ and $d$? Justify your answer.

---

## Q2.  
Let $\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3$ represent the columns of the matrix  
$$
A = \begin{bmatrix}
1 & 0 & -4 \\
0 & 3 & -2 \\
-2 & 6 & 3
\end{bmatrix}
$$  
and let $W = \text{span}\{\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3\}$ and  
$$
\mathbf{b} = \begin{bmatrix}
4 \\
-1 \\
-4
\end{bmatrix}.
$$

i. Is $\mathbf{b}$ in $\{\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3\}$?  
ii. Is $\mathbf{b}$ in $W$?

b. Find the general flow pattern in the network shown in Figure 1 (page 2).

---

## Q3.  
a. Show that the transformation $T: \mathbb{R}^2 \to \mathbb{R}^2$ defined by $T(\mathbf{x}) = r\mathbf{x}$ is linear. Also, give brief geometrical interpretation of $T$ for different values of $r$.

b. Let $T: \mathbb{R}^2 \to \mathbb{R}^2$ be a linear transformation that reflects each point in the plane through the origin. Find the standard matrix of $T$.

---

## Q4.  
a. Find the inverse of  
$$
A = \begin{bmatrix}
1 & 0 & -2 \\
-3 & 1 & 4 \\
2 & -3 & 4
\end{bmatrix}.
$$

b. Let $a$ and $b$ be positive numbers. Find the area of the region $E$ bounded by the ellipse whose equation is $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$.

<!-- page 2 -->

Q5. Let $W$ be the union of first and third quadrant in the $xy$-plane.

i). If $\mathbf{u}$ is in $W$ and $c$ is any scalar, is $c\mathbf{u}$ in $W$?

ii). Find two specific vectors $\mathbf{u}$ and $\mathbf{v}$ in $W$ such that $\mathbf{u} + \mathbf{v}$ is not in $W$.

iii). From part (ii), what do you conclude about $W$?

Q6. a. Let $\mathbf{v}_1 = \begin{bmatrix} 3 \\ 6 \\ 2 \end{bmatrix}$, $\mathbf{v}_2 = \begin{bmatrix} -1 \\ 0 \\ 1 \end{bmatrix}$ and $\mathbf{X} = \begin{bmatrix} 3 \\ 12 \\ 7 \end{bmatrix}$. Assume that $\mathcal{B} = \{\mathbf{v}_1, \mathbf{v}_2\}$ is a Basis of a subspace $H = \text{span}\{\mathbf{v}_1, \mathbf{v}_2\}$ of $\mathbb{R}^3$. Determine if $\mathbf{X}$ is in $H$, and if it is, find the coordinates vector of $\mathbf{X}$ relative to $\mathcal{B}$, i.e., $[\mathbf{X}]_{\mathcal{B}}$.

b. Diagonalize the matrix $A = \begin{bmatrix} 1 & 3 & 3 \\ -3 & -5 & -3 \\ 3 & 3 & 1 \end{bmatrix}$, if possible.

Q7. Let $\mathbf{X}_1 = \begin{bmatrix} 1 \\ 1 \\ 1 \\ 1 \end{bmatrix}$, $\mathbf{X}_2 = \begin{bmatrix} 0 \\ 1 \\ -1 \\ 1 \end{bmatrix}$ and $\mathbf{X}_3 = \begin{bmatrix} 0 \\ 0 \\ 1 \\ 1 \end{bmatrix}$.

a. Show that the set $\{\mathbf{X}_1, \mathbf{X}_2, \mathbf{X}_3\}$ is a basis for a subspace $W$ of $\mathbb{R}^4$.

b. Use Gram-Schmidt process to construct an orthonormal basis for $W$.


![A diagram showing a network with nodes A, B, C, D, E and edges labeled x1 to x6 with numerical values on axes](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[30] -->|x1| E
    A -->|x2| B
    E -->|x3| B
    B -->|x4| D
    B -->|x5| C
    C -->|x6| D
    C -->|100| right
    D -->|90| right
    A -->|30| down
    E -->|20| down
    C -->|40| up
    D -->|40| down
```

- Nodes A, B, C, D, E represent junctions in a traffic flow network.
- Edges x1 to x6 represent unknown flow variables between junctions.
- Fixed flows: 30 into A, 20 out of E, 40 into C, 40 into D, 100 out of C, 90 out of D.
- Flow conservation applies at each junction (inflow = outflow).

</details>
