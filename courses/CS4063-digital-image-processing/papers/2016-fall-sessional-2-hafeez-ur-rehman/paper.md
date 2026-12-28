# fall-sessional-2

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** ____________________________ (e.g. CS14ABC)  
**Semester:** FALL - 2016  
**Time Allowed:** 1:00 hour  
**Course:** Digital Image Processing  

**Examination:** Sessional - II  
**Total Marks:** 50 Weightage: 15  
**Date:** 28-10-2016  
**Instructor:** Dr. Hafeez ur Rehman  

---

**NOTE:** Attempt all questions.

---

## Answer the following short questions.
**Marks:** Each of the following questions carry 10 marks.

---

### Question # 01:
Why do we use Piecewise-Linear transformation in image enhancement? Also differentiate between Contrast stretching, Intensity level slicing, and Bit plane slicing?

---

### Question # 02:
Explain how the following Laplacian transformation will be used to sharpen an image? Write filters that will calculate Laplacian of an image as well as sharpen it.

$$
\nabla^2 f = \frac{\partial^2 f}{\partial^2 x} + \frac{\partial^2 f}{\partial^2 y}
$$

---

### Question # 03:
Explain the behavior of first and second derivative on (and along) Ramps, Steps, and Isolated Points in an image’s intensity profile. Also write their effect on output images.

---

### Question # 04:
Consider the following 5x5 image with a bit depth of 3? Write Steps and show its equalized histogram (I expect an image as output with an equalized histogram).

| 0 | 1 | 3 | 0 | 1 |
|---|---|---|---|---|
| 7 | 3 | 2 | 1 | 0 |
| 1 | 2 | 1 | 6 | 1 |
| 1 | 0 | 5 | 0 | 3 |
| 1 | 1 | 3 | 2 | 2 |

---

### Question # 05:
Explain using the following signal profile, how Unsharp masking works? Write steps involved to do Unsharp masking of any image I.


![signal profile with flat, ramp, and flat segments](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[Flat Segment] --> B[Ramp Segment]
    B --> C[Flat Segment]
```

- The diagram represents a signal profile with three distinct segments: an initial flat region, followed by a linear ramp (slope), and ending in another flat region.
- The ramp segment indicates a transition or edge in the signal.
- This profile is commonly used in image processing to illustrate edge enhancement techniques like unsharp masking.

</details>


---

## Bonus Question 01:
If $ f'(x) = f(x+1) - f(x) $, explain for a point $ x $ why we use the following definition of the second order derivative?  
$ f''(x) = f(x+1) + f(x-1) - 2f(x) $

---

## Bonus Question 02:
The inverse transformation $ T(r) = 255 - r $ for an 8-bit image is a linear or non-linear operation? Give proof?

---

Digital Image Processing
