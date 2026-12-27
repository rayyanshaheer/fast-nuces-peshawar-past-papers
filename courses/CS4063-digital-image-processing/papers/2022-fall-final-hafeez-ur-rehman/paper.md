# 2022-fall-final

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** FALL – 2022  
**Time Allowed:** 3 hours  
**Course:** Digital Image Processing (CS 4055)  
**Examination:** FINAL  
**Total Marks:** 100 **Weightage:** 50  
**Date:** 26th December, 2022  
**Instructor:** Dr. Hafeez Ur Rehman  

---

**NOTE:** Attempt all questions in the GIVEN ORDER.

---

## Question # 01:  
[Marks: 5 + 5 + 10; CLO1]

**A.** Suppose that you had a scene having two objects of distinct intensities against an extremely bright background. What would the histogram of the corresponding image look like?

**B.** Consider the following two 8-bit images I and J. Perform the following operations, union of I and J, intersection of I and J, complement of I, as well as the difference of I and J. The output image must be an 8-bit image.

| I = | 255 | 150 |
|-----|-----|-----|
|     | 50  | 100 |

| J = | 20  | 200 |
|-----|-----|-----|
|     | 200 | 20  |

**C.** Compute the entropy using the following image histogram (normalized + equalized):


![histogram with x-axis labeled "Input Intensities" from 0 to 2^{n-1} and y-axis labeled "probabilities", showing a flat rectangular bar from 0 to 2^{n-1}](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
barChart
    title Probability Distribution over Input Intensities
    x-axis Input Intensities: 0 --> 2^n - 1
    y-axis probabilities
    bar: 0 --> 2^n - 1: constant height (uniform distribution)
```

- The bar chart shows a uniform probability distribution over input intensities from 0 to 2^n - 1.
- The y-axis represents probabilities, and the flat bar indicates equal probability for all intensities in the range.
- The x-axis is labeled "Input Intensities" and spans from 0 to 2^n - 1.

</details>


---

## Question # 02:  
[Marks: 10 + 10 + 10; CLO2]

**A.** Consider the following 5x5 poor contrast image with a bit depth of 8? Stretch the contrast of this image to the range of 50 to 200.

| T = | 2 | 1 | 4 | 0 | 2 |
|-----|---|---|---|---|---|
|     | 7 | 3 | 2 | 1 | 0 |
|     | 2 | 2 | 1 | 6 | 2 |
|     | 2 | 0 | 5 | 0 | 3 |
|     | 2 | 1 | 3 | 2 | 2 |

**B.** Equalize the histogram of the above image T by considering it as a 3-bit image.

**C.** Consider the following row profile of an image i.e., I(c) = [3, 2, 2, 1], corresponding to the brightness values. Apply the Fourier transformation to get the Fourier coefficients F(v) in rectangular form.

---

Digital Image Processing (CS 4055)
