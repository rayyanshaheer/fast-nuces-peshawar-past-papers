# sessional-1

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** CS17ABCD  
**Semester:** FALL-2017  
**Time Allowed:** 1:00 hour  
**Course:** EE182 – Basic Electronics  
**Examination:** Sessional - 1  
**Total Marks:** 75 Weightage: 15  
**Date:** Monday September 18<sup>th</sup>, 2017  
**Instructor:** Engr. Muhammad Waqas  

---

**NOTE:** Attempt all questions.

---

## NO CALCULATOR ALLOWED

---

### Question No. 1: (6 x 6 = 36 marks) (Expected time: 20 minutes)

a. $(1234)_{10} = (?)_8 = (?)_{12} = (?)_2$

b. $(4353)_7 = (?)_8 = (?)_2 = (?)_{16}$

c. Why octal and hexadecimal? Computers use binary and humans decimals.

d. Is Kilo-Watt-Hour the unit of Energy? If yes why; if no why not?

e. Differentiate between Active Elements and Passive Elements.

f. Differentiate between Conventional Current and Electronic Current.

---

### Question No. 2: (14 marks) (Expected time: 15 minutes)

a. Find the $R_{EQ}$ in the Following Figure. Show step-by-step results.


![Circuit diagram with resistors R1=3, R2=4, R3=2, R4=6, R5=12, R6=12, RC=12, and voltage source V1=6](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    V1[6V] --> R1[3]
    R1 --> A
    A --> R2[4]
    A --> R4[6]
    R2 --> B
    R4 --> C
    B --> R3[2]
    R3 --> D
    C --> R5[12]
    R5 --> D
    C --> R6[12]
    R6 --> D
    D --> V1
```

- Nodes A, B, C, D represent junctions (nodes) in the circuit.
- R1 is in series with the parallel combination of (R2+R3) and (R4 in series with parallel R5 and R6).
- The circuit is a combination of series and parallel resistors connected to a 6V voltage source V1.
- The resistor labeled "RC" is partially cut off in the image; based on visible label, it is 12Ω and connected in parallel with R6. Assuming it is R7=12, it would be in parallel with R6. However, since the label is cut off and not fully visible, it is not included in the diagram for accuracy. If included, it would be another 12Ω resistor in parallel with R6.

</details>


---

Basic Electronics

<!-- page 2 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** BS (CS)  
**Semester:** SPRING – 2018  
**Time Allowed:** 1:00 hour  
**Course:** Basic Electronics (EE 182)  
**Examination:** Sessional - I  
**Total Marks:** 40 Weightage: 15  
**Date:** 21/02/2018  
**Instructor:** Dr. Hafeez Ur Rehman  

---

**NOTE:** Attempt all questions.

---

## Question # 01:  
[**Marks: 12**]

Define the following in one to two lines:

1. 1Ω Resistance  
2. Electric Circuit  
3. Electrical Charge  
4. Coulombs law  
5. Conductors  
6. 1C Charge  
7. Resistance  
8. 1v Voltage  
9. Insulators  
10. Conductance  
11. Current  
12. Voltage  

---

## Question # 02:  
[**Marks: 18**]

Answer the following questions in 2-3 lines:

1. How many coulombs do $93.8 \times 10^{16}$ electrons represent?  
2. What is the charge in coulombs on the nucleus of a copper atom?  
3. If 25 joules of energy is spent by a battery to move 100 C of a charge then what is the required voltage by the battery?  
4. A certain current source provides 100 mA to a 1 kΩ load. If the resistance is decreased to 500 Ω, what is the current flow in the circuit?  
5. Convert $(169)_{10}$ to Octal.  
6. Convert $(127)_8$ to Hexadecimal.  

---

## Question # 03:  
[**Marks: 5+5**]

1. Explain Ohm’s law. How Ohm’s law relates current with voltage and resistance. Explain using graphs with five example data points.  

2. Assume that you are measuring the current in a circuit that is operating with 125 V. The ammeter reads 90 mA. Later, you notice that the current has dropped to 80 mA. Assuming that the resistance did not change, you must conclude that the voltage source has changed. How much has the voltage changed, and what is its new value? In your answer don’t calculate the resistance.  

---

**Basic Electronics (EE 182)**

<!-- page 3 -->

Question No. 3: (5 + 20 = 25 marks) (Expected time: 20 minutes)

a. How many nodes, branches and loops are in the circuit shown in figure below?

b. Write all the KCL and KVL Equations for the Following Circuits (No need to solve those Equations).


![Circuit diagram with voltage source V1=6V, resistors R1=3, R2=4, R3=2, R4=6, R6=12, RC=12, connected in a combination of series and parallel branches](assets/fig_p03_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    V1[6V] --> R1[3]
    R1 --> A
    A --> R2[4]
    A --> R3[2]
    R2 --> B
    R3 --> B
    B --> R4[6]
    R4 --> C
    C --> R6[12]
    C --> RC[12]
    R6 --> D
    RC --> D
    D --> V1
```

- Nodes represent components: V1 (voltage source), R1–R4, R6, RC (resistors).
- All connections are direct wires; no explicit ground symbol shown.
- The circuit has a main series path: V1 → R1 → (R2||R3) → R4 → (R6||RC) → back to V1.

</details>



Basic Electronics

<!-- page 4 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:** Electronics  
**Semester:** FALL - 2014  
**Time Allowed:** 1:00 hour  
**Course:** Basic Electronics  
**Examination:** Sessional - I  
**Total Marks:** 30 Weightage: 15  
**Date:** 22 Sep, 2014  
**Instructor:** Muhammad Abbas Khan  

---

**NOTE:** Attempt all questions.

---

## Question.no-1 [marks=3+4+4=10]

i. What are the categories of materials used in electronics?  
ii. What is the difference between resistance and resistivity?  
iii. What is the effect of current if the conductance of a material is increase?

---

## Question.no-2 [5+5=10]

i. Find the resistance of a 20 ft copper wire with a cross sectional area of 0.02 inches. The resistivity of copper is 10.37 CM-Ω / ft.

ii. Assume that each resistance is equal to 2Ω. Find the total resistance of circuit shown in fig.1.


![Circuit diagram with resistors R1, R2, R3, R4, R5, R6 and voltage source Vs=100V](assets/fig_p04_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    Vs[Vs=100V] --> R1
    R1 --> A
    A --> R3
    R3 --> R5
    R5 --> B
    B --> R6
    R6 --> Vs
    A --> R2
    R2 --> B
    A --> R4
    R4 --> B
```

- Nodes: Vs (voltage source), R1, R2, R3, R4, R5, R6 (resistors), A (junction after R1), B (junction before R6)
- All resistors are connected as shown: R1 and R6 in series with the voltage source; R3 and R5 in series; R2 and R4 are parallel branches between junctions A and B.
- R3-R5 branch is in parallel with R2 and R4 branches, forming a bridge-like structure between A and B.

</details>


[Figure-1]

---

## Question-3 [5+5=10]

i. Find the Voltage across R₃ of the circuit shown in figure-2.


![Series circuit with R1=20, R2=30, R3=50 and Vs=50V](assets/fig_p04_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    Vs[Vs 50V] --> R1[R1=20]
    R1 --> R2[R2=30]
    R2 --> R3[R3=50]
    R3 --> Vs
```

- All resistors are connected in series.
- The voltage source Vs is 50V.
- The circuit forms a single closed loop.

</details>


[Figure-2]

ii. Find the current across the resistance R₁ and R₂ if the supply voltage is 100V, shown in figure-3.


![Parallel circuit with R1=10, R2=20 and Vs=100V](assets/fig_p04_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    Vs[Vs] --> R1[R1=10]
    Vs --> R2[R2=20]
    R1 --> GND
    R2 --> GND
```

- The circuit shows a voltage source `Vs` connected in parallel to two resistors, `R1=10` and `R2=20`.
- Both resistors are connected to ground (GND) at the bottom.
- The diagram is incomplete as `R2` value is cut off, but based on the provided label, it is 20.
- The voltage source `Vs` is labeled as 100V in the problem description, though not explicitly shown in the diagram.

</details>


[Figure-3]

---

Basic Electronics
