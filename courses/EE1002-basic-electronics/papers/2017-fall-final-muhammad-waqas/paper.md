# legacy-unsorted

National University  
of Computer & Emerging Sciences Peshawar Campus  

---

**Program:** CS17ABC  
**Semester:** Fall-2017  
**Time Allowed:** 3 hours  
**Course:** EE182 Basic Electronics  

**Examination:** Final  
**Total Marks:** 320 Weightage: 40  
**Date:** Friday December 15th, 2017  
**Instructor Name:** Engr. Muhammad Waqas  

---

**Please Note the Following:**  
- Attempt all questions.  
- Manage your Time carefully.  
- Make sure there are FIVE (5) printed Pages and TEN (10) questions.  

---

**Question No. 1: (5*4 = 20 marks) (Expected Time: 15 mins)**  
Eight Tube Lights are connected in Series with a Source Voltage of 90V.  

A. What is the Current through each Bulb if each bulb has a Resistance of 2.2 KΩ  

B. Determine the total Resistance of the System.  

C. Find the power-Delivered to each bulb.  

D. If one bulb burns out (that is, the filament opens), what is the effect on the remaining bulbs?  

---

**Question No. 2: (5*4 = 20 marks) (Expected Time: 15 mins)**  
Eight Tube Lights are connected in parallel with a Source Voltage of 90V.  

A. What is the Current through each Bulb if each bulb has an internal Resistance of 2.2 KΩ  

B. Determine the total Resistance of the System.  

C. Find the power-Delivered to each bulb.  

D. If one bulb burns out (that is, the filament opens), what is the effect on the remaining bulbs?  

---

**Question No. 3: (6 x 6 = 36 marks) (Expected time: 20 mins)**  

A. $(1234)_{10} = (?)_8 = (?)_{12} = (?)_2$  

B. $(4353)_7 = (?)_8 = (?)_{12} = (?)_{16}$  

C. Why octal and hexadecimal? Computers use binary and humans decimals.  

D. Does PNP transistors are Preferred over NPN transistors? If yes why, If No why Not?  

E. Why single Diode cannot be used for Full-wave rectification?  

F. Determine the value of $I_B$ and $I_C$ when $I_E = 15$ mA and $\beta = 200$  

---

Page 1  
Basic Electronics

<!-- page 2 -->

Question No. 9: (4 * 15 = 60 marks) (Expected Time: 20 mins)  
Draw the circuit which will convert each 4 of the given inputs to the given outputs.

| Input | Output |
|-------|--------|
| A | 

