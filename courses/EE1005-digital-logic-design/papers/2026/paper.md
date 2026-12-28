# 2026

National University of Computer and Emerging Sciences  
Peshawar Campus  

**Digital Logic Design (EE1005)** **Sessional-I Exam**  

Date: Feb, 25<sup>th</sup> 2026  
Course Instructor(s)  
Dr. Suleman Mir  
Engr. M Asif Khan  

Total Time (Hr): 1  
Total Marks: 15  
Total Questions: 3  



Attempt all the questions. Calculators are not allowed. Show all the conversions in neat.  
CLO-1: Apply the knowledge of number systems and Boolean logic used in the development of logic circuits.  

---

**Question 1**  

a. For the wave shown in fig1 (rising edge clock), compute $ S = A + B + C $ for signed number and 2’s complement mode. Identify if there is any over-flow and show how you are inferring over-flow condition.  
[2.5M]  


![Timing diagram with clock and signals A, B, C labeled with time ticks 1 to 8](assets/fig_p01_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph LR
    subgraph Clock
        C1[1] --> C2[2] --> C3[3] --> C4[4] --> C5[5] --> C6[6] --> C7[7] --> C8[8]
    end

    subgraph Signal A
        A1[High] --> A2[Low] --> A3[High] --> A4[Low] --> A5[High] --> A6[Low] --> A7[High] --> A8[Low]
    end

    subgraph Signal B
        B1[Low] --> B2[High] --> B3[Low] --> B4[High] --> B5[Low] --> B6[High] --> B7[Low] --> B8[High]
    end

    subgraph Signal C
        C1[Low] --> C2[High] --> C3[Low] --> C4[High] --> C5[Low] --> C6[High] --> C7[Low] --> C8[High]
    end

    C1 --> A1
    C1 --> B1
    C1 --> C1
    C2 --> A2
    C2 --> B2
    C2 --> C2
    C3 --> A3
    C3 --> B3
    C3 --> C3
    C4 --> A4
    C4 --> B4
    C4 --> C4
    C5 --> A5
    C5 --> B5
    C5 --> C5
    C6 --> A6
    C6 --> B6
    C6 --> C6
    C7 --> A7
    C7 --> B7
    C7 --> C7
    C8 --> A8
    C8 --> B8
    C8 --> C8
```

- The diagram shows a clock signal with 8 rising edges (ticks 1 to 8) and three digital signals A, B, and C.
- Signal A is high on odd ticks (1,3,5,7) and low on even ticks (2,4,6,8).
- Signal B is low on odd ticks and high on even ticks.
- Signal C is low on tick 1, then high on ticks 2–8 (appears to be a one-time transition at tick 2).
- The signals are aligned with the clock ticks, indicating timing relationships.

</details>
  

b. For the arithmetic operation $ -90 - 50 $, identify the error causing by an over-flow in 8-bit binary signed numbers.  
[2.5M]  

**Question 2**  

a. Compute $ -3 \times -4 $ in partial product 4-bit binary signed numbers.  
[2.5M]  

b. If dividend is 1100 and divisor is 0100 compute the quotient in 4 bit signed number.  
[2.5M]  

**Question 3**  

Show the binary value of the following floating-point binary number  
[5M]  

0 10011000 10000100010100110000000  

The End  

Spring 2026  
Department of CS/SE/AI

<!-- page 2 -->

National University of Computer and Emerging Sciences  
Peshawar Campus  

**Digital Logic Design (EE1005)**  
**Sessional-II Exam**  

Date: April 9th 2026  
Course Instructor(s)  
Dr. Suleman Mir  
Engr. M Asif Khan  

Total Time (Hr): 1  
Total Marks: 30  
Total Questions: 3  

Roll No  
Section  
Student Signature  


Attempt all the questions.  

CLO-2: Analyze Combinational Digital Circuits using Universal gates and K-maps.  

---

**Question 1**  

a. Construct a logic circuit directly for the following Boolean expression using NAND logic only. You must show expression for each output of the gates.  

$$
X = (AB + \bar{C})D + EF
$$  
[5M]  

b. The sequences A1 = 1001, A2 = 1110, B1 = 1111 and B2 = 1100 (right most bit first) appear on a 2-bit parallel adder using two full adders. Compute the resulting sequence of bits on each sum output.  

[Note: you don’t need to draw the logic symbol circuit. Just show it in tabular form]  
[5M]  

---

**Question 2**  

Develop an AND-OR logic circuit for an electronic switch which may be connected to an oxygen concentrator. It will be ON if any two or more conditions of the patient meet. The conditions are: heart rate is low (logic Low), sugar level high (logic High) and the blood oxygen is low (logic High). You must show the truth table, K-map, SOP expression and combinational logic circuit for your design.  
[10 M]  

---

**Question 3**  

A 7-segment led display based on BCD is shown in Fig 1. Each segment will be ON with low logic. Compute an SOP equation for the segment “a” considering “Don’t Care condition” as well. Construct a combinational logic circuit based on your expression.  
[10 M]  


![7-segment display diagram with segments labeled a, b, c, d, e, f, g](assets/fig_p02_01.png)

<details>
<summary>Diagram data (AI-readable)</summary>

```mermaid
graph TD
    subgraph Top_Segment
        a[Top Horizontal Segment]
    end
    subgraph Middle_Segment
        g[Center Horizontal Segment]
    end
    subgraph Bottom_Segment
        d[Bottom Horizontal Segment]
    end
    subgraph Left_Segment
        f[Left Vertical Segment]
        e[Bottom Left Vertical Segment]
    end
    subgraph Right_Segment
        b[Right Vertical Segment]
        c[Bottom Right Vertical Segment]
    end

    a --> g
    g --> d
    f --> g
    e --> d
    b --> g
    c --> d
```

- The diagram represents a 7-segment display with segments labeled a through g.
- Segments a, b, c, d, e, f, and g are arranged in the standard 7-segment configuration: a at top, b and c on right sides, d at bottom, e and f on left sides, and g in the center.
- The connections shown are for visual grouping; actual electrical connections are not depicted.

</details>
  

Fig1  
The End  

Spring 2026  
Department of CS/SE/AI
