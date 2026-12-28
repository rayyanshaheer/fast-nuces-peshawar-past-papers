# 2022-fall-sessional-1

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** (e.g CS18-A)  
**Semester:** FALL – 2022  
**Time Allowed:** 1:00 hour  
**Course:** Digital Image Processing (CS 4045)  

**Examination:** Sessional - I  
**Total Marks:** 60 **Weightage:** 15  
**Date:** 28-9-2022  
**Instructor:** Dr. Hafeez ur Rehman  

---

**NOTE:** Attempt all questions. Distribute your time according to question’s overall weightage.

---

## Question # 01:  
[Marks: 20 (5 x 4) + 10]

### A. Give short answers (in no more than two to three sentences) of the following:

1. Suppose that you had a scene of two objects of different distinct intensities against an extremely bright background. What would the histogram of the corresponding image look like?

2. Explain the process of sampling and quantization with a row profile of a continuous signal.

3. What is the function of rods and cones in human visual system?

4. What is the wavelength of a radio wave if it's being transmitted with a frequency of 10 GHz?

5. Prove that a 16-bit (bit depth) image with an equalized histogram has a 16-bits/pixel entropy.

### B. Consider the following two 8-bit images I and J. Perform the following operations, union of I and J, intersection of I and J, complement of I, as well as the difference of I and J. The output image must be an 8-bit image.

| I = | 100 | 150 |
|-----|-----|-----|
|     | 255 | 10  |

| J = | 255 | 60 |
|-----|-----|----|
|     | 55  | 20 |

---

## Question # 02:  
[Marks: 10 + 10 + 10]

### A. Compute the entropy of an image using the following image histogram (normalized + equalized).


![histogram graph with x-axis labeled "Input Intensities" from 0 to 2^k-1 and y-axis labeled "probabilities", showing a flat rectangular bar](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
barChart
    title Histogram of Input Intensities
    x-axis Input Intensities: 0 --> 2^k-1
    y-axis probabilities
    bar "Input Intensities" : constant value
```

- The bar chart shows a uniform probability distribution across all input intensities from 0 to 2^k-1.
- The height of the bar represents constant probability for each intensity level.
- The x-axis range is explicitly labeled from 0 to 2^k-1, indicating a discrete range of possible intensity values.

</details>


### B. Consider the following 5x5 poor contrast image with a bit depth of 8? Stretch the contrast of this image to the range of 50 to 200.

| T = | 2 | 1 | 4 | 0 | 2 |
|-----|---|---|---|---|---|
|     | 7 | 8 | 2 | 1 | 0 |
|     | 2 | 2 | 1 | 6 | 2 |
|     | 2 | 0 | 5 | 0 | 3 |
|     | 2 | 1 | 3 | 2 | 2 |

### C. Equalize the histogram of the above image T by considering it as a 3-bit image.

---

Digital Image Processing (CS 4045)
