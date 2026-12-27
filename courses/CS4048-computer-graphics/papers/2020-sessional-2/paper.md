# 2020-sessional-2

National University of Computer and Emerging Sciences  
**CS418 Computer Graphics**  
Fall 2020 Sessional II Examination  

Time Allowed: 1 Hour  
Instructor: Dr. Omar Usman Khan  

---

**Q1** What is the purpose behind the usage of a Homogeneous Coordinate System for OpenGL transformations? If we consider the four homogeneous vertices $p_1 = (3, 4, 2, 0.5)$, $p_2 = (21, 32, 10, 4)$, $p_3 = (9, 12, 6, 1)$, and $p_4 = (18, 24, 12, 3)$, what object type can be formed from them?  
(5)

---

**Q2** Consider a world view centered at (0,0) and showing a view box using `gluOrtho2D(-5, 5, -5, 5)`. A triangle in this view box is transformed from one position to another. Both the before and after representation of this triangle is shown in the figures below. Show how this transformation can be made using the OpenGL transformation functions. For each of these functions, also provide the corresponding $4 \times 4$ sized transformation matrices as well.  
(6)


![Before Transformation grid with triangle](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|----|
| 1 |   |   |   |   |   |   |   |   |   |    |
| 2 |   |   |   |   |   |   |   |   |   |    |
| 3 |   |   |   |   |   |   |   |   |   |    |
| 4 |   |   |   |   |   |   |   |   |   |    |
| 5 |   |   |   |   |   |   |   |   |   |    |
| 6 |   |   |   |   |   |   |   |   |   |    |
| 7 |   |   |   |   |   |   |   |   |   |    |
| 8 |   |   |   |   |   |   |   |   |   |    |
| 9 |   |   |   |   |   |   |   |   |   |    |
|10 |   |   |   |   |   |   |   |   |   |    |

- The grid is 10x10 with dashed lines forming unit squares.
- A thick vertical dashed line separates columns 5 and 6.
- A thick horizontal dashed line separates rows 5 and 6.
- A shaded right triangle is in the top-right corner, with vertices at (1,10), (1,8), and (3,10).
- The point (2,6) is labeled near the top of the grid, but does not correspond to a vertex of the triangle.
- The triangle's hypotenuse runs from (1,10) to (3,10), and its vertical leg from (1,10) to (1,8).
```

Note: The grid is 10x10, with rows and columns indexed from 1 to 10. The shaded triangle occupies the top-right corner, bounded by the grid lines. The point (2,6) is labeled but not part of the triangle. The thick dashed lines at row 6 and column 6 are visual separators.

</details>
  

![After Transformation grid with triangle](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
|     | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|-----|---|---|---|---|---|---|---|---|---|----|
| 1   |   |   |   |   |   |   |   |   |   |    |
| 2   |   |   |   |   |   |   |   |   |   |    |
| 3   |   |   |   |   |   |   |   |   |   |    |
| 4   |   |   |   |   |   |   |   |   |   |    |
| 5   |   |   |   |   |   |   |   |   |   |    |
| 6   |   |   |   |   |   |   |   |   |   |    |
| 7   |   |   |   |   |   |   |   |   |   |    |
| 8   |   |   |   |   |   |   |   |   |   |    |
| 9   |   |   |   |   |   |   |   |   |   |    |
| 10  |   |   |   |   |   |   |   |   |   |    |
```

**Triangle vertices at:**
- (8, 3)
- (8, 5)
- (10, 5)

**Grid is 10x10, with thick lines dividing it into four 5x5 quadrants.**
**Triangle is located in the bottom-left quadrant.**
**All grid lines are thin except for the thick lines at row 6 and column 6.**

</details>


---

**Q3** Consider the function `cubeSurface()` given below which draws a square. Construct a cube by calling this function six times using suitable OpenGL transformation calls along with OpenGL matrix stack based operations. Note: do not change the body of the `cubeSurface()` code.  
(6)

```cpp
void cubeSurface() {
    glBegin(GL_QUADS);
    glVertex3f( 0.5,  0.5,  0.5);
    glVertex3f( 0.5, -0.5,  0.5);
    glVertex3f(-0.5, -0.5,  0.5);
    glVertex3f(-0.5,  0.5,  0.5);
    glEnd();
}
```

---

**Q4** Movement of objects are governed by the two equations, velocity $v = \frac{dx}{dt}$ and acceleration $a = \frac{dv}{dt}$. Within these equations, all terms such as gravity and other forces are considered. In this context, suppose a ball is moved horizontally using the ← and →, and jumping up and down using the ↑ and ↓ of the numeric keypad. Then,  

(a) Diagrammatically illustrate how $v$ and $a$ equations are linked to these keypad buttons  

(b) Explain the role of boundary conditions in this scenario  
(5)

---

Expected Attempt Time: 53 minutes  
Total Paper Marks: 22  
Paper Weightage: 15%
