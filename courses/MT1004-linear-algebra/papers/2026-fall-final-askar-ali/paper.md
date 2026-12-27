# 2026-fall-final

National University of Computer and Emerging Sciences  
Peshawar Campus  

**Linear Algebra MT1004**  
**Final Exam**  
Date: December 23, 2026  
Total Time (Hrs): 3  
Total Marks: 100  
Total Questions: 10  

Course Instructor(s)  
Dr. Askar Ali  
Dr. Hafeez Ur Rehman  
Ms. Hafsa  

Do not write below this line.  
Attempt all the questions.  


---

**CLO #: CLO1, CLO2**

**Q1.** During Gaussian elimination, the augmented matrix of a linear system was reduced to  
$$
\begin{bmatrix}
1 & 2 & -1 & | & b \\
0 & b & 1 & | & 1 \\
0 & 0 & b-1 & | & b-1
\end{bmatrix}
$$

a) Find all values of $b$ for which this matrix is in row echelon form.  
[4]

b) The student claims: “$b = 1$ is the only value giving infinitely many solutions, $b = 0$ gives no solution, and every other $b$ gives exactly one solution.” Is the student correct? Justify your answer, and find the values of $b$, if they exist, for which the system has exactly one solution, no solution, and infinitely many solutions.  
[6]

---

**Q2.**  
a) Let $B$ be a $3 \times 3$ matrix with $\det(B) = -2$. Find $\det(2B^{-1})$ and $\det(B^T B^{-1})$.  
[5]

b) Without expanding, use properties of determinants to show that  
$$
\begin{vmatrix}
a_1 + 2b_1 & a_2 + 2b_2 & a_3 + 2b_3 \\
b_1 - c_1 & b_2 - c_2 & b_3 - c_3 \\
c_1 + 3a_1 & c_2 + 3a_2 & c_3 + 3a_3
\end{vmatrix}
= -5
\begin{vmatrix}
a_1 & a_2 & a_3 \\
b_1 & b_2 & b_3 \\
c_1 & c_2 & c_3
\end{vmatrix}
$$  
[5]

---

**CLO #: CLO3**

**Q3.** Consider the bases $B = \{u_1, u_2, u_3\}$ and $B' = \{u'_1, u'_2, u'_3\}$ for $\mathbb{R}^3$, where  
$$
u_1 = \begin{bmatrix} 2 \\ 1 \\ 1 \end{bmatrix}, \quad
u_2 = \begin{bmatrix} 2 \\ -1 \\ 1 \end{bmatrix}, \quad
u_3 = \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix}, \quad
u'_1 = \begin{bmatrix} 3 \\ 1 \\ -5 \end{bmatrix}, \quad
u'_2 = \begin{bmatrix} 1 \\ 1 \\ -3 \end{bmatrix}, \quad
u'_3 = \begin{bmatrix} -1 \\ 0 \\ 2 \end{bmatrix}, \quad
w = \begin{bmatrix} -5 \\ 8 \\ -5 \end{bmatrix}
$$

a) Find the transition matrix from $B$ to $B'$.  
b) Compute the coordinate vector $[w]_B$ and use the transition matrix to compute $[w]_{B'}$.  
[10]

---

**Q4.** The vectors $v_1 = (1,2,0)$ and $v_2 = (3,-1,0)$ are linearly independent. Enlarge $\{v_1, v_2\}$ to a basis for $\mathbb{R}^3$.  
[5]

---

**Q5.** The matrix $A$ has reduced row echelon form $R$, where  
$$
A = \begin{bmatrix}
1 & 2 & 0 & 3 \\
2 & 4 & 1 & 5 \\
1 & 2 & 1 & 2
\end{bmatrix}, \quad
R = \begin{bmatrix}
1 & 2 & 0 & 3 \\
0 & 0 & 1 & -1 \\
0 & 0 & 0 & 0
\end{bmatrix}
$$

---

Fall 2026  
Department of Sciences and Humanities

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

a) Show that $(-3,0,1,1)$ lies in the null space of $A$. Use this to decide whether $(1,1,1,1)$ can lie in the row space of $A$.  
[5]  

b) Find $\text{rank}(A)$, $\text{nullity}(A)$, $\text{rank}(A^T)$ and $\text{nullity}(A^T)$.  
[5]  

CLO #: CLO4  

Q6. Let $T: \mathbb{R}^3 \to \mathbb{R}^2$ be the linear transformation defined by $T(x,y,z) = (x+z, y-z)$. Find a basis for the kernel and a basis for the range of $T$, and verify the dimension theorem.  
[10]  

Q7. Consider the basis $S = \{v_1, v_2, v_3\}$ for $\mathbb{R}^3$, where $v_1 = (1,0,0)$, $v_2 = (1,1,0)$ and $v_3 = (1,1,1)$. Let $T: \mathbb{R}^3 \to \mathbb{R}^2$ be the linear transformation with  
$$
T(v_1) = (1,2), \quad T(v_2) = (3,1), \quad T(v_3) = (0,4)
$$  
Find a formula for $T(x_1, x_2, x_3)$, and use it to compute $T(2,-1,1)$.  
[10]  

Q8. In $P_2$ with the standard inner product, find $k$ so that $p = 1 + x + x^2$ and $q = 2 - x + kx^2$ are orthogonal. Then find $\|p\|$ and $\|q\|$.  
[5]  

Q9. Let $u_1 = (1,1,0)$, $u_2 = (1,0,1)$ and $u_3 = (2,1,1)$, with the Euclidean inner product.  
a) Apply the Gram–Schmidt process to $\{u_1, u_2, u_3\}$. Does it give an orthogonal basis for $\mathbb{R}^3$? Justify your answer.  
[5]  
b) Let $S = \{v_1, v_2\}$ be the orthogonal vectors obtained in part (a). Find the coordinate vector of $u_3$ relative to $S$.  
[5]  

CLO #: CLO5  

Q10.  
a) Answer each of the following with a reason.  
i) Let $A$ be a $4 \times 4$ matrix with eigenvalues $1,2,3,4$. Is $A$ diagonalizable? Justify your answer.  
ii) Let $A$ be a $3 \times 3$ matrix such that $P^{-1}AP = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 5 \end{bmatrix}$. Find the eigenvalues of $A$ and $\det(A)$.  
[5]  

b) For each matrix, find the algebraic and geometric multiplicity of $\lambda = 3$, and decide whether it is diagonalizable.  
$$
M_1 = \begin{bmatrix} 3 & 1 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 3 \end{bmatrix}, \quad M_2 = \begin{bmatrix} 3 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 3 \end{bmatrix}
$$  
[5]  

c) Find a matrix $P$ that diagonalizes $A = \begin{bmatrix} 3 & -2 \\ 4 & -3 \end{bmatrix}$, and hence find $A^{101}$.  
[10]  

Fall 2026  
Department of Sciences and Humanities
