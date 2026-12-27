# 2022-sessional-2

2. What would be the 32-bit floating point IEEE-754 representation of the number 18.625? Show your working.

```
    2 | 18
    2 | 9 - 0
    2 | 4 - 1
    2 | 2 - 0
        1 - 0

(18)₁₀ = (10010)₂
(0.625)₁₀ = (101)₂

0.625 × 2 = 1.25
0.25 × 2 = 0.5
0.5 × 2 = 1.0

→ 10010.101

Exponent: 4 + 127 = 131
(131)₁₀ = (10000011)₂

Mantissa = 0010101 (padded to 23 bits)

S Exp     Man
0 10000011 00101010000000000000000

1-bit  8-bit     23-bit
```

3. Consider a scenario in which there are two vectors on a 2-D plane $v_1$ and $v_2$. The polygon created by using these vectors as its two sides has the area of 4.1.


![Diagram showing vectors v1 and v2 forming a parallelogram](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Origin] -->|v1| B
    A -->|v2| C
    B --> D
    C --> D
```

- The diagram shows two vectors, v1 (horizontal) and v2 (vertical), originating from a common point (origin).
- The vectors form two adjacent sides of a parallelogram (rectangle in this case), with the fourth vertex labeled as D.
- The dashed lines indicate the completion of the parallelogram, implying the vector addition v1 + v2.

</details>


The vectors $v_1$ and $v_2$ are multiplied with the matrix $m$ to get $v_1'$ and $v_2'$ respectively:
$$
m = \begin{bmatrix} 3 & 1 \\ 2 & 2 \end{bmatrix}
$$

What will be the area of the parallelogram which has $v_1'$ and $v_2'$ as its sides?

```
det(m) = (3×2) - (2×1)
       = 6 - 2
       = 4

Now just multiply the area with the determinant
= 4 × 4.1
= 16.4
```

Numerical Computing (Fall 2022 - Sessional - I)
