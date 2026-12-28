# legacy-unsorted

21) Write the expression for the following boundary extraction? (Marks:4)


![Grids labeled A, B, A ⊕ B, β(A) with structuring element B showing origin](assets/fig_p01_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```markdown
|       | 1     | 2     | 3     | 4     | 5     | 6     | 7     | 8     | 9     | 10    | 11    | 12    | 13    | 14    | 15    | 16    |
|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| 1     | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| 2     | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| 3     | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| 4     | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| 5     | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |

**Grid A (top-left):**
- 5 rows, 16 columns.
- Most cells are shaded, except for a few white cells at positions: (2,4), (2,14), (3,4), (3,14).
- Some shaded cells contain small black marks (like ticks or arrows), but these are not part of the grid structure and are ignored per instruction.

**Grid B (top-right):**
- 3 rows, 3 columns.
- Origin marked at top-left cell (1,1).
- All cells are shaded.

**Grid A ⊕ B (bottom-left):**
- 5 rows, 16 columns.
- Shaded cells form a pattern: alternating blocks of shaded and unshaded cells.
- Specifically, shaded in columns: 1-2, 5-6, 9-10, 13-14.
- All other cells are white.

**Grid β(A) (bottom-right):**
- 5 rows, 16 columns.
- Shaded cells form a pattern: shaded in columns 1-2, 5-6, 9-10, 13-14, and also in column 16.
- All other cells are white.
```

**Note:** The diagram represents morphological operations on binary images. Grid A is the original image, B is the structuring element (with origin at top-left), A ⊕ B is the erosion of A by B, and β(A) is the closing of A (likely dilation followed by erosion, or another morphological operation). The exact operation for β(A) is not specified, but its pattern is shown.

</details>


22) Let A denote the set shown shaded in the following figure. Refer to the structuring element shown (the black dots denote the origin). Sketch the result of the following morphological operations. (Marks:8)

(a) $(A \ominus B^1) \oplus B^2$

(b) $(A \ominus B^1) \oplus B^2$

(c) $(A \ominus B^1) \oplus B^3$

(d) $(A \ominus B^2) \oplus B^2$


![Shaded region labeled A, with four structuring elements B¹, B², B³, B⁴ shown below](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Shaded region labeled A] --> B1[B¹: Rectangle of height L, width L/4]
    A --> B2[B²: Cross shape with arms of length L/4]
    A --> B3[B³: Rectangle of height L/2, width L/2]
    A --> B4[B⁴: Ellipse of width L]
```

- The main shaded region A is a rectangular grid with internal divisions, labeled with dimensions L.
- Below A are four distinct structuring elements: B¹ (vertical rectangle), B² (cross), B³ (square), B⁴ (ellipse), each with labeled dimensions.
- All elements are presented in a 2D planar layout with no directional flow or hierarchy beyond the connection from A to each B.

</details>


Digital Image Processing  

Scanned by CamScanner

<!-- page 2 -->

23) What type of geometric transformation is applied on each image given as follows (provide their expression): (Marks: 8)


![Four images showing geometric transformations of a house-shaped figure: top-left original, top-right shifted right, bottom-left scaled up, bottom-right rotated](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Original House Shape] --> B[Shifted Right]
    A --> C[Scaled Up]
    A --> D[Rotated]
    
    B -->|Translation: +x| E[(x+Δx, y)]
    C -->|Scaling: k>1| F[(k·x, k·y)]
    D -->|Rotation: θ around origin| G[(x·cosθ - y·sinθ, x·sinθ + y·cosθ)]
```

- Top-left: Original house shape with base from (1,0) to (3,0) and peak at (2,2).
- Top-right: Same shape shifted right; base from (3,0) to (5,0), peak at (4,2).
- Bottom-left: Scaled-up version; base from (0,2) to (4,2), peak at (2,6).
- Bottom-right: Rotated shape; key points labeled (4.3, 7.2) and (2.1, 4.5), suggesting rotation about origin.

</details>


24) With reference to the image shown, give the structuring element and morphological operation(s) that produced each of the results shown in images (a) through (d). Show the origin of each structuring element clearly. The dashed lines show the boundary of the original set and are included only for reference. Note that in (d) all corners are rounded. (Marks: 8)



Digital Image Processing  
Scanned by CamScanner

<!-- page 3 -->

# Digital Image Processing

---

**18)** Write an expression for each of the following distances: (Marks-6)  
a. Euclidean Distance  
b. D4 or City-Block Distance  

