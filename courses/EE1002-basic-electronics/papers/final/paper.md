# final

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** CS17ABC  
**Semester:** Fall-2017  
**Time Allowed:** 3 hours  
**Course:** EE182 Basic Electronics  
**Examination:** Final  
**Total Marks:** 320  
**Weightage:** 40  
**Date:** Friday December 15th, 2017  
**Instructor Name:** Engr. Muhammad Waqas  

---

**Please Note the Following:**
- Attempt all questions.
- Manage your Time carefully.
- Make sure there are FIVE (5) printed Pages and TEN (10) questions.

---

## Question No. 1: (5*4 = 20 marks) (Expected Time: 15 mins)

Eight Tube Lights are connected in Series with a Source Voltage of 90V.

A. What is the Current through each Bulb if each bulb has a Resistance of 2.2 KΩ  

B. Determine the total Resistance of the System.  

C. Find the power-Delivered to each bulb.  

D. If one bulb burns out (that is, the filament opens), what is the effect on the remaining bulbs?

---

## Question No. 2: (5*4 = 20 marks) (Expected Time: 15 mins)

Eight Tube Lights are connected in parallel with a Source Voltage of 90V.

A. What is the Current through each Bulb if each bulb has an internal Resistance of 2.2 KΩ  

B. Determine the total Resistance of the System.  

C. Find the power-Delivered to each bulb.  

D. If one bulb burns out (that is, the filament opens), what is the effect on the remaining bulbs?

---

## Question No. 3: (6 x 6 = 36 marks) (Expected time: 20 mins)

A. $(1234)_{10} = (?)_8 = (?)_{12} = (?)_2$  

B. $(4353)_7 = (?)_8 = (?)_2 = (?)_{16}$  

C. Why octal and hexadecimal? Computers use binary and humans decimals.  

D. Does PNP transistors are Preferred over NPN transistors? If yes why; If No why Not?  

E. Why single Diode cannot be used for Full-wave rectification?  

F. Determine the value of $I_B$ and $I_C$ when $I_E = 15$ mA and $\beta = 200$

---

Basic Electronics

<!-- page 2 -->

Question No. 4: (9 + 15 = 24 marks) (Expected Time: 20 mins)

A. Find the equivalent resistance looking in at terminals a–b in the circuit in Fig.


