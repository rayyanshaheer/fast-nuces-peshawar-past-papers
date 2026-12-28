# 2022-final

Question 4:
The electron and proton of a hydrogen atom are separated (on average) by a distance of approximately $5.3 \times 10^{-11} \text{ m}$. Find the magnitudes of the electric force and the gravitational force between the two particles.

Given:
$$
k_e = 8.988 \times 10^9 \ \frac{\text{N} \cdot \text{m}^2}{\text{C}^2}, \quad G = 6.674 \times 10^{-11} \ \frac{\text{N} \cdot \text{m}^2}{\text{kg}^2}
$$

Table 1: Charge and Mass of the Electron, Proton, and Neutron

| Particle      | Charge (C)                 | Mass (kg)                 |
|---------------|----------------------------|---------------------------|
| Electron (e)  | $-1.602\ 176\ 5 \times 10^{-19}$ | $9.109\ 4 \times 10^{-31}$ |
| Proton (p)    | $+1.602\ 176\ 5 \times 10^{-19}$ | $1.672\ 62 \times 10^{-27}$ |
| Neutron (n)   | 0                          | $1.674\ 93 \times 10^{-27}$ |

Question 5:
[10 Marks, CLO-3]
Figure 3 is the screenshot of a software that is used to simulate circuits. How would you apply Kirchhoff’s Voltage Law (KVL) and Kirchhoff’s Current Law (KCL) on this circuit?

Suggestion: You may redraw the circuit on answer sheet and explain.


![A series-parallel circuit with a 5V battery, resistor R1 (100 ohms) in series with a parallel combination of R2 (100 ohms) and R3 (100 ohms)](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    BATTERY[5 Volts] --> R1[100 Ohm]
    R1 --> A
    A --> R2[100 Ohm]
    A --> R3[100 Ohm]
    R2 --> BATTERY
    R3 --> BATTERY
```

- The circuit shows a 5V battery connected in series with resistor R1 (100 ohms), which then splits into a parallel branch containing R2 (100 ohms) and R3 (100 ohms), both returning to the battery.
- All resistors are labeled with their resistance values (100 ohm).
- The diagram is drawn on a grid background, but no grid coordinates are relevant to the circuit logic.

</details>


Question 6:
[3 Marks, CLO-1]

(a) Can the equations of kinematics be used in a situation in which the acceleration varies in time? (b) Can they be used when the acceleration is zero?
