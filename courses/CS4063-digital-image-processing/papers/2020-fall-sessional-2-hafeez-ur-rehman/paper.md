# 2020-fall-final

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS (CS) 4 (e.g CS14ABC)  
**Semester:** FALL – 2020  
**Time Allowed:** 1:00 hour  
**Course:** Digital Image Processing  
**Examination:** Sessional - II  
**Total Marks:** 40 Weightage: 15  
**Date:** 06-02-2021  
**Instructor:** Dr. Hafeez ur Rehman  

---

**NOTE:** Attempt all questions.

---

## Question # 01: Explain how the following Laplacian transformation will be used to sharpen an image? Write filters that will calculate Laplacian of an image as well as sharpen it.  
[Marks: 5]

$$
\nabla^2 f = \frac{\partial^2 f}{\partial^2 x} + \frac{\partial^2 f}{\partial^2 y}
$$

---

## Question # 02: Sharpen the given 2x2 image I using the following techniques:  
[Marks: 7+8]

1. Unsharp Masking (with a 3x3 filter)  
2. Laplacian Masking (with a 3x3 filter)

$$
\mathbf{I} = 
\begin{bmatrix}
31 & 25 \\
20 & 34
\end{bmatrix}
$$

**Note:** You may use pixel replication to pad the image if required.

---

## Question # 03: The first order derivative function $f'(x) = f(x+1) - f(x)$ is a linear or non-linear operation? Give proof to support your answer.  
[Marks: 5]

---

## Question # 04: Consider the following ROW profile of an image i.e., I(c) = [3,2,2,1], corresponding to the brightness values. Apply the Fourier transformation to get the Fourier coefficients F(v) in the following forms:  
[Marks: 7+8]

1. Rectangular form.  
2. Exponential form.

---

Digital Image Processing

<!-- page 2 -->

C. Consider the following 5x5 image with a bit depth of 3? Write Steps and show its equalized histogram. You have to generate an output image with an equalized histogram.

| 5 | 1 | 3 | 0 | 1 |
|---|---|---|---|---|
| 7 | 3 | 2 | 7 | 0 |
| 1 | 2 | 1 | 6 | 1 |
| 7 | 0 | 5 | 0 | 3 |
| 1 | 4 | 3 | 7 | 2 |

Question # 03) [Marks: 5+5]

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

Question # 04) [Marks: 10]

A. Explain how region filling algorithm (in morphological processing) will work on the following segmented image I, with structuring element B? You must support your answer by including the processed iterative arrays $X_k$ for $k = 0,1,2,3,\dots$, and so on.

I =

| 0 | 0 | 0 | 0 | 0 | 0 |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 1 | 1 | 0 |
| 0 | 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 | 0 |
| 1 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 0 | 0 |

B =

| 1 | 1 | 1 |
|---|---|---|
| 1 | 1 | 1 |
| 1 | 1 | 1 |

If you change the way you look at things, the things you look at change.  
--By Wayne Dyer

GOOD LUCK! 😊

Digital Image Processing (EE 402)
