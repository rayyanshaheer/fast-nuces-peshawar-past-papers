# 2023-final

# National University
of Computer and Emerging Sciences Peshawar Campus

Program: BS(CS)  
Semester: Fall-2023  
Time Allowed: 3 hours  
Course: CS4055 Digital Image Processing  
Examination: Final  
Total Marks: 150 Weightage: 50  
Date: December 30th 2023 09:00 AM  
Instructor Name: Zeshan Khan  

---

**NOTE:** Read each question completely before answering it. There are 8 questions on 2 pages. In case of any ambiguity, you may make assumption. But your assumption should not contradict any statement in the question paper.

---

## Question No. 1  
**Image Storage**  
**Time: 35 Min**  
**CLO-1**  
**Marks: 5+5+5+5+10=30**

A) Given a collection of RGB images with dimensions of 1024x768 pixels, the question is how many of these images can be accommodated within a storage space of 1 gigabyte. For the ease in calculations, you can use 1000 bits in one kilobyte instead of 1024 and same for the megabyte and gigabyte.

B) We will be handling MRI images represented in grayscale. The inquiry is about the amount of memory needed to store 1 million images, each with an average size of 100x100 pixels.

C) Light signals exhibit wavelengths ranging from $10^{-14}$ to $10^4$. Enumerate some wavelengths employed in image processing outside the visual range.

D) Differentiate between bit slicing and compression of the images.

E) The 5x5 grayscale image shown is currently stored in 25 bytes. Your task is to implement quantization (bits per pixel reduction) to reduce the image's memory requirements to 50 bits. Write the resulting image after quantization.

|  | 5 | 10 | 15 | 20 |
|---|---|---|---|---|
| 45 | 13 | 45 | 70 | 12 |
| 45 | 35 | 0 | 45 | 0 |
| 0 | 30 | 90 | 5 | 0 |
| 25 | 45 | 254 | 13 | 255 |

---

## Question No. 2  
**Contrast Enhancement**  
**Time: 25 Min**  
**CLO-1**  
**Marks: 10+5+5=20**

A) Analyze the effect of contrast enhancement on the performance of image processing tasks such as object detection and segmentation in terms of precision, accuracy, processing time, information loss/gain, noise etc.

B) Differentiate between Contrast and Brightness.

C) Given an image with pixel values ranging from 0 to 255, perform contrast stretching using a linear transformation. If the original range is [50, 200], find the new pixel values after contrast stretching.

---

## Question No. 3  
**De-noising**  
**Time: 20 Min**  
**CLO-3**  
**Marks: 5+5+10=20**

A) In image processing, a frequently encountered task is denoising. Could you elaborate on a scenario where introducing noise is necessary?

B) Enumerate five methods for removing image noise, accompanied by a brief one-sentence description for each.

C) Calculate the entropy of a grayscale image with the following histogram values: (pixel value, frequency) - (50, 100), (100, 150), (150, 200), (200, 100).

---

CS4055 Digital Image Processing

<!-- page 2 -->

| Question No. 4 | Transformation | Marks: 5+10+10=25 |
| --- | --- | --- |
| Time: 20 Min | CLO-2 | |

A) Discuss the impact of different sharpening algorithms (e.g., unsharp mask) on image quality.

B) Given an input pixel intensity value I(x,y)=50 in an image, apply a logarithmic transformation using the formula O(x,y)=c·log(1+I(x,y)), where c is a constant. Calculate the output intensity O(x,y) after the transformation.

C) Consider an image with intensity values ranging from 0 to 255. If you apply global thresholding with a threshold value of 120, calculate the percentage of pixels that will be considered as foreground (intensity > threshold) and background (intensity <= threshold) in the provided image.

| 50 | 75 | 100 |
| --- | --- | --- |
| 100 | 125 | 150 |
| 150 | 175 | 200 |

| Question No. 5 | Filter | Marks: 5+10=15 |
| --- | --- | --- |
| Time: 20 Min | CLO-2 | |

There are diverse filters applicable to images. Formulate a convolutional filter and employ the specified filter on the provided image using zero padding.

Image

| 150 | 75 | 100 |
| --- | --- | --- |
| 150 | 125 | 150 |
| 200 | 245 | 200 |

Filter

| 2 | 2 |
| --- | --- |
| 1 | 1 |

| Question No. 6 | Derivatives | Marks: 5+5=10 |
| --- | --- | --- |
| Time: 15 Min | CLO-3 | |

Calculate the first and second derivatives of the given image strip. Illustrate the effects of both derivatives on the Ramp, flat segment, step, and isolated points.

[1,2,0,5,6,7,8,0,5,0,0,7,0,0]

| Question No. 7 | Transformation | Marks: 10 |
| --- | --- | --- |
| Time: 20 Min | CLO-2 | |

Utilize Fourier transformation on the given image for the first three pixels.

| 1 | 5 | 6 |
| --- | --- | --- |
| 1 | 2 | 9 |
| 4 | 5 | 6 |

| Question No. 8 | Segmentation | Marks: 5+5+5+5=20 |
| --- | --- | --- |
| Time: 25 Min | CLO-3 | |

A) Write sample masks of size 3*3 to detect an horizontal and vertical lines in any image.

B) Enumerate region-based segmentation techniques along with brief descriptions.

C) Provide pseudocode for the mean shift segmentation algorithm.

D) Implement the Watershed algorithm for segmenting the provided image.

| 1 | 5 | 10 |
| --- | --- | --- |
| 45 | 12 | 45 |
| 45 | 3 | 0 |

CS4055 Digital Image Processing