c. D8 or Chessboard Distance  

---

**17)** Write the expression of bilinear interpolation and using that expression calculate the value of the point P as given in the following figure: (Marks-4)  


![Bilinear interpolation diagram with points Q₁,₁=200, Q₁,₂=150, Q₂,₁=100, Q₂,₂=200, and point P at (x_c=14, y_c=6)](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    subgraph Grid
        Q11[Q₁,₁=200] -->|x₁=10| Q12[Q₁,₂=150]
        Q21[Q₂,₁=100] -->|x₂=20| Q22[Q₂,₂=200]
        Q11 -->|y₁=2| Q21
        Q12 -->|y₂=8| Q22
    end
    P[P] -->|x_c=14, y_c=6| Q11
    P -->|x_c=14, y_c=6| Q12
    P -->|x_c=14, y_c=6| Q21
    P -->|x_c=14, y_c=6| Q22
```

- The diagram shows a 2x2 grid of known points Q₁,₁, Q₁,₂, Q₂,₁, Q₂,₂ with coordinates (x₁,y₁), (x₁,y₂), (x₂,y₁), (x₂,y₂) respectively.
- Point P lies inside the grid at (x_c=14, y_c=6), requiring bilinear interpolation from the four corner values.
- The x-axis spans from x₁=10 to x₂=20; the y-axis spans from y₁=2 to y₂=8.

</details>
  

---

**19)** Compute 2D Discrete Fourier Transform of given 4 x 4 grey scale image I and corresponding inverse DFT. (Marks-4)  

$$
I = 
\begin{bmatrix}
1 & 1 & 1 & 1 \\
1 & 1 & 1 & 1 \\
1 & 1 & 1 & 1 \\
1 & 1 & 1 & 1 \\
\end{bmatrix}
$$

---

**20)** Consider the following image: Think about what the histogram for this image would look like. What would happen if we used a single threshold value? (Marks-2)  

  

---

Digital Image Processing  
Scanned by CamScanner

<!-- page 4 -->

21) Write the expression for the following boundary extraction? (Marks: 4)


![Grid diagrams showing sets A, B, A ⊕ B, and β(A) with shaded regions and origin marked](assets/fig_p04_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

|       | 1     | 2     | 3     | 4     | 5     | 6     | 7     | 8     | 9     | 10    |
|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| **1** | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| **2** | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| **3** | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| **4** | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |

*Note: Grid A (top-left) has shaded regions with some white cells (e.g., row 2, col 3 and 4; row 3, col 3 and 4).*

---

|       | 1     | 2     | 3     | 4     | 5     | 6     | 7     | 8     | 9     | 10    |
|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| **1** | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| **2** | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| **3** | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| **4** | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |

*Note: Grid B (top-right) is a 3x3 grid with origin at top-left corner. Shaded cells: (1,1), (1,2), (2,1), (2,2), (3,1), (3,2).*

---

|       | 1     | 2     | 3     | 4     | 5     | 6     | 7     | 8     | 9     | 10    |
|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| **1** | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| **2** | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| **3** | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| **4** | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |

*Note: Grid A ⊕ B (bottom-left) shows XOR result: shaded where A and B differ. White cells appear where A and B both shaded or both unshaded. Specifically, white cells in rows 2-3, columns 3-4, and row 4, columns 3-4.*

---

|       | 1     | 2     | 3     | 4     | 5     | 6     | 7     | 8     | 9     | 10    |
|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|
| **1** | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| **2** | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| **3** | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |
| **4** | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] | [SHADED] |

*Note: Grid β(A) (bottom-right) shows erosion or dilation result: shaded cells form a pattern with white stripes in rows 2 and 3, columns 2-9, and row 4, columns 2-9. Specifically, white cells: row 2, cols 2-9; row 3, cols 2-9; row 4, cols 2-9.*

</details>


22) Let A denote the set shown shaded in the following figure. Refer to the structuring element shown (the black dots denote the origin). Sketch the result of the following morphological operations. (Marks: 8)

(a) $(A \oplus B^{\circ}) \oplus B^{\circ}$  

(b) $(A \oplus B^{\circ}) \oplus B^{\circ}$  

(c) $(A \oplus B^{\circ}) \oplus B^{\circ}$  

(d) $(A \oplus B^{\circ}) \oplus B^{\circ}$


![Diagram showing a shaded rectangular region A, and four structuring elements B¹, B², B³, B⁴ with their shapes and dimensions labeled](assets/fig_p04_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Shaded Region A] --> B1[B¹: Rectangle, height L, width L/4]
    A --> B2[B²: Cross, arms of length L/4, width L/4]
    A --> B3[B³: Rectangle, width L/2, height L/2]
    A --> B4[B⁴: Ellipse, major axis L, minor axis L/2]
```

- The main shaded region A is a rectangular area with internal grid lines and a curved lower boundary.
- Structuring elements B¹, B², B³, B⁴ are shown below A with labeled dimensions.
- All structuring elements are labeled with their respective shapes and dimensions as per the diagram.

</details>


Digital Image Processing  
Scanned by CamScanner

<!-- page 5 -->

23) What type of geometric transformation is applied on each image given as follows (provide their expression): (Marks:8)


