# 2016-spring-final

National University  
of Computer & Emerging Sciences Peshawar Campus  

**Program:** CS 114 (A,B)  
**Examination:** Final  
**Total Marks:** 90 | **Weightage:** 50  
**Course:** Linear Algebra  
**Date:** 23/05/2016  
**Instructor:** Adnan Khan  

---

**NOTE:** Attempt all questions.

---

### Q1. (a)  
Let $ T: \mathbb{R}^2 \to \mathbb{R}^3 $ be a linear transformation with  
$ T(x_1, x_2) = (2x_1 - x_2, \; -3x_1 + x_2, \; 2x_1 - 3x_2) $.  
Find $ \mathbf{x} $ such that $ T(\mathbf{x}) = \begin{bmatrix} 0 \\ -1 \\ -4 \end{bmatrix} $.  
**(5)**

---

### Q1. (b)  
Intersections in England are often constructed as one-way "roundabouts", such as the one shown in figure. Assume the traffic must travel on the directions shown. Find the general solution of the network flow. Find the smallest possible value of $ x_6 $.  
**(10)**


![Network flow diagram with nodes A, B, C, D, E, F and flows x1 to x6, with given constants 50, 100, 80, 100, 120, 150](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A -->|x1| F
    F -->|x6| E
    E -->|x5| D
    D -->|x4| C
    C -->|x3| B
    B -->|x2| A

    subgraph Inflows
        A <-|100| A_in
        B <-|50| B_in
        D <-|150| D_in
    end

    subgraph Outflows
        C -->|120| C_out
        E -->|80| E_out
        F -->|100| F_out
    end
```

- Nodes A, B, C, D, E, F form a circular one-way traffic roundabout.
- Edges are labeled with variables x1 to x6 representing traffic flow between consecutive nodes.
- External inflows: 100 into A, 50 into B, 150 into D.
- External outflows: 120 from C, 80 from E, 100 from F.
- All flows are directed clockwise around the roundabout.

</details>


---

### Q2. (a)  
Construct a $ 3 \times 3 $ nonzero matrix $ A $ such that the vector $ \begin{bmatrix} 2 \\ -1 \\ 1 \end{bmatrix} $ is a solution of $ A\mathbf{x} = \mathbf{0} $.  
Justify your answer.  
**(5)**

---

### Q2. (b)  
The inverse of the partitioned matrix  
$$
\begin{bmatrix}
0 & 0 & 0 \\
C & I & 0 \\
A & B & I
\end{bmatrix}
\quad \text{is} \quad
\begin{bmatrix}
I & 0 & 0 \\
Z & I & 0 \\
X & Y & I
\end{bmatrix}
$$  
Find $ X, Y $ and $ Z $ in terms of $ A, B $ and $ C $.  
**(5)**

---

### Q2. (c)  
A rotation on a computer screen is sometimes implemented as the product of two shear-and-scale transformations, which can be calculated as the product of two image actually appears in the terms of screen pixel (the screen consists of row and columns of small dots, called pixels). The first transformation $ A_1 $ shears vertically, and then compresses each column of pixels; the second transformation $ A_2 $ shears horizontally and then stretches.  
**(10)**

---

Linear Algebra MT 104
