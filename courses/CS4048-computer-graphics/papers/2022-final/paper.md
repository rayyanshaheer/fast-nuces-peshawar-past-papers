# 2022-final

Student Name/Roll Number :

National University of Computer and Emerging Sciences  
**CS4035 Computer Graphics**  
Fall 2022 Final Examination  

Time Allowed: 3 Hours  
Instructor: Dr. Omar Usman Khan  

---

**Q1** What are the roles of Window Manager, Display Manager, and Display/Video Adapter? Mention example tool names wherever possible.  

(4) (CLO: 1)

**Q2** Draw the graphics pipeline used by operating systems for classical GUI applications. How do applications based on computer graphics (e.g. games) interact with this pipeline?  

(4) (CLO: 1)

**Q3** Consider 8 vertex points (labelled $v_1, v_2, \dots, v_8$), that are arranged around a circle with origin at (0,0). How will OpenGL interconnect these points when the mesh type is  

(a) GL_LINES, (b) GL_LINE_STRIP, (c) GL_POLYGON, (d) GL_TRIANGLES, (e) GL_TRIANGLE_FAN, (f) GL_QUADS, and (g) GL_QUAD_STRIP  

(5) (CLO: 1)

**Q4** A cube needs to be moved around along the x and z axis of a 3D world coordinate space. Associate this movement with the following keys of your keyboard using suitable OpenGL code.  
W  
A S D  

(6) (CLO: 1)

**Q5** Draw a basic skeletal structure of a cylinder (see below) using suitable OpenGL calls. The minimal code for drawing a single circle is given.  

(6) (CLO: 1)  
```cpp
double theta = 2 * M_PI / 360;
glBegin(GL_LINE_LOOP);
    for (i = 0; i < 360; i++) {
        x = cos(i*theta);
        y = sin(i*theta);
        glVertex2f(x, y);
    }
glEnd();
```

![Skeletal structure of a cylinder](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Top circular edge] --> B[Horizontal parallel lines forming cylindrical surface]
    B --> C[Bottom circular edge]
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style C fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#fff,stroke:#333,stroke-width:2px
```

- The diagram represents a skeletal cylinder with two circular ends connected by parallel horizontal lines.
- The top and bottom edges are curved, forming the circular bases.
- The side is composed of evenly spaced horizontal lines, suggesting a wireframe or mesh structure.
- No internal components or annotations are present.

</details>


**Q6** Consider a game map that may be fitted entirely in a $2 \times 2 \times 2$ world coordinate space defined using `glOrtho(-1, 1, -1, 1, -1, 1)`. Design a cube that encloses this entire space, such that its surfaces take on portions of the texture image given below. For your answer, provide only code that is required in the `display()` function used for drawing.  

(5) (CLO: 3)  

![Texture image of a cross-shaped sky with clouds](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Cross-shaped sky with clouds] --> B[Top horizontal bar: sky with scattered clouds]
    A --> C[Vertical bar: sky with clouds extending downward]
    B --> D[Center intersection: dense cloud cluster]
    C --> D
    D --> E[Bottom horizontal bar: sky with clouds continuing across]
```

- The diagram is a cross-shaped composition where the horizontal and vertical bars represent sky regions with clouds.
- The center intersection features a denser, more prominent cloud cluster.
- The entire structure is rendered in grayscale, suggesting a texture image rather than a schematic or graph.

</details>


**Q7** Consider a world view below showing centered at (0,0) and a view box between -6 and 6 along x-axis, and -6 and 6 along y-axis. A circle in this view box is transformed from one position to an ellipse in another. Both the before and after representation of this transformation are shown. Show how this transformation can be made using the OpenGL transformation functions in the minimum number of steps.  

(5) (CLO: 2)  