![Four images showing geometric transformations of a house-shaped figure with coordinate labels](assets/fig_p05_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[House shape at (4.9, 7.9)] --> B[House shape shifted right, same y-coordinate]
    B --> C[House shape enlarged, base from (5,2) to (9,2)]
    C --> D[House shape rotated 90° counterclockwise, vertex at (2, 4.9), point at (4.9, 7.9)]
```

- Top-left: Original house shape centered at approximately (4.9, 7.9) on a grid.
- Top-right: House shifted right along x-axis, y-coordinate unchanged.
- Bottom-left: House scaled larger, base spans from x=5 to x=9 at y=2.
- Bottom-right: House rotated 90° counterclockwise; original top point (4.9, 7.9) now at (2, 4.9) on the left edge.

</details>


24) With reference to the image shown, give the structuring element and morphological operation(s) that produced each of the results shown in images (a) through (d). Show the origin of each structuring element clearly. The dashed lines show the boundary of the original set and are included only for reference. Note that in (d) all corners are rounded. (Marks:8)


![Original U-shaped figure and four transformed versions labeled (a), (b), (c), (d)](assets/fig_p05_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Original U-shaped figure] --> B[(a)]
    A --> C[(b)]
    A --> D[(c)]
    A --> E[(d)]
```

- The original U-shaped figure is shown at the top center.
- (a) shows a U-shape with an inner rectangular cutout, forming a double-U or frame-like structure.
- (b) shows a U-shape with two small square cutouts at the bottom corners and vertical dashed lines on the sides.
- (c) shows a U-shape with two rounded vertical arms and vertical dashed lines on the sides.
- (d) shows a U-shape with rounded inner corners and a smooth, continuous curve forming the bottom.

</details>


Digital Image Processing


Scanned by CamScanner

<!-- page 6 -->

# Digital Image Processing

---

**17** Write an expression for each of the following distances: (Marks: 3)

a. Euclidean Distance  
b. D4 or City-Block Distance  

c. D8 or Chessboard Distance  

---

**18** Write the expression of bilinear interpolation and using that expression calculate the value of the point P as given in the following figure: (Marks: 4)


![Bilinear interpolation diagram with points Q_{0,0}=100, Q_{0,1}=150, Q_{1,0}=160, Q_{1,1}=200, and point P at (x_0 + 0.4, y_0 + 0.6)](assets/fig_p06_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    subgraph Grid
        Q00[Q_{0,0}=100] -->|x1=6| Q01[Q_{0,1}=150]
        Q10[Q_{1,0}=160] -->|x2=14| Q11[Q_{1,1}=200]
        Q00 -->|y0=2| Q10
        Q01 -->|y1=6| Q11
    end
    P[P] -->|x_0 + 0.4, y_0 + 0.6| Q11
```

- The diagram shows a 2x2 grid of points with coordinates and values: Q_{0,0}=100 at (x1=6, y0=2), Q_{0,1}=150 at (x1=6, y1=6), Q_{1,0}=160 at (x2=14, y0=2), Q_{1,1}=200 at (x2=14, y1=6).
- Point P is located at (x_0 + 0.4, y_0 + 0.6), which lies between Q_{0,0} and Q_{1,1} in the grid.
- The axes are labeled with y-values (2, 6, 8) and x-values (6, 14, 18).

</details>
  

---

**19** Compute 2D Discrete Fourier Transform of given 4 x 4 grey scale image I and corresponding inverse DFT. (Marks: 4)

$$
I = 
\begin{bmatrix}
1 & 1 & 1 & 1 \\
1 & 1 & 1 & 1 \\
1 & 1 & 1 & 1 \\
1 & 1 & 1 & 1 \\
\end{bmatrix}
$$

---

**20** Consider the following image. Think about what the histogram for this image would look like. What would happen if we used a single threshold value? (Marks: 2)

  

---

Digital Image Processing  
Scanned by CamScanner

<!-- page 7 -->

Note: The paper is really easy peasy don't confuse yourself by yourself.

---

## Section II

[Marks: 12+4+4]

### Question # 02)

A. Explain the following imaging concepts in at most two to three lines:

1. Bit depth  
2. Contrast  
3. Sampling  
4. DPI (dots per inch)  
5. Saturation  
6. Brightness  
7. Quantization  
8. Relationship between contrast and bit depth  
9. Linear vs Non Linear Filters  
10. Blurred Image  
11. Convolution vs Correlation  
12. Isotropic Filters  

B. What is m (or mixed) connectivity of two pixels (also state condition)? How 8-connectivity can generate ambiguity?

C. Consider the following two 8-bit images I and J. Perform the following operations: Union of I and J, intersection of I and J, complement of I, difference (I-J).

| I = | 25 | 36 |
|-----|----|----|
|     | 150| 190|

| J = | 254 | 136 |
|-----|-----|-----|
|     | 150 | 20  |

---

### Question # 03)

[Marks: 6+4+4+6]

A. What are the motivations for image enhancement? Also explain how log and power law transformations work and what effect they produce on a gray scale image?

B. Explain using formula how will you apply log transformation on the following 8-bit image T (don't calculate anything)?

C. Explain using formula how will you apply contrast stretching on the following 8-bit image T (don't calculate anything)?

| T = | 10 | 1 | 3 | 17 | 1 |
|-----|----|---|---|----|---|
|     | 7  | 13| 2 | 11 | 14|
|     | 6  | 2 | 1 | 6  | 11|
|     | 2  | 27| 50| 8  | 32|
|     | 33 | 1 | 3 | 21 | 2 |

D. Consider the following 5x5 image with a bit depth of 3? Write Steps and show its equalized histogram. You have to generate an output image with an equalized histogram.

|     | 5 | 1 | 3 | 0 | 1 |
|-----|---|---|---|---|---|
|     | 7 | 3 | 2 | 7 | 0 |
|     | 1 | 2 | 1 | 6 | 1 |
|     | 7 | 0 | 5 | 0 | 3 |
|     | 1 | 4 | 3 | 7 | 2 |

---

Digital Image Processing (EE 402)

<!-- page 8 -->

Question # 04)                                                                 [Marks: 6+6]

A. Write at least 3 motivations to port image into frequency domain? Write and explain equations to calculate Fourier transform of a 2D signal I(x, y), as well as computing its phase and amplitude.

B. What are the two attributes of component frequencies (or basis images) for an ideal transformation. Do the following set of images fulfill those attributes for any 2x2 image? Why?

$$
B(u,v,r,c) =
\begin{cases}
\begin{bmatrix}
+1 & +1 \\
+1 & +1
\end{bmatrix}
\begin{bmatrix}
+1 & -1 \\
+1 & -1
\end{bmatrix} \\
\\
\begin{bmatrix}
+1 & +1 \\
-1 & -1
\end{bmatrix}
\begin{bmatrix}
+1 & -1 \\
-1 & +1
\end{bmatrix}
\end{cases}
$$

Question # 05)                                                                 [Marks: 6+6+8+8]

A. What is image restoration? How is it different from image enhancement? What are ways to model noise from a given noisy image in the restoration process?

B. Consider the following 3x3, 8-bit image and explain how choosing the wrong value of Q (order of the filter) will have drastic effect on image restoration process? Elaborate your answer by centering filter response on the center of the image.

| 255 | 3   | 90  |
|-----|-----|-----|
| 9   | 52  | 100 |
| 30  | 60  | 80  |

C. What are the motivations for adaptive filtering? Explain adaptive median filtering algorithm using appropriate notations.

D. Explain how region filling algorithm (in morphological processing) will work on the following segmented image I, with structuring element B? You must support your answer by including the processed iterative arrays X_k for k = 0,1,2,3,..., and so on.

I =

| 0 | 0 | 0 | 0 | 0 | 0 |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 1 | 1 | 0 |
| 0 | 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 | 0 |
| 1 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 0 | 0 |

B =

| 0 | 1 | 0 |
|---|---|---|
| 1 | 1 | 1 |
| 0 | 1 | 0 |

GOOD LUCK!

Digital Image Processing (EE 402)                                      Page 3 of 3
