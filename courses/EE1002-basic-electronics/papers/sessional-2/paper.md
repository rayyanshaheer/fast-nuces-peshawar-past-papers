# sessional-2

Question No. 2: (8 + 8 = 16 marks) (Expected Time: 15 mins)

A. Find the value of R in the circuit as shown in the Fig Below.


![Circuit diagram with voltage source Vs = 220V, resistor R, and two parallel resistors 25Ω and 10Ω. Voltage across the parallel combination is labeled 100V.](assets/fig_p01_01.png)

<details>  
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    Vs[220V] --> R[R]
    R --> A
    A --> B
    A --> C
    B --> D[25Ω]
    C --> E[10Ω]
    D --> F
    E --> F
    F --> Vs
    style A fill:#f9f,stroke:#333,stroke-width:2px
    style B fill:#f9f,stroke:#333,stroke-width:2px
    style C fill:#f9f,stroke:#333,stroke-width:2px
    style F fill:#f9f,stroke:#333,stroke-width:2px
```

- The node labeled `A` represents the junction point where the voltage across the parallel resistors is 100V.
- The parallel branch consists of 25Ω and 10Ω resistors connected between nodes `B` and `C` (which are connected to node `F`).
- The voltage source `Vs` is 220V, and the resistor `R` is in series with the parallel combination.

</details>


B. For the given circuit in Fig below, find I₁, I₂, V₁ and V₂.


![Circuit diagram with 20V source, 5V source, resistors, and current/voltage labels. Currents I₁, I₂, voltages V₁, V₂ are marked with question marks.](assets/fig_p01_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    A[+20V] --> B[5V]
    B --> C{I₁=?}
    C --> D[V₁=?]
    D --> E[10A]
    E --> A
    B --> F[3V]
    F --> G[2A]
    G --> H{I₂=?}
    H --> I[V₂=?]
    I --> J[8A]
    J --> E
```

- The circuit contains a 20V source in series with a 5V source, connected to a node where current I₁ splits into a branch with voltage V₁ and a 10A current path.
- The 5V source also connects to a 3V source in parallel with a 2A current source, which then connects to a branch with current I₂ and voltage V₂, returning via an 8A current path.
- All components are connected in a single loop with branching nodes.

</details>


Question No. 3: (20 marks) (Expected Time: 20 mins)

Find Voltage Drop across R1 using any Method


