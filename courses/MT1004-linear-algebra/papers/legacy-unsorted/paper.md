# legacy-unsorted

b. Find a basis for col A, if  
$$  
A = \begin{pmatrix}  
1 & 4 & 0 & 2 & -1 \\  
3 & 12 & 1 & 5 & 3 \\  
2 & 8 & 1 & 3 & 2 \\  
5 & 20 & 2 & 8 & 8  
\end{pmatrix}  
$$

Q5 a. Use coordinate vectors to verify that the polynomials $1 + 2t^2$, $4 + t + 5t^2$, $3 + 2t$ are linearly dependent in $P_2$.  

b. Let $v_1 = \begin{pmatrix} 8 \\ 6 \\ 2 \end{pmatrix}$, $v_2 = \begin{pmatrix} -1 \\ 0 \\ 2 \end{pmatrix}$, $x = \begin{pmatrix} 3 \\ 12 \\ 7 \end{pmatrix}$,  
$B = \{v_1, v_2\}$ and $H = \text{span } B$. Show that $x$ is in $H$ also find the coordinate vector of $x$ relative to $B$.

Q6. Let  
$$
A = \begin{pmatrix}
4 & -1 & 6 \\
2 & 1 & 0 \\
2 & -1 & 8
\end{pmatrix}
$$  
Find a basis for corresponding Eigen space of $A$.

Q7. Let  
$$
A = \begin{pmatrix}
1 & 3 & 3 \\
-3 & -5 & -3 \\
3 & 3 & 1
\end{pmatrix}
$$  
Represent $A$ as $PDP^{-1}$, where $D$ is a diagonal matrix and $P$ is an invertible matrix. Also find a formula for $A^k$.

Good Luck

<!-- page 2 -->

**Label:** Linear Algebra MT 104  
**Label:** Page 2 of 2  

---

Q No:3 (a) Determine by inspection whether the vectors given below are linearly independent. Justify your answer.

(i) $\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}, \begin{bmatrix} 2 \\ 3 \\ 4 \end{bmatrix}, \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}$

(ii) $\begin{bmatrix} 3 \\ 0 \\ 5 \end{bmatrix}, \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}, \begin{bmatrix} 5 \\ 0 \\ 3 \end{bmatrix}$

(b) Given $A = \begin{bmatrix} 1 & -2 & -3 \\ 7 & 2 & 1 \\ 3 & -2 & 9 \end{bmatrix}$, find one nontrivial solution of $A\mathbf{x} = \mathbf{0}$ by inspection.

(c) Suppose an economy has three sectors: Mining (M), Lumber (L), and Energy (E).

M sells 80% of its output to L, 10% to E, and retains the rest.  
L sells 10% of its output to M, 40% to L, and retains the rest.  
E sells 20% of its output to M, 60% to L, and retains the rest.

(i) Construct the exchange table for this economy.

(ii) Develop a system of equations that leads to prices at which each sector’s income matches its expenses. Then write the augmented matrix that can be row reduced to find these prices.

(iii) Find a set of equilibrium prices when the price for the Energy output is 100 units.

<!-- page 3 -->

Q No.3 (a) If $\begin{vmatrix} a & b & c \\ d & e & f \\ g & h & i \end{vmatrix} = 7$, find the determinant $\begin{vmatrix} a & b & c \\ 2d + a & 2e + b & 2f + c \\ g & h & i \end{vmatrix}$

(b) Find an LU decomposition of the matrix  
$ A = \begin{bmatrix} 3 & -6 & 3 \\ 6 & -7 & 2 \\ -1 & 7 & 0 \end{bmatrix} $

(d) A rotation on a computer screen is sometimes implemented as the product of two Shear-and-scale transformations, which can speed up calculations that determine how a graphic image actually appears in terms of screen pixels (The screen consists of rows and columns of small dots, called pixels). The first transformation $A_1$ shears vertically and then compresses each column of pixels; the second transformation $A_2$ shears horizontally and then stretches each row of pixels. Let  
$ A_1 = \begin{bmatrix} 1 & 0 & 0 \\ \sin\varphi & \cos\varphi & 0 \\ 0 & 0 & 1 \end{bmatrix}, \quad A_2 = \begin{bmatrix} \sec\varphi & -\tan\varphi & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} $  
Show that the composition of two transformations is a rotation in $\mathbb{R}^2$