![Circuit diagram with resistors 6 kΩ, 5 kΩ, 5 kΩ, 3 kΩ, 20 kΩ, 10 kΩ, 20 kΩ, 8 kΩ, 4 kΩ, 8 kΩ, and terminals a and b](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    a -- 6 kΩ --> c
    a -- 5 kΩ --> d
    d -- 3 kΩ --> b
    c -- 5 kΩ --> e
    e -- 3 kΩ --> b
    c -- 20 kΩ --> f
    f -- 10 kΩ --> g
    g -- 20 kΩ --> c
    e -- 8 kΩ --> h
    h -- 4 kΩ --> b
    e -- 8 kΩ --> i
    i -- 4 kΩ --> b
```

- Nodes `a` and `b` represent the circuit terminals.
- Resistors are labeled with their values (in kΩ) along the connecting edges.
- The diagram shows a complex network of resistors in series and parallel configurations between terminals `a` and `b`.
- The node `c` connects to both the 6 kΩ and 5 kΩ resistors from `a`, and also to the 5 kΩ resistor leading to `e`.
- The node `e` connects to the 5 kΩ resistor from `c`, the 8 kΩ and 4 kΩ resistors to `b`, and also to the 8 kΩ and 4 kΩ resistors via node `i`.
- The 20 kΩ, 10 kΩ, and 20 kΩ resistors form a parallel branch between nodes `c` and `g`.

</details>


B. Find Voltage Drop across R1 using any Method.


![Circuit diagram with resistors R1=6 kΩ, R2=6 kΩ, R3=6 kΩ, R4=6 kΩ, current sources IS1=4 mA (downward), IS2=6 mA (upward), and nodes connected as shown](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[IS2 6 mA] --> B[R1 6KΩ]
    B --> C[IS1 4 mA]
    A --> D[R2 6KΩ]
    D --> E[R4 6KΩ]
    C --> E
    E --> F[R3 6KΩ]
    F --> A
```

- The circuit forms a loop with four resistors (R1, R2, R3, R4) and two current sources (IS1, IS2) connected in a diamond-like topology.
- IS2 (6 mA upward) and IS1 (4 mA downward) are connected in parallel between the top and bottom nodes of the central branch.
- All resistors are 6 kΩ, and the current sources are oriented such that IS2 feeds into the top node and IS1 feeds out from the top node, creating a net current of 2 mA flowing through R1.
- The bottom node connects R2 and R3, which then connect to the left and right sides of the loop, respectively.

</details>


Basic Electronics

<!-- page 3 -->

Question No. 5: (4 * 5 = 20 marks) (Expected Time: 15 mins)  
A 23.0 V stabilized power supply is required to be produced from a 44 V DC power supply input source. The maximum power rating $P_z$ of the zener diode is 20W. Using the zener regulator circuit calculate:  
A. The maximum current flowing through the zener diode.  
B. The minimum value of the series resistor, $R_s$  

C. The load current $I_L$ if a load resistor of 5kΩ is connected across the zener diode.  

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


![Circuit diagram showing a BJT with $R_C = 100\ \Omega$, $R_B = 10\ \text{k}\Omega$, $V_{CC} = 10\ \text{V}$, $V_{BB} = 5\ \text{V}$, and ground connection. The transistor is shown as NPN with base connected to $V_{BB}$ via $R_B$, collector to $V_{CC}$ via $R_C$, and emitter to ground.](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    VBB[5 V] -->|RB = 10 kΩ| B[Base]
    B -->|NPN Transistor| C[Collector]
    C -->|RC = 100 Ω| VCC[10 V]
    E[Emitter] -->|Ground| GND
    B --> E
```

- The transistor is an NPN type with base connected to VBB via RB, collector to VCC via RC, and emitter to ground.
- VBB is specified as 5 V in the description, though not explicitly labeled in the image.
- All components and connections are as per the described circuit.

</details>
  

A. In which operating region does the transistor operate?  

B. Determine $I_B$, $I_C$, $I_E$, $V_{CE}$, and $V_{CB}$ in the following circuit. The transistor has $V_{BE} = 0.7\ \text{V}$, $\beta_{DC} = 150$  

Basic Electronics

<!-- page 4 -->

Question No. 8: (9 * 10 = 90 marks) (Expected Time: 25 mins)

Consider the three input waves as shown below


![Three input waveforms: Input wave 1 (sinusoidal, 10V peak, -5V trough), Input wave 2 (square wave, ±12V), Input wave 3 (triangular wave, ±5V)](assets/fig_p04_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

### Input Wave 1 (Sinusoidal Wave)
- Shape: Sinusoidal (smooth, periodic oscillation)
- Peak voltage: +10 V
- Trough voltage: -5 V
- Midline: Approximately 2.5 V (since (10 + (-5))/2 = 2.5 V)
- Period: Not numerically specified, but visually periodic

### Input Wave 2 (Square Wave)
- Shape: Square wave (constant high/low levels)
- High level: +12 V
- Low level: -12 V
- Duty cycle: Appears to be 50% (equal high and low time)
- Period: Not numerically specified

### Input Wave 3 (Triangular Wave)
- Shape: Triangular wave (linear rise and fall)
- Positive peak: +5 V
- Negative peak: -5 V
- Midline: 0 V
- Period: Not numerically specified

### Coordinates (approximate, assuming time axis is uniform)
- **Input Wave 1**: Peaks at +10 V, troughs at -5 V, crosses 0 V twice per cycle.
- **Input Wave 2**: Alternates between +12 V and -12 V with sharp transitions.
- **Input Wave 3**: Ramps linearly from -5 V to +5 V, then back to -5 V, forming a triangle.

All waves are plotted on a common time axis (horizontal) and voltage axis (vertical). No specific time or frequency values are given.

</details>


Now consider the following three circuits Diagram. What will be the Output waves if each of the three input waves is passed through each of these three circuits?

Required: 9 Output waves (3 for each Circuit)

| A. | 

![Circuit A: Capacitor C1 in series with diode D1, connected to 3V battery (positive terminal grounded), output taken across diode and battery](assets/fig_p04_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    VIN --> C1
    C1 --> D1
    D1 --> VOUT
    D1 --> BATTERY
    BATTERY --> GND
    GND --> VIN
    BATTERY[3V] 
    style BATTERY fill:#f9f,stroke:#333,stroke-width:2px
    style D1 fill:#fff,stroke:#333,stroke-width:2px
    style C1 fill:#fff,stroke:#333,stroke-width:2px
    style VIN fill:#fff,stroke:#333,stroke-width:2px
    style VOUT fill:#fff,stroke:#333,stroke-width:2px
    style GND fill:#fff,stroke:#333,stroke-width:2px
```

- The circuit shows a capacitor C1 in series with a diode D1, connected between input VIN and output VOUT.
- A 3V battery is connected in series with the diode D1, with its positive terminal grounded.
- The output VOUT is taken across the diode and the battery.
- The diode symbol indicates anode pointing downward, meaning it conducts when VIN is higher than the battery voltage plus diode drop.

</details>
 | Required:  
- Output of Input wave 1?  
- Output of Input wave 2?  
- Output of Input wave 3? |

| B. | 

![Circuit B: Resistor in series with diode, diode cathode connected to ground, output taken across diode](assets/fig_p04_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    VIN -- resistor --> A
    A -- diode (anode to cathode) --> VOUT
    VOUT -- ground --> GND
    VIN -- ground --> GND
```

- The resistor is in series between VIN and the diode anode.
- The diode cathode is connected directly to ground.
- VOUT is taken across the diode (between diode anode and ground).
- The circuit is a simple diode clamp or voltage limiter.

</details>
 | Required:  
- Output of Input wave 1?  
- Output of Input wave 2?  
- Output of Input wave 3? |

| C. | 

![Circuit C: Resistor in series with two Zener diodes (Dz1 and Dz2) connected in parallel but opposite direction, output taken across diodes](assets/fig_p04_04.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    VIN --> R
    R --> Dz1
    R --> Dz2
    Dz1 --> Vout
    Dz2 --> Vout
    Dz1[<-- Dz1 -->]
    Dz2[<-- Dz2 -->]
    Dz1 & Dz2 --> Vout
```

- Dz1 and Dz2 are Zener diodes connected in parallel but in opposite directions (one cathode up, one anode up).
- The resistor R is in series with the parallel combination of Dz1 and Dz2.
- VIN is the input voltage applied across R and the diodes.
- Vout is the output voltage taken across the parallel diode combination.
- The circuit functions as a bidirectional voltage limiter or clipper.

</details>
 | Assume $V_{z1} = 5V$, $V_{z2} = 8V$  
Required:  

- Output of Input wave 1?  
- Output of Input wave 2?  
- Output of Input wave 3? |

Basic Electronics

<!-- page 5 -->

Question No. 9: (4 * 15 = 60 marks) (Expected Time: 20 mins)  
Draw the circuit which will convert each 4 of the given inputs to the given outputs.

| Input | Output |
|-------|--------|
| A |  |
| B | 

![Input: Sinusoidal wave; Output: Clipped sinusoidal wave with negative half-wave clipped to near zero](assets/fig_p05_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

- Top plot: Sinusoidal wave (dashed line) with positive and negative half-cycles, crossing the horizontal axis (0V reference).
- Bottom plot: Clipped waveform (solid line) showing only the positive half-cycles, with negative half-cycles clipped to near 0V (flat at 0V line).
- Both plots share the same horizontal axis (time) and vertical axis (voltage), with 0V marked as a dashed horizontal line in the bottom plot.
- The top waveform is smooth and continuous; the bottom waveform is triangular in shape for the positive half-cycles, with sharp transitions at the zero-crossings.

</details>

 |
| --- |
| C |  |
| D |  |

Question No. 10: (15 marks) (Expected Time: 10 mins)  
Knowledge is having the Right Answer. Intelligence is asking the Right Question. Create your own question that is not asked elsewhere on this exam and answer it. You will receive marks for the quality of the question and the answer.

Basic Electronics

<!-- page 6 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Name:** _________________________  
**Program:** BS CS  
**Semester:** Fall-2014  
**Time Allowed:** 3:00 hours  
**Course:** Calculus – I  
**Examination:** Final Term  
**Total Marks:** 50, Weightage: 50  
**Date:** _________________________  
**Instructor:** Hamid Khan  

---

**Note:** Attempt all questions.

---

## Q1

**(a)** Graph the given trigonometric functions; also find their domain and range:

(i) $ y = \sec x $,  

(ii) $ y = \cot x $.  
(6)

**(b)** Graph the piecewise function  
$$
F(x) =
\begin{cases}
3 - x, & x \leq 1 \\
2x, & x > 1.
\end{cases}
$$  
(2)

**(c)** For what value of $ b $ is  
$$
G(x) =
\begin{cases}
x, & x < -2 \\
bx^2, & x \geq -2
\end{cases}
$$  
continuous at every $ x $?  
(2)

---

## Q2

**(a)** Verify that given point is on the curve. Then use implicit differentiation to find the equation of the tangent line to the following curve at the given point:  
$$
x^2 + xy + y^2 = 3, \quad (1, 1) \quad \text{(ellipse)}
$$  
(5)

**(b)** State and prove Mean Value Theorem.  
(3)

**(c)** Does the given function satisfy the hypothesis of Mean Value Theorem on the given interval? Give reasons for your answer.  
$$
f(x) = x^{2/3}, \quad [-1, 8]
$$  
(2)

---

## Q3

**(a)** Find the intervals on which $ g(x) = -x^3 + 12x + 5, \quad -3 \leq x \leq 3 $ is increasing and decreasing. Where does the function assume extreme values and what are these values?  
(5)

**(b)** Use L’Hospital’s rule to find the limit  
$$
\lim_{x \to 0} \frac{x \, 2^x}{2^x - 1}
$$  
(5)

---

## Q4

Evaluate  
**(a)** $ \int (8y - \frac{2}{y^{1/3}}) \, dy $,  
**(b)** $ \int_0^{\pi/4} \sqrt{1 + \cos 4x} \, dx $  
(5+5)

---

P.T.O

---

Calculus – I

<!-- page 7 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** Computer Science  
**Semester:** FALL – 2014  
**Time Allowed:** 3:00 hour  
**Course:** Basic Electronics  
**Examination:** FINAL  
**Total Marks:** 75, Weightage: 50  
**Date:** 15th December, 2014  
**Instructor:** Muhammad Abbas Khan  

---

**NOTE:** Attempt all questions.

---

## Question-1: [Marks: 5+10=15]

**i.** What is the difference between Energy and Power?

**ii.** Assume that 100V is applied across AB and each resistance is equal to 4Ω.

a) Find the total current of the circuit  
b) Find Current across R₃


![Circuit diagram with resistors R₁ and R₂ in series, then R₃ and R₄ in parallel, connected between points A and B](assets/fig_p07_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A --> R1
    R1 --> R2
    R2 --> JUNCTION1
    JUNCTION1 --> R3
    JUNCTION1 --> R4
    R3 --> JUNCTION2
    R4 --> JUNCTION2
    JUNCTION2 --> B

    style A fill:none,stroke:black,stroke-width:2px
    style B fill:none,stroke:black,stroke-width:2px
    style R1 fill:none,stroke:black,stroke-width:2px
    style R2 fill:none,stroke:black,stroke-width:2px
    style R3 fill:none,stroke:black,stroke-width:2px
    style R4 fill:none,stroke:black,stroke-width:2px
    style JUNCTION1 fill:none,stroke:black,stroke-width:2px
    style JUNCTION2 fill:none,stroke:black,stroke-width:2px
```

- Nodes A and B represent the input/output terminals.
- Resistors R₁ and R₂ are in series between A and the first junction.
- Resistors R₃ and R₄ are in parallel between the first and second junctions.
- The second junction connects directly to terminal B.

</details>


---

## Question-2: [Marks: 5+10=15]

**i.** If you use two bulbs of 100 watt and 50 watts for 10 hours, how much energy (in kWh) have you used?

**ii.** Using Superposition theorem, calculate current across AB and BC of the given circuit


![Circuit diagram with 12V source connected to 6Ω resistor to point A, then to point B via 4Ω resistor, then to point C via 4Ω resistor, with 6V source connected between C and ground. Between B and ground, two resistors (4Ω and 6Ω) are connected in parallel.](assets/fig_p07_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[12V] --> R1[6Ω]
    R1 --> B
    B --> R2[4Ω]
    R2 --> C
    C --> D[6V]
    D --> GND
    B --> R3[4Ω]
    R3 --> GND
    B --> R4[6Ω]
    R4 --> GND
    GND --> A
```

- The circuit includes a 12V source connected to a 6Ω resistor, leading to node B.
- From node B, two parallel branches: one with 4Ω and 6Ω resistors in series to ground, and another with a 4Ω resistor to node C.
- Node C connects to a 6V source (positive terminal) and the negative terminal of the 6V source connects to ground.
- Ground is common to all bottom nodes.

</details>


---

Basic Electronics
