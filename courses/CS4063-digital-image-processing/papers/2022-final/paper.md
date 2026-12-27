# 2022-final

Question # (03)  

[Marks: 10+10+10; CLO3]

A. What is image restoration? How is it different from image enhancement? What are ways to model noise from a given noisy image in the restoration process?

B. Consider the following 3x3, 8-bit image T and explain how choosing the wrong value of Q (order of the filter) will have drastic effect on image restoration process? Elaborate your answer by centering filter response on the center of the image.

C. Consider the following image T and generate response (on the center pixel only), using 1) Adaptive Local Noise Reduction Filter (with global variance = 50,000), 2) Adaptive Median Filter.

T =  

| 10 | 10 | 5  |
|----|----|----|
| 5  | 255| 10 |
| 15 | 10 | 20 |

Note: Write your assumptions for any additional parameters.

Question # (04)  

[Marks: 10; CLO4]

A. Explain how region filling algorithm (in morphological processing) will work on the following segmented image I, with structuring element B? You must support your answer by including the processed iterative arrays X_k for k = 0, 1, 2, 3, ..., and so on.

I =  

| 1 | 1 | 1 | 0 | 0 | 0 |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 0 | 1 | 0 |
| 0 | 1 | 1 | 1 | 1 | 0 |
| 0 | 0 | 0 | 0 | 0 | 0 |

B =  

| 1 | 1 | 1 |
|---|---|---|
| 1 | 1 | 1 |
| 1 | 1 | 1 |

Question # (05)  

[Marks: 10; CLO5]

Explain and perform segmentation of the following image J using Otsu’s method (by computing between-class variance) for the threshold values of T = 12, T = 100, and T = 220:

J =  

| 200 | 210 | 230 |
|-----|-----|-----|
| 10  | 15  | 250 |
| 20  | 15  | 10  |

If you change the way you look at things, the things you look at change. By Wayne Dyer  
GOOD LUCK! 😊

Digital Image Processing (CS 4055)
