# 2020-fall-final

Student Name Roll Number

National University of Computer and Emerging Sciences  
**CS418 Computer Graphics**  
Fall 2020 Final Examination  

Time Allowed: 2 Hours  
Instructor: Dr. Omar Usman Khan  

---

**Q1** From a geometrical and computational perspective, what are the issues with usage of quadrilateral meshes to draw our objects?  
(3)

**Q2** Consider 8 vertex points (labelled $v_1, v_2, \dots, v_8$), that are arranged around a circle with origin at (0,0). How will OpenGL interconnect these points when the mesh type is  

(a) GL_LINES, (b) GL_LINE_STRIP, (c) GL_POLYGON, (d) GL_TRIANGLES, (e) GL_TRIANGLE_FAN, (f) GL_QUADS, and (g) GL_QUAD_STRIP  
(7)

**Q3** An OpenGL animation needs to run at 25 frames per second. Design a GLUT timer for this.  
(4)

**Q4** A cube needs to be moved around along the x and z axis of a 3D world coordinate space. Associate this movement with the following keys of your keyboard using suitable OpenGL code:  
```
    W
  A S D
```
(6)

**Q5** Draw a basic skeletal structure of a cylinder (see below) using suitable OpenGL calls.  
(6)  

![basic skeletal structure of a cylinder](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Top Circular Base] --> B[Cylindrical Lateral Surface]
    B --> C[Bottom Circular Base]
```

- The diagram represents a 3D cylinder with two parallel circular bases connected by a curved lateral surface.
- The lateral surface is shaded with horizontal lines to indicate depth and curvature.
- The cylinder is shown in an isometric perspective, tilted to reveal both bases and the side surface.

</details>


**Q6** Suppose a screen has a resolution of 10x10 pixels. A pixel location on this grid can only have a value of 1 or 0. Pixel row positions are numbered from 0 to 9. Likewise, pixel column positions are also numbered from 0 to 9. If a line is to be drawn from point (0,0) to (8,5), which pixel locations would have to be marked along the line path? (Use the line equation to compute the points and draw them on a 10x10 grid, assuming $\Delta x = \Delta y = 1$)  
(6)

**Q7** Consider a game map that may be fitted entirely in a $2 \times 2 \times 2$ world coordinate space defined using `glOrtho(...)`. Design a cube that encloses this entire space, such that its surfaces take on portions of the texture image given below. You may use the OpenGL routines `glEnable()`, `glBindTexture()`, `glBegin()`, `glEnd()`, `glTexCoord2f()`, and `glVertex3f()`.  
(5)  


**Q8** Design a bitmap mask for any two alphabets of English. Each alphabet should have a mask size of 8 × 6. Manipulate the pixel drawing mechanism using `glBitmap(w, h, offx, offy, scrx, scry, mask)` such that any time a user chooses the alphabet using the keyboard, the appropriate bitmap is rendered on the screen.  
(6)

---

Expected Attempt Time: 92 minutes  
Total Paper Marks: 43  
Paper Weightage: 50%
