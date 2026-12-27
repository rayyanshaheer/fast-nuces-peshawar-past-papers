# 2025-sessional-2

Student Name/Roll Number :

National University of Computer and Emerging Sciences  
CS4055 Digital Image Processing  
Summer 2025 Midterm  
Time Allowed: 2 Hours  
Instructor: Dr. Omar Khan

---

**Q1** Given below are some example pixel geometries that could be presented on different display device screens (i.e. LCD, OLED, CRT, etc.). Based on the pixel arrangements, comment which device number is more suitable for smart phones, high pixel density displays, laptop/LCD screens, etc. Justify your answers.

(3) (CLO: 1)

Device 1:
```
+---+---+---+
| R | G | B |   = Pixel (0,0)
+---+---+---+
| R | G | B |   = Pixel (0,1)
+---+---+---+
```

Device 2:
```
+---+---+---+
| R | G | B |   = Pixel (0,0)
+---+---+---+
| R | G | B |   = Pixel (0,1)
+---+---+---+
```

Device 3:
```
+---+---+---+
| R | G | B |   = Pixel (0,0)
+---+---+---+
| R | G | B |   = Pixel (0,1)
+---+---+---+
| R | G | B |   = Pixel (0,2)
+---+---+---+
```

Device 4:
```
+---+---+---+
| R | R | R |
+---+---+---+
| G | G | G |
+---+---+---+
| B | B | B |
+---+---+---+
Px1 Px2 Px3
```

---

**Q2** An imaging system is required to acquire images of bacteria (0.5 μm), viruses (0.05 μm), and proteins (0.005 μm). Determine the type of camera(s) (in terms of operating frequency) that would be needed to acquire these images (Note: c = 3 × 10⁸ m/s).

(3) (CLO: 1)

| Region       | Frequency (Hz)             |
|--------------|----------------------------|
| Radio        | < 3.0 × 10⁹                |
| Microwave    | 3.0 × 10⁹ to 3.0 × 10¹¹    |
| Infrared     | 3.0 × 10¹¹ to 3.0 × 10¹⁴   |
| Visible      | 3.0 × 10¹⁴ to 7.5 × 10¹⁴   |
| Ultraviolet  | 7.5 × 10¹⁴ to 3.0 × 10¹⁶   |
| X-Ray        | 3.0 × 10¹⁶ to 3.0 × 10¹⁹   |
| Gamma        | > 3.0 × 10¹⁹               |

---

**Q3** How is the coordinate system for images and screens configured?

(2) (CLO: 1)

---

**Q4** Describe the complete graphics pipeline where a digital image is rendered onto a display device.

(3) (CLO: 1)

---

**Q5** A report needs to be embedded in a 2048×2048 pixel image. What would be the resolution be in terms of (a) line pairs per mm in order for the image to fit in a space of 5×5 cm? and (b) DPI for the image to fit in a space of 2×2 cm?

(3) (CLO: 1)

---

**Q6** Considering the image below, determine for V = {1}, whether the pixel pairs {(6,0), (5,1)} and {(2,2), (3,3)} are m-adjacent.

(3) (CLO: 2)

|     | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|-----|---|---|---|---|---|---|---|---|
| 0   | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 1   | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| 2   | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 |
| 3   | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |

---

**Q7** A 3 × 3 pixels image is drawn on a 25 DPI screen (5 × 5) display. Due to unequal size, the image will no doubt appear stretched. For the 25 DPI screen, determine the pixel intensities to be marked according to bi-linear interpolation technique.

(3) (CLO: 2)

|     | 10  | 64  | 200 |
|-----|-----|-----|-----|
|     | 45  | 128 | 140 |
|     | 25  | 40  | 128 |

---

**Q8** Provide the linear indexing sequence and its formula for (a) a 4 × 4 pixel 2D image, and (b) a 3 × 3 × 3 pixel 3D image for both row-major, and column-major systems.

(3) (CLO: 1)

```markdown
1
```

<!-- page 2 -->

Student Name/Roll Number :

---

Q9 An 8-bit gray-scale image having resolution 100×100 and pixel range 0-255 is being analyzed for both saturation and noise. The number of times each pixel range appears in the image is given from the frequency table below. Determine:  

(a) the Dynamic Range of the Image,  

(b) The vulnerability to Saturation, and  

(c) The vulnerability to Noise. (3) (CLO: 1)

| Pixel Range | Frequency |
|-------------|-----------|
| 0-59        | 0         |
| 60-69       | 3000      |
| 70-79       | 1500      |
| 80-89       | 1800      |
| 90-99       | 2300      |
| 100-110     | 1400      |
| 111-255     | 0         |