![Circuit diagram with four resistors R1, R2, R3, R4 each 6kΩ, and two current sources IS1 = 4mA (downward) and IS2 = 6mA (upward). R1 is top horizontal resistor, R2 is vertical resistor below the junction, R3 is left vertical resistor, R4 is right vertical resistor.](assets/fig_p01_03.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[IS2 6 mA] --> B[R1 6KΩ]
    B --> C[IS1 4 mA]
    A --> D[R2 6KΩ]
    D --> E[R3 6KΩ]
    E --> F[R4 6KΩ]
    F --> C
    C --> B
```

- The circuit forms a loop with resistors R1, R2, R3, R4 and current sources IS1, IS2.
- IS2 (6 mA upward) and IS1 (4 mA downward) are connected in parallel between the top and bottom nodes of the central junction.
- R1 connects the top node of IS2 to the top node of IS1.
- R2 connects the bottom node of IS2 to the bottom node of IS1.
- R3 connects the bottom node of IS2 to the bottom node of the circuit.
- R4 connects the top node of IS1 to the top node of the circuit.
- All resistors are 6 kΩ.

</details>


Basic Electronics

<!-- page 2 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

**Program:** CS17ABCD, FALL 2017  
**Course:** EE182 – Basic Electronics  
**Teacher:** Engr. Muhammad Waqas  
**Examination:** Sessional – II, Time: 60 mins  
**Total Marks:** 60, **Weightage:** 15  
**Date:** Thursday 26th October 2017  


---

**NOTE:** Attempt all questions.

---

## Question No. 1: (12 + 4 + 4 + 4 = 24 marks) (Expected Time: 20 mins)

Briefly answer (to the point answer) the following questions.

### A. This is the equation for the energy of any element (having Atomic number Z) in nth shell.

$$
E_n = -21.76 \times 10^{-19} \frac{Z}{n^2} \text{ joules}
$$

a) Why is energy inversely proportional to the number of shell?  
b) Why do we have a negative sign in the equation?  
c) Why is energy directly proportional to the Atomic Number of the Element?

### B. What is the difference between AC Source and DC Source?

### C. Determine whether each silicon diode in Fig is forward-biased or reverse-biased?


![Four circuit diagrams labeled (a), (b), (c), (d) showing diodes with voltage sources and resistors](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    subgraph Circuit (a)
        A[5 V] --> B[10 Ω]
        B --> C[Diode]
        C --> D[5 V]
        A --> E[Ground]
        D --> E
    end

    subgraph Circuit (b)
        F[100 V] --> G[500 Ω]
        G --> H[Ground]
        F --> I[Diode]
        I --> H
    end

    subgraph Circuit (c)
        J[30 V] --> K[10 kΩ]
        K --> L[1.5 kΩ]
        L --> M[4.7 kΩ]
        M --> N[Diode]
        N --> O[Ground]
        L --> P[4.7 kΩ]
        P --> O
        J --> O
    end

    subgraph Circuit (d)
        Q[10 V] --> R[10 kΩ]
        R --> S[Diode]
        S --> T[Ground]
        U[20 V] --> V[10 kΩ]
        V --> S
        Q --> T
        U --> T
    end
```

- Circuit (a): Diode has anode connected to 5V source and cathode to another 5V source; both terminals at same potential.
- Circuit (b): Diode anode connected to 100V source, cathode to ground; forward bias.
- Circuit (c): Diode cathode grounded, anode connected through resistors to 30V source; forward bias.
- Circuit (d): Diode anode connected to 10V source, cathode to 20V source via resistor; reverse bias.

</details>


### D. Determine the voltage drop across $R_L$ in the given figure. (Assume potential Barrier = 0.7).


![Circuit diagram with +40V source, series resistor, three parallel branches each containing two diodes in series, and load resistor $R_L$](assets/fig_p02_02.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[+40V] --> B[Series Resistor]
    B --> C[Branch 1: Diode1 ↑ + Diode2 ↓]
    B --> D[Branch 2: Diode3 ↑ + Diode4 ↓]
    B --> E[Branch 3: Diode5 ↑ + Diode6 ↓]
    C --> F[R_L]
    D --> F
    E --> F
```

- Three parallel branches, each with two diodes in series (anode to cathode orientation).
- All branches connected in parallel between the series resistor and load resistor $R_L$.
- Diodes are oriented such that current flows from top to bottom through each branch.

</details>


---

Basic Electronics

<!-- page 3 -->

# National University
of Computer & Emerging Sciences Peshawar Campus

---

**Program:**  
**Semester:** FALL - 2014  
**Time Allowed:** 1:00 hour  
**Course:** Basic Electronics  
**Examination:** Sessional - II  
**Total Marks:** 30 Weightage: 15  
**Date:**  
**Instructor:** Muhammad Abbas Khan  

---

**NOTE:** Attempt all questions.

---

## Question-1 [Marks: 3+2+5+5=15]

**(a)** What is the purpose of using Thevenin and Norton’s theorem?

**(b)** Maximum power transfer theorem is used in which cases.

**(c)** Find the current flowing in 10 Ω resistor for the given circuit using Norton’s theorem.


![Circuit diagram with 10V source, 2Ω, 8Ω, 5Ω, and 10Ω resistors](assets/fig_p03_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    A[10V] --> B[2 Ohms]
    B --> C
    C --> D[8 Ohms]
    C --> E[5 Ohms]
    E --> F[10 Ohms]
    F --> C
    D --> C
```

- The 10V battery is connected in series with the 2Ω resistor.
- The 8Ω resistor is in parallel with the series combination of 5Ω and 10Ω resistors.
- All components are connected in a single loop with the battery and 2Ω resistor in series with the parallel branch.

</details>


**(d)** A DC source has an open circuit voltage of 30V and internal resistance of 1.5 Ω. State the value of load resistance $R_L$, that gives the maximum power dissipation? Assume different values for $R_L$.

---

## Question-2 [Marks=5]

Briefly explain the V-I characteristic curve of diode with labeled graph.

---

## Question-3  
Short Questions [Marks: 2*5=10]

1) What is intrinsic and extrinsic Semiconductor  
2) What are the two conditions under which the diode is operated?  
3) What is the effect of barrier potential during forward bias  
4) What would cause the barrier potential to decrease from 0.7 V to 0.6 V?  
5) What type of semiconductor is created when a trivalent impurity is added to silicon?

---

Basic Electronics
