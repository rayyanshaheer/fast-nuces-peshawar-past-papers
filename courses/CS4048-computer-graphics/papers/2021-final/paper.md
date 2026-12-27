# 2021-final

Student Name/Roll Number :

National University of Computer and Emerging Sciences  
CS4035 Computer Graphics  
Fall 2021 Final Examination  

Time Allowed: 3 Hours  
Instructor: Dr. Omar Usman Khan  

---

**Q1** Draw the graphics pipeline used by operating systems for classical GUI applications. How do applications based on computer graphics (e.g. games) interact with this pipeline?  
(4)

**Q2** What are the roles of Window Manager, Display Manager, and Display/Video Adapter? Mention example tool names wherever possible.  
(4)

**Q3** Determine the (a) Framebuffer size, and (b) Framebuffer memory bandwidth, given a 256 color space screen, 800×600 screen resolution, and 25 frames per second refresh rate.  
(3)

**Q4** From a geometrical and computational perspective, what are the issues with the usage of triangular meshes to draw our objects?  
(3)

**Q5** A cube needs to be moved around along the x and z axis of a 3D world coordinate space. Associate this movement with the following keys of your keyboard using suitable OpenGL code.  
(6)  
*[Figure: Keyboard keys W, A, S, D arranged in a cross: W above, A left, S below, D right]*

**Q6** In OpenGL, why can't we use code like the following instead of relying on `glutDisplayFunc(display);` and `glutMainLoop();`?  
(3)  
```text
while(1) {
    display();
}
```

**Q7** In OpenGL, what are the roles of the sub-libraries GL, GLU, GLUT, and GLEW?  
(3)

**Q8** A GL_POLYGON mesh is used to draw a surface represented by vertices (0, 0), (1, 0), (2, 1), (3, 0), (3, 3), and (0, 3). Draw the shape as drawn by OpenGL and give explanation where needed.  
(3)

---

**Q9** Consider a game map that may be fitted entirely in a 2 × 2 × 2 world coordinate space defined using `glOrtho(-1, 1, -1, 1, -1, 1)`. Design a cube that encloses this entire space, such that its surfaces take on portions of the texture image given below. You may use the OpenGL routines `glEnable()`, `glBindTexture()`, `glBegin()`, `glEnd()`, `glTexCoord2f()`, and `glVertex3f()`  
(5)  


**Q10** Consider a world view below showing centered at (0,0) and a view box between -6 and 6 along x-axis, and -6 and 6 along y-axis. A circle in this view box is transformed from one position to an ellipse in another. Both the before and after representation of this transformation are shown. Show how this transformation can be made using the OpenGL transformation functions in the minimum number of steps.  
(5)  

![Two grids: left labeled "Before Transformation" with a circle, right labeled "After Transformation" with an ellipse](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
|       | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|-------|---|---|---|---|---|---|---|---|---|----|----|----|----|----|----|----|
| 1     |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 2     |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 3     |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 4     |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 5     |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 6     |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 7     |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 8     |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 9     |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 10    |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 11    |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 12    |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 13    |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 14    |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 15    |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 16    |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |

**Before Transformation:**
- A circular black shape centered at approximately (5, 5) to (9, 9) in a 16x16 grid.
- The grid is divided into four quadrants by thick black lines at row 8 and column 8.

**After Transformation:**
- The circular shape is transformed into a vertical ellipse.
- The ellipse is centered at approximately (11, 11) to (15, 15).
- The grid structure remains the same with thick lines at row 8 and column 8.
```

**Note:** The grid is 16x16, with thick lines dividing it into four 8x8 quadrants. The object moves from the top-left quadrant to the bottom-right quadrant and changes shape from circular to vertically elongated.

</details>

<!-- page 2 -->

Student Name/Roll Number :

---

Q11 What would the $4 \times 4$ GL_MODELVIEW matrix look like for the following operations:

```cpp
glMatrixMode(GL_MODELVIEW);
glLoadIdentity();
glTranslatef(1,0,0);
glRotatef(w, 0, 0, 1);
glTranslatef(0, 2, 0);
```

(5)

Q12 Movement of objects are governed by the two equations; velocity $v = \frac{ds}{dt}$ and acceleration $a = \frac{dv}{dt}$. Within these equations, all terms such as gravity and other forces are considered. In this context, suppose a ball is moved horizontally using the $\leftarrow$ and $\rightarrow$, and jumping up and down using the $\uparrow$ and $\downarrow$ of the numeric keypad. Then,

(a) Diagrammatically illustrate how $v$ and $a$ equations are linked to these keypad buttons.

(b) Explain the role of boundary conditions in this scenario.

(c) What is the link of glutTimerFunc() with the equations for $v$ and $a$.

(5)

Q13 Design a bitmap mask for any two characters of english alphabet. Each alphabet should have a mask size of $8 \times 6$ ($16 \times 6$ for both). Manipulate the pixel drawing mechanism using glBitmap(w, h, offx, offy, scrx, scry, mask) such that any time a user presses the character using the keyboard, the appropriate bitmap is rendered at the center of the screen.

(6)

Q14 Represent the compilation pipeline of shader programs, along with its various objects, as a diagram, from both CPU and GPU perspective.

(4)

Q15 A graphical object is passing through a shading pipeline. The shaders of this pipeline are given below (first is a vertex shader, second is a fragment shader). Describe what these two shaders are doing to the object. Note that default or built-in memory location names are used as input and output.

```cpp
void main() {
    vec4 A = gl_Vertex;
    A.xy = A.yx * 0.5;
    vec4 V = vec4(1, 0, 0, 0);
    mat4 M = mat4(V, V.yzxw, V.yzxw, V.xzwx);
    gl_Position = M*A;
}
void main() {
    gl_FragColor = vec4(0, 1, 0, 1);
}
```

(4)

Q16 How is variable scope maintained both inside shaders, as well as across shaders?

(3)

---

Expected Attempt Time: 158 minutes  
Total Paper Marks: 66  
Paper Weightage: 50%

2
