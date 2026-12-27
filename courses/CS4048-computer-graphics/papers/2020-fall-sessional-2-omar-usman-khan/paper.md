# 2020-fall-sessional-2

Student Name/Roll Number :

<!-- Logo: National University of Computer and Emerging Sciences -->  
National University of Computer and Emerging Sciences  
**CS4035 Computer Graphics**  
Fall 2020 Sessional II  

Time Allowed: 1 Hour  
Instructor: Dr. Omar Usman Khan  

---

**Q1** Consider the different methods of providing vertices below. Present your reasoning of which approach will be faster. Can there be a scenario where both approaches give the same performance?  
(4)

```text
switch (opt_method) {
    case VM_Individual:
        glBegin(GL_TRIANGLE_STRIP);
        for ( int i=0; i<size; i+=3 ) {
            glVertex3f(data[i],data[i+1],data[i+2]);
        }
        glEnd();
        break;

    case VM_Array:
        glEnableClientState(GL_VERTEX_ARRAY);
        glVertexPointer(3,GL_FLOAT,3*sizeof(float), data);
        glDrawElements(GL_TRIANGLE_STRIP, size, GL_UNSIGNED_BYTE, data);
        glDisableClientState(GL_VERTEX_ARRAY);
        break;
}
```

**Q2** Using the edge cross product approach, determine the normal direction of the surface bounded by vertices (-1,1), (1,1), (1,-1), and (-1,-1).  
(4)

**Q3** What is the purpose behind the usage of a Homogeneous Coordinate System in OpenGL?  
(2)

**Q4** Consider the four homogeneous vertices $p_1 = (3,4,2,0.5)$, $p_2 = (24,32,16,4)$, $p_3 = (9,12,6,1)$, and $p_4 = (18,24,12,3)$, what object type can be formed from them?  
(3)

**Q5** Consider a world view below showing centered at (0,0) and a view box between -6 and 6 along x-axis, and -6 and 6 along y-axis. A triangle in this view box is transformed from one position to another. Both the before and after representation of this triangle are shown. Show how this transformation can be made using the OpenGL transformation functions.  
(5)


![12x12 grid diagram labeled "Before Transformation" showing a shaded right triangle in the bottom-right quadrant](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
|     | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | 10  | 11  | 12  |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| 1   |     |     |     |     |     |     |     |     |     |     |     |     |
| 2   |     |     |     |     |     |     |     |     |     |     |     |     |
| 3   |     |     |     |     |     |     |     |     |     |     |     |     |
| 4   |     |     |     |     |     |     |     |     |     |     |     |     |
| 5   |     |     |     |     |     |     |     |     |     |     |     |     |
| 6   |     |     |     |     |     |     |     |     |     |     |     |     |
| 7   |     |     |     |     |     |     |     |     |     |     |     |     |
| 8   |     |     |     |     |     |     |     |     |     |     |     |     |
| 9   |     |     |     |     |     |     |     |     |     |     |     |     |
| 10  |     |     |     |     |     |     |     |     |     |     |     |     |
| 11  |     |     |     |     |     |     |     |     |     |     |     |     |
| 12  |     |     |     |     |     |     |     |     |     |     |     |     |

- The grid is 12x12, with thick black lines dividing it into four 6x6 quadrants.
- The shaded right triangle is located in the bottom-right quadrant (rows 7-12, columns 7-12).
- The triangle occupies the bottom-right corner of the bottom-right quadrant, with vertices at:
  - (12,12) — bottom-right corner of the grid
  - (12,7) — bottom-left corner of the bottom-right quadrant
  - (7,12) — top-right corner of the bottom-right quadrant
- The shaded region is the triangle formed by connecting these three points, with the hypotenuse running from (12,7) to (7,12).
- The triangle is shaded with a gray, textured fill.
```

**Note**: The grid is divided by thick black lines at row 7 and column 7, forming four 6x6 quadrants. The shaded right triangle is in the bottom-right quadrant, occupying the lower-right triangular region bounded by the grid's bottom edge, right edge, and the diagonal from (12,7) to (7,12).

</details>
  

![12x12 grid diagram labeled "After Transformation" showing a shaded right triangle in the bottom-left quadrant](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
|     | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | 10  | 11  | 12  |
|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| 1   |     |     |     |     |     |     |     |     |     |     |     |     |
| 2   |     |     |     |     |     |     |     |     |     |     |     |     |
| 3   |     |     |     |     |     |     |     |     |     |     |     |     |
| 4   |     |     |     |     |     |     |     |     |     |     |     |     |
| 5   |     |     |     |     |     |     |     |     |     |     |     |     |
| 6   |     |     |     |     |     |     |     |     |     |     |     |     |
| 7   |     |     |     |     |     |     |     |     |     |     |     |     |
| 8   |     |     |     |     |     |     |     |     |     |     |     |     |
| 9   |     |     |     |     |     |     |     |     |     |     |     |     |
| 10  |     |     |     |     |     |     |     |     |     |     |     |     |
| 11  |     |     |     |     |     |     |     |     |     |     |     |     |
| 12  |     |     |     |     |     |     |     |     |     |     |     |     |
```

**Shaded region:**
- The shaded right triangle occupies the bottom-left quadrant of the grid (rows 1–6, columns 1–6).
- The triangle has vertices at:
  - (6,1) — bottom-left corner of the quadrant
  - (6,2) — bottom edge, one unit right
  - (5,1) — left edge, one unit up
- The shaded area is the triangle formed by connecting these three points.

**Grid structure:**
- The 12x12 grid is divided into four 6x6 quadrants by thick black lines at row 7 and column 7.
- The shaded triangle is entirely within the bottom-left 6x6 quadrant.
- All other cells are unshaded and empty.

**Note:** The triangle is a right triangle with legs of length 1 unit, occupying the bottom-left corner of the bottom-left quadrant.

</details>


**Q6** What three pieces of information are required for the presence of a camera in OpenGL?  
(2)

---

Expected Attempt Time: 50 minutes  
Total Paper Marks: 20  
Paper Weightage: 15%
