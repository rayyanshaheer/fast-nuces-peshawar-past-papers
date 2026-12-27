# final

# National University
of Computer & Emerging Sciences Peshawar Campus

**Program:** CS18ABC/CS17R  
**Semester:** FALL – 2018  
**Time Allowed:** 180 mins  
**Course:** EE117 Applied Physics / EE182 Basic Electronics  

**Examination:** FINAL EXAMINATION  
**Total Marks:** 225 **Weightage:** 45  
**Date:** MONDAY 24-DECEMBER-2018  
**Instructor:** MUHAMMAD WAQAS  

---

**NOTE:** ATTEMPT ALL QUESTIONS.  
MAKE SURE YOU HAVE FIVE (5) PRINTED PAGES AND TEN (10) QUESTIONS  
MANAGE YOUR TIME CAREFULLY

---

## Question No. 1: (14 + 10 = 24 marks) (Expected time: 20 minutes)

### a. Complete the table for the following circuit. (Write your answer on answer sheet)


![Circuit diagram with voltage source Vs = 50V, resistors R1, R2, R3, R4, R5, R6, R7 arranged in a combination of series and parallel connections](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    Vs[Vs 50V] --> R1
    R1 --> A
    A --> R3
    A --> R4
    R4 --> R5
    R5 --> B
    B --> R6
    R6 --> A
    B --> R7
    R7 --> Vs
    R2 -- parallel with R1 --> R1
```

- R2 is connected in parallel with R1, forming a parallel combination before node A.
- R3 is in series with the parallel combination of R1 and R2.
- R4 and R5 are in series, connected between node A and node B.
- R6 is connected diagonally between node A and node B, forming a parallel path with the R4-R5 series combination.
- R7 is in series with the entire network, connecting back to the voltage source Vs.
- The circuit forms a loop: Vs → R1 (parallel R2) → A → (R3 in parallel with R4-R5-R6) → B → R7 → Vs.

</details>


| R       | I   | V   |
|---------|-----|-----|
| R1 = 10 |     |     |
| R2 = 10 |     |     |
| R3 =    |     | 15  |
| R4 =    | 1.25|     |
| R5 = 7  |     |     |
| R6 = 6  |     |     |
| R7 =    | 5   |     |

### b. Calculate the equivalent resistance for the following circuit (For both sources).


![Circuit diagram with voltage source V1 = 15V, current source I1 = 1A, and resistors R1=175Ω, R2=80Ω, R3=20Ω, R4=80Ω, R5=2Ω, R6=8Ω, R7=1Ω arranged in a complex network](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    V1[+15V] --> R1[175Ω]
    R1 --> A
    A --> R2[80Ω]
    A --> R3[20Ω]
    R3 --> R5[2Ω]
    R5 --> I1[1A]
    I1 --> B
    B --> R6[8Ω]
    B --> R7[1Ω]
    R7 --> C
    C --> R4[80Ω]
    R4 --> A
    R2 --> C
    R5 --> D
    D --> R4
    D --> R6
    V1 --> D
    R1 --> R4
    R3 --> R5
    R5 --> R6
    R6 --> R7
    R7 --> V1
```

- The circuit contains a voltage source V1 (15V) and a current source I1 (1A) connected in a complex network of resistors.
- Nodes A, B, C, and D are internal connection points between resistors.
- Resistors R3 and R5 are in series, and this series combination is in parallel with R4.
- R2 and R7 are in parallel, and this parallel combination is in series with R6.
- The entire network is connected between the voltage source and the current source.

</details>


---

## Question No. 2: (4 + 4 + 2 + 6 = 16 marks) (Expected time: 25 minutes)

### a. A jet plane comes in for a landing with a speed of 100 m/s, and its acceleration can have a maximum magnitude of 5.00 m/s² as it comes to rest. (a) From the instant the plane touches the runway, what is the minimum time interval needed before it can come to rest? (b) Can this plane land on a small tropical island airport where the runway is 0.800 km long? Explain your answer.

### b. An object moves along the x axis according to the equation $x(t) = (3.00t^2 - 2.00t + 3.00)$ m, where $t$ is in seconds. Determine (a) the average speed between $t = 2.00$ s and $t = 3.00$ s, (b) the instantaneous speed at $t = 2.00$ s and at $t = 3.00$ s, (c) the average acceleration between $t = 2.00$ s and $t = 3.00$ s, and (d) the instantaneous acceleration at $t = 2.00$ s and $t = 3.00$ s.

### c. A vector has an x component of -25.0 units and a y component of 40.0 units. Find the magnitude and direction of this vector.

---

Basic Electronics/Applied Physics

<!-- page 2 -->

d. (a) Vector E has magnitude 17.0 cm and is directed 27.0° counterclockwise from the +x axis. Express it in unit-vector notation. (b) Vector F has magnitude 17.0 cm and is directed 27.0° counterclockwise from the +y axis. Express it in unit-vector notation. (c) Vector G has magnitude 17.0 cm and is directed 27.0° clockwise from the −y axis. Express it in unit-vector notation.

Question No. 3: (15 + 10 = 25 marks) (Expected time: 15 minutes)  

a. A landscape architect is planning an artificial waterfall in a city park. Water flowing at 1.70 m/s will leave the end of a horizontal channel at the top of a vertical wall 2.35 m high, and from there the water falls into a pool. (a) Will the space behind the waterfall be wide enough for a pedestrian walkway? (b) To sell her plan to the city council, the architect wants to build a model to standard scale, one-twelfth actual size. How fast should the water flow in the channel in the model?

b. A 4.00-kg object is attached to a vertical rod by two strings as shown in Fig-1. The object rotates in a horizontal circle at constant speed 6.00 m/s. Find the tension in (a) the upper string and (b) the lower string.

Question No. 4: (10 + 15 = 25 marks) (Expected time: 20 minutes)  

a. A 3.00-kg object is moving in a plane, with its x and y coordinates given by $x = 5t^2 - 1$ and $y = 3t + 2$, where x and y are in meters and t is in seconds. Find the magnitude of the net force acting on this object at $t = 2.00$ s.

b. Three objects are connected on a table as shown in Fig-2. The rough table has a coefficient of kinetic friction of 0.350. The objects have masses of 4.00 kg, 1.00 kg, and 2.00 kg, as shown, and the pulleys are frictionless. (a) Determine the acceleration of each object and their directions. (b) Determine the tensions in the two cords.


![Diagram of a vertical rod with a ball attached by two strings, forming a conical pendulum. The horizontal circular path has radius 3.00 m, and each string is 2.00 m long. Labeled as "Fig-1 Question-3 part b"](assets/fig_p02_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[Vertical Rod] --> B[Ball]
    B --> C[Upper String (2.00 m)]
    B --> D[Lower String (2.00 m)]
    C --> A
    D --> A
    E[Horizontal Circular Path (3.00 m radius)] --> B
    E --> A
```

- The ball is suspended by two strings of equal length (2.00 m) attached to the same vertical rod, forming a conical pendulum.
- The ball moves in a horizontal circle of radius 3.00 m.
- The diagram shows the vertical rod, the ball, and the two strings forming a symmetric conical shape.

</details>



![Diagram of a table with a 1.00 kg block on it, connected via pulleys to a 4.00 kg block on the left and a 2.00 kg block on the right. Labeled as "Fig-2 Question 4 part b"](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[4.00 kg] -- string over pulley --> B[1.00 kg on table]
    C[2.00 kg] -- string over pulley --> B
```

- The 1.00 kg block rests on a horizontal table and is connected via strings over pulleys to the 4.00 kg block on the left and the 2.00 kg block on the right.
- The pulleys are positioned at the left and right ends of the table, allowing the hanging masses to exert horizontal forces on the block on the table.
- The system is symmetric in structure but asymmetric in mass distribution (4.00 kg vs. 2.00 kg).

</details>


Basic Electronics/Applied Physics

<!-- page 3 -->

**Basic Electronics/Applied Physics**

---

**Question No. 5: (10 + 10 = 20 marks) (Expected time: 15 minutes)**

a. A student thinks that any real vibration must be damped. Is the student correct? If so, give convincing reasoning. If not, give an example of a real vibration that keeps constant amplitude forever if the system is isolated.

b. An automobile having a mass of 1000 kg is driven into a brick wall in a safety test. The car’s bumper behaves like a spring of constant $5.00 \times 10^6$ N/m and compresses 3.16 cm as the car is brought to rest. What was the speed of the car before impact, assuming that no mechanical energy is lost during impact with the wall?

---

**Question No. 6: (5 + 5 + 12 = 22 marks) (Expected time: 20 minutes)**

a. Why single Diode cannot be used for full-wave rectification?

b. Higher the doping, thinner will be depletion layer in PN Diode? If yes why? If no why not?

c. Consider the Following Circuit. And Answer two questions following the diagram.


![BJT circuit with V_BB = 5 V, R_B = 10 kΩ, R_C = 100 Ω, V_CC = 10 V, and ground connection](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    V_BB[5 V] --> R_B[10 kΩ]
    R_B --> BJT_B(Base)
    BJT_B --> BJT_E(Emitter)
    BJT_E --> GND[Ground]
    BJT_C(Collector) --> R_C[100 Ω]
    R_C --> V_CC[10 V]
    V_CC --> BJT_C
    BJT_E --> GND
```

- The transistor is an NPN BJT with base connected via R_B to V_BB, emitter grounded, and collector connected via R_C to V_CC.
- All components are connected in a common-emitter configuration.
- The diagram includes labeled voltage sources (V_BB = 5 V, V_CC = 10 V), resistors (R_B = 10 kΩ, R_C = 100 Ω), and ground connection.

</details>


i. In which operating region does the transistor operate?

ii. Determine $I_B$, $I_C$, $I_E$, $V_{CE}$, and $V_{CB}$ in the following circuit. The transistor has $V_{BE} = 0.7$ V, $\beta_{DC} = 150$.

---

**Question No. 7: (8 + 10 = 18 marks) (Expected time: 15 minutes)**

a. A 23.0 V stabilized power supply is required to be produced from a 44 V DC power supply input source. The maximum power rating $P_Z$ of the zener diode is 20 W. Using the zener regulator circuit, calculate:

i. The maximum current flowing through the zener diode.

ii. The minimum value of the series resistor, $R_S$.

iii. The load current $I_L$ if a load resistor of 5 kΩ is connected across the zener diode.

iv. The zener current $I_Z$ at full load.

b. Find the equivalent capacitance of the four identical capacitors shown in the figure, measured between points A and B, if $C = 25$ μF.


![Capacitor network with four capacitors labeled C, connected between points A and B](assets/fig_p03_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[A] --> C1[C]
    A --> C2[C]
    C1 --> C3[C]
    C2 --> B[B]
    C3 --> C4[C]
    C4 --> B
```

- Capacitor C1 is in series with the parallel combination of C3 and C4.
- Capacitor C2 is in parallel with the series combination of C1 and (C3||C4).
- All capacitors are labeled 'C' and connected between points A and B.

</details>

<!-- page 4 -->

Question No. 8: (9 * 5 = 45 marks) (Expected Time: 20 mins)  
Consider the three input waves as shown below  


![Three input waveforms: Input wave 1 (triangular wave from 0V to 1V to -5V), Input wave 2 (sinusoidal wave from -25V to 25V), Input wave 3 (square wave from -10V to 10V)](assets/fig_p04_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

Three input waveforms:

- **Input wave 1 (Triangular wave)**:
  - Vertical axis: Voltage (V), labeled with -5V, 0V, 1V.
  - Waveform: Starts at 0V, rises linearly to 1V, then falls linearly to -5V, then returns to 0V.
  - Shape: Triangular, with peak at 1V and trough at -5V.

- **Input wave 2 (Sinusoidal wave)**:
  - Vertical axis: Voltage (V), labeled with -25V, 0V, 25V.
  - Waveform: Smooth sine wave, peaking at 25V and troughing at -25V.
  - One full cycle shown.

- **Input wave 3 (Square wave)**:
  - Vertical axis: Voltage (V), labeled with -10V, 0V, 10V.
  - Waveform: Square wave, alternating between 10V and -10V.
  - One full cycle shown (high for half period, low for half period).

All waveforms are plotted against a common horizontal time axis (not labeled with units).

</details>
  

Now consider the following three circuits Diagram. What will be the Output waves if each of the three waves is passed through each of these three circuits?  
Required: 9 Output waves (3 for each Circuit)  

| A. | 

![Circuit A: VIN connected to a diode D1 (anode to VIN, cathode to VOUT) with a 4V battery in series (positive terminal connected to VIN side) and VOUT connected to ground](assets/fig_p04_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    VIN --> D1
    D1 --> VOUT
    D1 -->|anode to VIN, cathode to VOUT| VOUT
    BATTERY[4V] -->|positive terminal connected to VIN side| VIN
    VOUT --> GND
```

- The diode D1 is oriented with anode connected to VIN and cathode connected to VOUT.
- A 4V battery is in series with the diode, with its positive terminal connected to the VIN side.
- VOUT is connected to ground (GND).

</details>
 | Required:  
• Output of Input wave 1?  
• Output of Input wave 2?  
• Output of Input wave 3? |

| B. | 

![Circuit B: VIN connected through a resistor to a junction point. From this point, two diodes D1 and D2 go to ground. D1 has an 8V battery in series (positive terminal connected to VIN side), D2 has a 6V battery in series (positive terminal connected to VIN side). VOUT is taken from the junction point to ground through resistor RL](assets/fig_p04_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    VIN -- resistor --> JUNCTION
    JUNCTION -- D1 --> BATTERY1[+8V]
    BATTERY1 -- - --> GND
    JUNCTION -- D2 --> BATTERY2[+6V]
    BATTERY2 -- - --> GND
    JUNCTION -- RL --> VOUT
    VOUT -- to ground --> GND
```

- D1 is a diode with cathode toward the 8V battery (positive terminal connected to VIN side).
- D2 is a diode with cathode toward the 6V battery (positive terminal connected to VIN side).
- VOUT is the voltage across resistor RL, measured from the junction to ground.

</details>
 | Required:  
• Output of Input wave 1?  
• Output of Input wave 2?  
• Output of Input wave 3? |

| C. | 

![Circuit C: VIN connected in series with a diode D and a resistor R, forming a loop](assets/fig_p04_04.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    VIN --> D
    D --> R
    R --> GND
```

- VIN is the input node connected to the anode of diode D.
- Diode D is labeled 'D' and oriented with anode to cathode (triangle to bar).
- Resistor R is represented as a rectangle and connected in series after the diode.
- The circuit loops back to ground (GND), indicated by the ground symbol at the top.

</details>
 | Required:  
• Output of Input wave 1?  
• Output of Input wave 2?  
• Output of Input wave 3? |

Basic Electronics/Applied Physics

<!-- page 5 -->

Question No. 9: (2 * 10 = 20 marks) (Expected Time: 15 mins)  
Draw the circuit which will convert each 4 of the given inputs to the given outputs.

a.  

| Input | 

![Sine wave input with +Vmax and -Vmax labels](assets/fig_p05_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
- Horizontal axis: time (implied, no label)
- Vertical axis: voltage (labeled with +Vmax and -Vmax)
- Plot: sinusoidal wave oscillating between +Vmax and -Vmax
- Waveform: continuous sine curve, starting at 0, rising to +Vmax, falling to -Vmax, and repeating
- Dashed horizontal lines at +Vmax and -Vmax indicate peak voltage levels
- Wave crosses zero axis at regular intervals (periodic)
```

This is a sine wave input signal graph with labeled peak voltages. The waveform is symmetric about the horizontal axis, indicating an AC signal with zero DC offset. The diagram shows approximately 1.5 cycles of the sine wave.

</details>

 |
|-------|-------------------------------------------------------------|
| Output | 

![Output waveform showing flat top at 0.7V, negative half-wave clipped, with -Vmax label](assets/fig_p05_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```markdown
- Vertical axis labeled: `Vout`
- Horizontal axis: time (implied, unlabeled)
- Waveform shape:
  - Positive half-cycle: flat top at 0.7 V (horizontal plateau)
  - Negative half-cycle: sinusoidal troughs reaching `-Vmax`
  - Positive peaks clipped at 0.7 V; negative peaks unclipped
- Key points:
  - Flat top at 0.7 V
  - Minimum value labeled `-Vmax`
  - Two full cycles shown
```

This is a clipped waveform diagram, specifically a **negative half-wave rectifier** or **clipping circuit** output, where the positive peaks are clipped at 0.7 V (typical diode forward voltage), and the negative half-cycles pass through unclipped to `-Vmax`.

</details>

 |

b.  

| Input | 

![Square wave input with +8V and -6V levels](assets/fig_p05_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

- Horizontal axis labeled `t` (time)
- Vertical axis labeled `v_i` (input voltage)
- Signal is a square wave with two distinct levels:
  - Positive level: +8V (indicated by label "+8V" to the left of the first pulse)
  - Negative level: -6V (indicated by label "-6V" to the left of the second pulse)
- Waveform consists of four rectangular pulses:
  - First pulse: starts at t=0, positive level (+8V), duration = 1 unit
  - Second pulse: negative level (-6V), duration = 1 unit
  - Third pulse: positive level (+8V), duration = 1 unit
  - Fourth pulse: negative level (-6V), duration = 1 unit
- All pulses are of equal width, separated by zero-voltage intervals of equal width
- The signal is periodic with period = 4 units

</details>

 |
|-------|-------------------------------------------------------------|
| Output | 

![Square wave output with +3V and -9V levels](assets/fig_p05_04.png)

<details>
<summary>Diagram data (AI-readable)</summary>

- Axes: Vertical axis labeled `Vo`, horizontal axis labeled `t`.
- Signal: Square wave with two levels: +3V (positive pulse) and -9V (negative pulse).
- Pulses: Three rectangular pulses shown at +3V level, separated by intervals where the signal is at -9V.
- Note: The diagram shows a periodic square wave with high level at +3V and low level at -9V.

</details>

 |

Question No. 10: (10 marks) (Expected time: 5 minutes)  
Knowledge is having the Right Answer. Intelligence is asking the Right Question. Create your own question that is not asked elsewhere on this exam and answer it. You will receive marks for the quality of the question and the answer.

Basic Electronics/Applied Physics