![Two grids: left shows a circle centered at origin, right shows an ellipse centered at origin, both within a -6 to 6 view box](assets/fig_p01_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|----|----|----|----|----|----|----|
| 1 |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 2 |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 3 |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 4 |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 5 |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 6 |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 7 |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 8 |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 9 |   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 10|   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 11|   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 12|   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 13|   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 14|   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 15|   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |
| 16|   |   |   |   |   |   |   |   |   |    |    |    |    |    |    |    |

**Before Transformation (Left Grid):**
- Circle centered at (8,8) — assuming 16x16 grid with origin at center (8,8).
- Circle spans from row 5 to 11 and column 5 to 11 (approximately 6 units diameter).
- Grid has thick black lines at row 8 and column 8 (origin).

**After Transformation (Right Grid):**
- Ellipse centered at (8,8).
- Vertically elongated: spans from row 3 to 13 (height ~10 units), column 8 to 9 (width ~2 units).
- Same thick black lines at row 8 and column 8.

Note: Grid is 16x16, with origin at (8,8). The circle is transformed into a vertical ellipse, suggesting a vertical scaling (stretch) transformation.

</details>


**Q8** What is the purpose behind the usage of a Homogeneous Coordinate System in OpenGL?  

(2) (CLO: 1)

1

<!-- page 2 -->

Student Name/Roll Number :

---

**Q9** Suppose some OpenGL code is written in a function `drawSquare()` to draw a 1×1 square on the screen. Use the Matrix Stack feature to construct 4 equally sized squares arranged in a 2×2 grid. You will need to use `glTranslatef()` function to control the movements. Do not use any for loops in your code.  

(6) (CLO: 2)

**Q10** In the code below, a cube is falling from the top of the window to a line at the bottom of the screen. Modify the boundary conditions so that a bouncing behavior is given.  

(6) (CLO: 5)

```cpp
g = -9.8;
float dy, dt = 1/25;
void display() {
    drawLineAtBottom();
    glTranslatef(0, dy, 0);
    drawCubeAtTop();
    glFlush();
    glutSwapBuffers();
}
void timer(int x) {
    vy += dt * g;
    dy += dt * vy;
    glutPostRedisplay();
    glutTimerFunc(dt*1000, timer, x+1);
}
int main(int argc, char **argv) {
    glutInit(&argc, argv);
    glutInitWindowSize(300, 300);
    glutTimerFunc(dt*1000, timer, 0);
    glutDisplayFunc(display);
    glutMainLoop();
}
```

**Q11** Movement of objects are governed by the two equations: velocity $v = \frac{dx}{dt}$ and acceleration $a = \frac{dv}{dt}$. Within these equations, all terms such as gravity and other forces are considered. In this context, suppose a ball is moved horizontally using the ← and →, and jumping up and down using the ↑ and ↓ buttons of the numeric keypad. Then,  

(a) Diagrammatically illustrate how $v$ and $a$ equations are linked to these keypad buttons.  

(b) Explain the boundary conditions in this scenario.  

(c) What is the link of `glutTimerFunc()` with the equations for $v$ and $a$.  

(5) (CLO: 5)

**Q12** If a 1×1×1 cube is located at the center of a screen, what would be the values of `gluLookAt()` if a camera needs to look at it straight from the top?  

(4) (CLO: 3)

**Q13** Differentiate between Model View and Projection matrices. How are they used, and also provide an explanation of why identity matrices are usually loaded immediately after they are called.  

(4) (CLO: 3)

**Q14** Design a 20×10 bitmap mask where the first 10×10 portion is for the number 0, and the second 10×10 portion is for the number 1. Link the bitmap to your keyboard such that when a user clicks on up arrow, 1 should be displayed at the center of the screen. Likewise, when a user clicks on down arrow, 0 should be displayed at the center of the screen. For pixel drawing, refer to the function `glBitmap(w, h, offx, offy, scrx, scry, mask)`  

(6) (CLO: 3)

**Q15** In Blender, what do the numeric keypad buttons 7, 1, and 3 do?  

(3) (CLO: 6)

---

CLO1: Understand the basics of Graphics with hands on experience using OpenGL and Blender  
CLO2: Be able to apply multiple transformations simultaneously on various entities in a graphics coordinate space  
CLO3: Design basic scenes with integrated objects, textures, cameras, views, and lighting  
CLO4: Create complex objects in Blender and integrate them in a graphics application  
CLO5: Understand basic physic models and apply them on objects in a graphics application  
CLO6: Develop a basic understanding of Advanced Graphic Toolchains  

Expected Attempt Time: 168 minutes  
Total Paper Marks: 71  
Paper Weightage: 50%