![Diagram of the same landscape image sheared vertically, with trees tilted](assets/fig_p03_02.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Tree 1] -- tilted vertically --> B[Tree 2]
    A -- sheared landscape --> C[Background terrain]
    B -- sheared landscape --> C
```

- The diagram shows two trees tilted to the right within a vertically sheared landscape.
- The background terrain is also sheared, creating a slanted horizon line.
- The entire scene is enclosed in a rectangular frame, suggesting a cropped or transformed image.

</details>



![Diagram of the landscape image rotated diagonally, with trees and ground at an angle](assets/fig_p03_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Tree] --> B[Ground]
    C[Tree] --> B
    D[Ground] --> B
```

- Two tree nodes (A, C) are positioned above a ground node (B), with diagonal orientation.
- The ground is represented as a shaded rectangular area extending diagonally across the image.
- The entire diagram is rotated diagonally, as described in the label.

</details>


Linear Algebra MT 104

<!-- page 4 -->

**National University**  
of Computer & Technology  

each row of pixels. Let  
$$  
A_1 = \begin{bmatrix} 1 & 0 & 0 \\ \sin\varphi & \cos\varphi & 0 \\ 0 & 0 & 1 \end{bmatrix}, \quad A_2 = \begin{bmatrix} \sec\varphi & -\tan\varphi & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$  
Show that the composition of two transformations is a rotation in $\mathbb{R}^2$.  


![Three diagrams showing trees and a horizontal line, illustrating a transformation sequence](assets/fig_p04_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Tree 1] -- horizontal line --> B[Tree 2]
    A -- ground --> C[Ground]
    B -- ground --> C
    D[Small bush] -- ground --> C
    E[Small bush] -- ground --> C
```

- The diagram shows two trees and two small bushes aligned along a horizontal ground line.
- The leftmost diagram is upright; the middle is rotated clockwise; the rightmost is rotated further clockwise, showing perspective distortion.
- All three diagrams depict the same scene with identical elements, only differing in orientation.

</details>


---

**Q3. (a)** Find the coordinate vector $[x]_\beta$ of $x$ relative to the basis $\beta = \{b_1, b_2\}$, where  
$$
b_1 = \begin{bmatrix} 1 \\ -2 \end{bmatrix}, \quad b_2 = \begin{bmatrix} 5 \\ -6 \end{bmatrix}, \quad x = \begin{bmatrix} 4 \\ 0 \end{bmatrix}
$$  
**(5)**

**(b)** If a $3 \times 8$ matrix $A$ has rank 3, find $\dim \text{Null } A$, $\dim \text{Row } A$, and $\text{Rank } A^T$.  
**(5)**

**(c)** Let $A = \begin{bmatrix} -8 & -2 & -9 \\ 6 & 4 & 8 \\ 4 & 0 & 4 \end{bmatrix}$ and $W = \begin{bmatrix} 2 \\ 1 \\ -2 \end{bmatrix}$. Determine if $W$ is in $\text{Col } A$. Is $W$ in $\text{Null } A$?  
**(10)**

---

**Q4. (a)** Use coordinate vectors to test the linear independence of the set of polynomials:  
$1 - 2t^2 - 3t^3$, $t + t^3$, $1 + 3t - 2t^2$  
**(5)**

**(b)** Find basis for the row space, the column space and the null space of the matrix  
$$
A = \begin{bmatrix} 1 & -4 & 9 & -7 \\ -1 & 2 & -4 & 1 \\ 5 & -6 & 10 & 7 \end{bmatrix}
$$  
**(10)**

---

**Q5. (a)** Let $A = PDP^{-1}$, compute $A^4$ if  
$$
P = \begin{bmatrix} 5 & 7 \\ 2 & 3 \end{bmatrix}, \quad D = \begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}
$$  
**(5)**

**(b)** Diagonalize the matrix if possible  
$$
A = \begin{bmatrix} 4 & 0 & -2 \\ 2 & 5 & 4 \\ 0 & 0 & 5 \end{bmatrix}
$$  
[ Hint: Find $P$ and $D$ such that $AP = PD$, do not find $P^{-1}$ ]  
**(15)**

---

Linear Algebra MT 104

<!-- page 5 -->

Q4. For what value of $ a $ does the system have non-trivial solutions.  
$$
\begin{aligned}
x + 2y + z &= 0 \\
x + 3y + 6z &= 0 \\
2x + 3y + az &= 0
\end{aligned}
$$  
[05 Marks]

---

The End