![Input: Square wave from +6V to -6V; Output: Square wave from +3V to -9V](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
| Input | Output |
|-------|--------|
| A square wave signal with amplitude from +6V to -6V, shown as a periodic waveform with high level at +6V and low level at -6V. | A square wave signal with amplitude from +3V to -9V, shown as a periodic waveform with high level at +3V and low level at -9V. |
```

- Input waveform: Periodic square wave, high = +6V, low = -6V.
- Output waveform: Periodic square wave, high = +3V, low = -9V.
- Both waveforms share the same time axis (t) and are aligned in time, suggesting a direct transformation (e.g., scaling and shifting) from input to output.

</details>

 |
| --- |
| B | 

![Input: Sine wave; Output: Full-wave rectified sine wave (positive half-cycles only, negative half-cycles clipped to zero)](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
- Left plot: Sine wave with positive and negative half-cycles, symmetric about the horizontal axis. Key points: peaks at approximately (0.25, 1), (1.25, 1), (2.25, 1); troughs at (0.75, -1), (1.75, -1), (2.75, -1). Horizontal axis spans from 0 to ~3, vertical axis from -1 to 1.
- Right plot: Full-wave rectified sine wave. Positive half-cycles preserved; negative half-cycles clipped to zero. Key points: peaks at (0.25, 1), (1.25, 1), (2.25, 1); valleys at (0.75, 0), (1.75, 0), (2.75, 0). Horizontal axis spans from 0 to ~3, vertical axis from 0 to 1.
```

- Both plots share the same horizontal axis (time) and vertical axis (amplitude).
- The left plot shows an unmodified sine wave.
- The right plot shows the full-wave rectified version, where all negative portions are reflected to zero.

</details>

 |
| --- |
| C | 

![Input: Triangular wave from +10V to -10V; Output: Triangular wave from +10V to 0V (clipped at 0V)](assets/fig_p02_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

- Input waveform: Triangular wave oscillating between +10V and -10V.
- Output waveform: Triangular wave clipped at 0V, oscillating between +10V and 0V (negative half-cycle removed).
- Both waveforms are periodic with identical frequency and period.
- Vertical axis: Voltage (V), labeled with 10V, 0V, -10V.
- Horizontal axis: Time (implied, not labeled).
- Input: Peaks at +10V, troughs at -10V.
- Output: Peaks at +10V, troughs at 0V (clipped).

</details>

 |
| --- |
| D |  |

Question No. 10: (15 marks) (Expected Time: 10 mins)  
Knowledge is having the Right Answer. Intelligence is asking the Right Question. Create your own question that is not asked elsewhere on this exam and answer it. You will receive marks for the quality of the question and the answer.

Basic Electronics

<!-- page 3 -->

Question No. 6. (3 * 10 = 30 marks) (Expected Time: 25 min)

Consider the three input waves as shown below:


![Three input waveforms: Input wave 1 (sine wave from -5V to 10V), Input wave 2 (square wave between -12V and 12V), Input wave 3 (triangular wave from -5V to 5V)](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```markdown
- Input wave 1: Sine wave oscillating between -5V and 10V.
- Input wave 2: Square wave switching between -12V and 12V.
- Input wave 3: Triangular wave oscillating between -5V and 5V.
```

Each waveform is plotted on a common horizontal time axis with vertical voltage axis labeled in volts. The waveforms are labeled as "Input wave 1", "Input wave 2", and "Input wave 3" respectively.

</details>


Now consider the following three circuits Diagram. What will be the Output waves if each of the three input waves is passed through each of these three circuits?

Required: 3 Output waves (3 for each Circuit)

| A. |  | Required:  
- Output of input wave 1?  
- Output of input wave 2?  
- Output of input wave 3? |

| B. | 

![Circuit B: VIN through resistor R to diode, then to VOUT](assets/fig_p03_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    VIN --> R
    R --> D
    D --> VOUT
    VIN -->|ground| GND
    VOUT -->|ground| GND
```

- R represents a resistor symbol (zigzag line).
- D represents a diode symbol (triangle pointing to a bar).
- VIN is the input node, VOUT is the output node.
- Ground connections are shown as lines extending downward from VIN and VOUT.

</details>
 | Required:  
- Output of input wave 1?  
- Output of input wave 2?  
- Output of input wave 3? |

| C. | 

![Circuit C: VIN through resistor R to two diodes in series (D1 and D2) with resistors R1 and R2, Vout at junction](assets/fig_p03_04.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    VIN --> R
    R --> D1
    D1 --> D2
    D2 --> R2
    R2 --> Vout
    D1 --> R1
    R1 --> Vout
```

- VIN is connected through resistor R to the anode of diode D1.
- D1 and D2 are connected in series (cathode of D1 to anode of D2).
- The cathode of D2 connects to resistor R2, which leads to Vout.
- The cathode of D1 also connects to resistor R1, which leads to Vout.
- Vout is the common junction point of R1 and R2.

</details>
 | Assume $V_{D1} = 5V$, $V_{D2} = 8V$  
Required:  

- Output of input wave 1?  
- Output of input wave 2?  
- Output of input wave 3? |

Basic Electronics

<!-- page 4 -->

Question No. 5: (4 * 5 = 20 marks) (Expected Time: 15 mins)  
A 23.0 V stabilized power supply is required to be produced from a 44 V DC power supply input source. The maximum power rating $P_Z$ of the zener diode is 20W. Using the zener regulator circuit calculate:  
A. The maximum current flowing through the zener diode.  
B. The minimum value of the series resistor, $R_S$.  

C. The load current $I_L$ if a load resistor of $5\,\text{k}\Omega$ is connected across the zener diode.  

D. The zener current $I_Z$ at full load.  

Question No. 6: (3 * 5 = 15 marks) (Expected Time: 15 mins)  
Show in form of Circuit,  
A. PNP transistor is connected in a Cutoff Operating-Region.  
B. NPN transistor is connected in a Breakdown Operating-Region.  
C. PNP transistor is connected in a Saturation Operating-Region.  
D. PNP transistor is connected in an Active Operating-Region.  

E. NPN transistor is connected in a Cutoff Operating-Region.  

Question No. 7: (5 + 15 = 20 marks) (Expected Time: 15 mins)  
Consider the Following Circuit. And Answer two questions following the diagram.  


![Circuit diagram showing a PNP transistor with $R_C = 100\,\Omega$, $R_B = 10\,\text{k}\Omega$, $V_{CC} = 10\,\text{V}$, and $V_{BB} = 5\,\text{V}$, with ground reference at emitter](assets/fig_p04_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    VBB[5 V] --> Rb[10 kΩ]
    Rb --> B[Base]
    B --> PNP[PNP Transistor]
    PNP --> C[Collector]
    C --> Rc[100 Ω]
    Rc --> VCC[10 V]
    PNP --> E[Emitter]
    E --> GND[Ground]
```

- The transistor is labeled as PNP with base (B), collector (C), and emitter (E) terminals.
- The emitter is connected directly to ground.
- The base is connected through a 10 kΩ resistor (Rb) to a 5 V source (VBB).
- The collector is connected through a 100 Ω resistor (Rc) to a 10 V supply (VCC).
- All connections are direct and no other components or annotations are present.

</details>
  

A. In which operating region does the transistor operate?  

B. Determine $I_B$, $I_C$, $I_E$, $V_{CE}$, and $V_{CB}$ in the following circuit. The transistor has $V_{BE} = 0.7\,\text{V}$, $\beta_{DC} = 150$.  

Basic Electronics

<!-- page 5 -->

Question No. 4: (9 + 15 = 24 marks) (Expected Time: 20 mins)

A. Find the equivalent resistance looking in at terminals a–b in the circuit in Fig.


![Circuit diagram with resistors: 6 kΩ, 5 kΩ, 5 kΩ, 3 kΩ, 20 kΩ, 10 kΩ, 20 kΩ, 8 kΩ, 4 kΩ, 8 kΩ connected between terminals a and b](assets/fig_p05_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    a[Terminal a] --> R1[6 kΩ]
    R1 --> R2[5 kΩ]
    R2 --> R3[3 kΩ]
    R3 --> b[Terminal b]

    a --> R4[5 kΩ]
    R4 --> b

    R1 --> R5[20 kΩ]
    R5 --> R6[10 kΩ]
    R6 --> R7[20 kΩ]
    R7 --> R2

    R2 --> R8[8 kΩ]
    R8 --> R9[4 kΩ]
    R9 --> b

    R8 --> R10[3 kΩ]
    R10 --> b
```

- The circuit has two main branches from terminal `a` to `b`: one through the 5 kΩ resistor directly, and another through a series combination of 6 kΩ, 5 kΩ, and 3 kΩ resistors.
- Between the 6 kΩ and 5 kΩ resistors, a parallel branch exists with 20 kΩ, 10 kΩ, and 20 kΩ resistors in parallel.
- After the 5 kΩ resistor, the circuit splits into two paths: one through 8 kΩ and 4 kΩ in series to `b`, and another through 3 kΩ directly to `b`.
- The 8 kΩ and 4 kΩ resistors are in series, and this series combination is in parallel with the 3 kΩ resistor.

</details>


B. Find Voltage Drop across R1 using any Method.


![Circuit diagram with resistors R1=6 kΩ, R2=6 kΩ, R3=6 kΩ, R4=6 kΩ, current sources IS1=4 mA, IS2=6 mA](assets/fig_p05_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[IS2 6 mA] --> B[R1 6kΩ]
    B --> C[IS1 4 mA]
    A --> D[R2 6kΩ]
    D --> E[R3 6kΩ]
    C --> F[R4 6kΩ]
    E --> G
    F --> G
    G --> H
    H --> A
```

- The circuit forms a loop with four resistors (R1, R2, R3, R4) and two current sources (IS1, IS2) connected in a diamond-like topology.
- IS2 (6 mA) is oriented upward, IS1 (4 mA) downward, both connected between the top and bottom nodes of the central branch.
- R1 connects the top node of IS2 to the top node of IS1; R2 connects the bottom node of IS2 to the bottom node of IS1.
- R3 and R4 form the outer left and right branches, respectively, connecting the top and bottom nodes of the circuit.
- All resistors are 6 kΩ.

</details>


Basic Electronics
Page
